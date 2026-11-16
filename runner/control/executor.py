"""Bounded parallel testcase orchestration; every testcase receives its own Pod."""
from __future__ import annotations

import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any


class RunnerBusy(RuntimeError):
    pass


class SubmissionExecutor:
    def __init__(self, gateway: Any, max_concurrent: int = 2, max_parallel_tests: int = 4):
        self.gateway = gateway
        self._slots = threading.BoundedSemaphore(max(1, min(max_concurrent, 4)))
        self._test_pool = ThreadPoolExecutor(
            max_workers=max(1, min(max_parallel_tests, 4)),
            thread_name_prefix="codivara-isolated-case",
        )

    def check_readiness(self) -> None:
        check = getattr(self.gateway, "check_readiness", None)
        if callable(check):
            check()

    def close(self) -> None:
        self._test_pool.shutdown(wait=True, cancel_futures=True)

    def execute(self, request: Any) -> dict[str, Any]:
        # Re-check immediately before admitting untrusted work. Kubernetes readiness
        # probes remove an unhealthy Pod from Service endpoints, but a request that
        # races a policy/RuntimeClass change must also fail closed at the executor.
        self.check_readiness()
        if not self._slots.acquire(timeout=0.25):
            raise RunnerBusy("runner capacity is temporarily exhausted")

        futures = []
        first_error: BaseException | None = None
        compile_error = False
        results_by_id: dict[int, dict[str, Any]] = {}

        try:
            payload = request.model_dump(mode="json") if hasattr(request, "model_dump") else request
            expected_ids = [int(test["testCaseId"]) for test in payload["tests"]]
            expected_set = set(expected_ids)
            if len(expected_ids) != len(expected_set):
                raise RuntimeError("request contains duplicate testcase identifiers")
            if not expected_ids:
                raise RuntimeError("request contains no testcases")

            futures = [
                self._test_pool.submit(self.gateway.execute_one, payload, test_case)
                for test_case in payload["tests"]
            ]

            for future in as_completed(futures):
                if future.cancelled():
                    continue
                try:
                    result = future.result()
                    if not isinstance(result, dict):
                        raise RuntimeError("runner returned a non-object testcase result")
                    if result.get("compileStatus") == "COMPILE_ERROR":
                        compile_error = True
                        # A compile failure is common to all cases. Stop queued work;
                        # already-running Pods are allowed to finish and clean up.
                        for pending in futures:
                            if pending is not future:
                                pending.cancel()
                        continue

                    test_id = result.get("testCaseId")
                    if not isinstance(test_id, int) or test_id not in expected_set:
                        raise RuntimeError("runner returned an unknown testcase identifier")
                    if test_id in results_by_id:
                        raise RuntimeError("runner returned duplicate testcase result")
                    results_by_id[test_id] = result
                except BaseException as exc:
                    if first_error is None:
                        first_error = exc
                    for pending in futures:
                        if pending is not future:
                            pending.cancel()

            if first_error is not None:
                raise RuntimeError("runner testcase execution failed") from first_error
            if compile_error:
                return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
            if set(results_by_id) != expected_set:
                raise RuntimeError("runner omitted testcase results")

            ordered = [results_by_id[test_id] for test_id in expected_ids]
            return {"compileStatus": "SUCCESS", "compilerMessage": "", "results": ordered}
        finally:
            self._slots.release()
