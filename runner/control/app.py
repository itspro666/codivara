"""Authenticated HTTP v1 surface for the isolated Codivara runner."""
from __future__ import annotations

import hmac
import os
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Header, HTTPException, status
from starlette.responses import Response

from .executor import RunnerBusy
from .schemas import ExecuteRequest, ExecuteResponse

MAX_REQUEST_BYTES = 6 * 1_048_576
MIN_TOKEN_LENGTH = 32


class RequestBodyLimitMiddleware:
    """Reject oversized requests without buffering an unbounded body in memory."""

    def __init__(self, app: Any, max_bytes: int = MAX_REQUEST_BYTES):
        self.app = app
        self.max_bytes = max_bytes

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http" or scope.get("method") != "POST" or scope.get("path") != "/v1/execute":
            await self.app(scope, receive, send)
            return

        header_items = [(key.lower(), value) for key, value in scope.get("headers", [])]
        content_lengths = [value for key, value in header_items if key == b"content-length"]
        transfer_encoding = [value for key, value in header_items if key == b"transfer-encoding"]
        if not content_lengths:
            await Response(status_code=411)(scope, receive, send)
            return
        if len(content_lengths) != 1 or transfer_encoding:
            await Response(status_code=400)(scope, receive, send)
            return
        try:
            raw_text = content_lengths[0].decode("ascii")
            if not raw_text or not raw_text.isdigit():
                raise ValueError("invalid Content-Length")
            declared_length = int(raw_text)
        except (UnicodeDecodeError, ValueError):
            await Response(status_code=400)(scope, receive, send)
            return
        if declared_length > self.max_bytes:
            await Response(status_code=413)(scope, receive, send)
            return

        received = 0

        class BodyTooLarge(Exception):
            pass

        async def bounded_receive():
            nonlocal received
            message = await receive()
            if message.get("type") == "http.request":
                received += len(message.get("body", b""))
                if received > self.max_bytes:
                    raise BodyTooLarge
            return message

        try:
            await self.app(scope, bounded_receive, send)
        except BodyTooLarge:
            await Response(status_code=413)(scope, receive, send)



def create_app(executor: Any | None = None, token: str | None = None) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        if app.state.executor is None and os.environ.get("RUNNER_KUBERNETES_ENABLED", "false").lower() == "true":
            from .executor import SubmissionExecutor
            from .kubernetes_gateway import KubernetesGateway
            app.state.executor = SubmissionExecutor(
                KubernetesGateway.in_cluster(),
                max_concurrent=int(os.environ.get("RUNNER_MAX_CONCURRENT", "2")),
                max_parallel_tests=int(os.environ.get("RUNNER_MAX_PARALLEL_TESTS", "4")),
            )
        try:
            yield
        finally:
            close = getattr(app.state.executor, "close", None)
            if callable(close):
                close()

    app = FastAPI(title="Codivara Isolated Runner", version="1.0.0", docs_url=None,
                  redoc_url=None, lifespan=lifespan)
    app.state.executor = executor
    app.state.token = token if token is not None else os.environ.get("CODIVARA_RUNNER_TOKEN", "")
    app.add_middleware(RequestBodyLimitMiddleware, max_bytes=MAX_REQUEST_BYTES)

    @app.get("/healthz", include_in_schema=False)
    def healthz():
        # Health reveals no dependency, token or cluster metadata.
        return {"status": "ok"}

    def readiness_satisfied() -> bool:
        if app.state.executor is None or len(app.state.token) < MIN_TOKEN_LENGTH:
            return False
        check = getattr(app.state.executor, "check_readiness", None)
        if callable(check):
            try:
                check()
            except Exception:
                # Do not expose namespace names, RBAC details or cluster errors.
                return False
        return True

    def unavailable() -> HTTPException:
        return HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                             detail="runner unavailable")

    @app.get("/readyz", include_in_schema=False)
    def readyz():
        # Kubernetes and container liveness/readiness probes use this generic,
        # non-sensitive response. The backend uses the authenticated route below.
        if not readiness_satisfied():
            raise unavailable()
        return {"status": "ready"}

    @app.get("/internal/readyz", include_in_schema=False)
    def internal_readyz(authorization: str | None = Header(default=None)):
        expected = app.state.token
        if len(expected) < MIN_TOKEN_LENGTH:
            raise unavailable()
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized")
        supplied = authorization[7:]
        if not supplied or not hmac.compare_digest(supplied.encode("utf-8"), expected.encode("utf-8")):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized")
        if not readiness_satisfied():
            raise unavailable()
        return {"status": "ready"}

    @app.post("/v1/execute", response_model=ExecuteResponse)
    async def execute(payload: ExecuteRequest, authorization: str | None = Header(default=None)):
        expected = app.state.token
        if len(expected) < MIN_TOKEN_LENGTH:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="runner unavailable")
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized")
        supplied = authorization[7:]
        if not supplied or not hmac.compare_digest(supplied.encode("utf-8"), expected.encode("utf-8")):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized")
        if app.state.executor is None:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="runner unavailable")
        try:
            from starlette.concurrency import run_in_threadpool
            result = await run_in_threadpool(app.state.executor.execute, payload)
            return ExecuteResponse.model_validate(result)
        except RunnerBusy:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="runner capacity exhausted")
        except Exception:
            # Never expose internal cluster errors, source, stdin or compiler output.
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="runner unavailable")

    return app


app = create_app()
