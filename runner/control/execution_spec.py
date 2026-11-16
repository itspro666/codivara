"""Pure Kubernetes Secret/Job builders; easy to review and test without a cluster."""
from __future__ import annotations

import re
from typing import Any


DIGEST_RE = re.compile(r"^.+@sha256:[0-9a-f]{64}$")


def require_digest_image(image: str) -> str:
    if not DIGEST_RE.fullmatch(image or ""):
        raise ValueError("RUNNER_AGENT_IMAGE must be pinned by an immutable sha256 digest")
    return image


def make_secret(name: str, namespace: str, source: str, stdin: str, language: str,
                owner_reference: dict[str, Any] | None = None) -> dict[str, Any]:
    metadata: dict[str, Any] = {
        "name": name,
        "namespace": namespace,
        "labels": {"app.kubernetes.io/name": "codivara-runner-execution"},
    }
    if owner_reference is not None:
        metadata["ownerReferences"] = [owner_reference]
    return {
        "apiVersion": "v1",
        "kind": "Secret",
        "metadata": metadata,
        "type": "Opaque",
        "immutable": True,
        "stringData": {"source_code": source, "stdin_data": stdin, "language": language},
    }


def make_job(
    *, job_name: str, namespace: str, secret_name: str, image: str,
    memory_limit_mb: int, time_limit_ms: int, compile_timeout_ms: int,
    output_limit_bytes: int, suspend: bool = False,
) -> dict[str, Any]:
    image = require_digest_image(image)
    # Agent overhead is reserved separately; the program has its own runtime cap.
    pod_memory_mb = max(256, memory_limit_mb) + 96
    deadline = max(20, min(90, ((time_limit_ms + compile_timeout_ms + 999) // 1000) + 15))
    labels = {
        "app.kubernetes.io/name": "codivara-runner-execution",
        "codivara.io/job": job_name,
    }
    return {
        "apiVersion": "batch/v1",
        "kind": "Job",
        "metadata": {"name": job_name, "namespace": namespace, "labels": labels},
        "spec": {
            "backoffLimit": 0,
            "suspend": suspend,
            "activeDeadlineSeconds": deadline,
            "ttlSecondsAfterFinished": 60,
            "template": {
                "metadata": {"labels": labels},
                "spec": {
                    "runtimeClassName": "gvisor",
                    "restartPolicy": "Never",
                    "automountServiceAccountToken": False,
                    "enableServiceLinks": False,
                    "hostNetwork": False,
                    "hostPID": False,
                    "hostIPC": False,
                    "shareProcessNamespace": False,
                    "terminationGracePeriodSeconds": 0,
                    "securityContext": {
                        "runAsNonRoot": True,
                        "runAsUser": 10001,
                        "runAsGroup": 10001,
                        "fsGroup": 10001,
                        "seccompProfile": {"type": "RuntimeDefault"},
                    },
                    "containers": [{
                        "name": "runner-agent",
                        "image": image,
                        "imagePullPolicy": "IfNotPresent",
                        "command": ["python3", "-m", "runner_agent.agent"],
                        "env": [
                            {"name": "RUNNER_TIME_LIMIT_MS", "value": str(time_limit_ms)},
                            {"name": "RUNNER_MEMORY_LIMIT_MB", "value": str(memory_limit_mb)},
                            {"name": "RUNNER_OUTPUT_LIMIT_BYTES", "value": str(output_limit_bytes)},
                            {"name": "RUNNER_COMPILE_TIMEOUT_MS", "value": str(compile_timeout_ms)},
                        ],
                        "securityContext": {
                            "allowPrivilegeEscalation": False,
                            "readOnlyRootFilesystem": True,
                            "runAsNonRoot": True,
                            "runAsUser": 10001,
                            "capabilities": {"drop": ["ALL"]},
                            "seccompProfile": {"type": "RuntimeDefault"},
                        },
                        "resources": {
                            "requests": {"cpu": "100m", "memory": f"{pod_memory_mb}Mi", "ephemeral-storage": "16Mi"},
                            "limits": {"cpu": "1", "memory": f"{pod_memory_mb}Mi", "ephemeral-storage": "128Mi"},
                        },
                        "volumeMounts": [
                            {"name": "runner-input", "mountPath": "/runner-input", "readOnly": True},
                            {"name": "runner-work", "mountPath": "/tmp/work", "readOnly": False},
                        ],
                    }],
                    "volumes": [
                        {"name": "runner-input", "secret": {"secretName": secret_name, "defaultMode": 288}},
                        {"name": "runner-work", "emptyDir": {"medium": "Memory", "sizeLimit": "64Mi"}},
                    ],
                },
            },
        },
    }
