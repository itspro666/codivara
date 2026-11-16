"""Kubernetes gVisor job gateway. Each testcase receives a fresh one-test sandbox."""
from __future__ import annotations

import json
import os
import time
import uuid
from typing import Any

from .execution_spec import make_job, make_secret, require_digest_image


class SandboxError(RuntimeError):
    pass


class KubernetesGateway:
    def __init__(self, *, batch_api: Any, core_api: Any, namespace: str, image: str,
                 networking_api: Any | None = None, node_api: Any | None = None,
                 wait_seconds: int = 60, poll_seconds: float = 0.2,
                 quota_name: str = "codivara-runner-jobs-capacity",
                 network_policy_name: str = "deny-all-sandbox-network",
                 runtime_class_name: str = "gvisor"):
        self.batch = batch_api
        self.core = core_api
        self.networking = networking_api
        self.node = node_api
        self.namespace = namespace
        self.image = require_digest_image(image)
        self.quota_name = quota_name
        self.network_policy_name = network_policy_name
        self.runtime_class_name = runtime_class_name
        self.wait_seconds = max(10, min(wait_seconds, 90))
        self.poll_seconds = max(0.1, min(poll_seconds, 1.0))

    @classmethod
    def in_cluster(cls) -> "KubernetesGateway":
        from kubernetes import client, config
        config.load_incluster_config()
        namespace = os.environ.get("RUNNER_JOBS_NAMESPACE", "codivara-runner-jobs")
        image = os.environ.get("RUNNER_AGENT_IMAGE", "")
        require_digest_image(image)
        return cls(
            batch_api=client.BatchV1Api(),
            core_api=client.CoreV1Api(),
            networking_api=client.NetworkingV1Api(),
            node_api=client.NodeV1Api(),
            namespace=namespace,
            image=image,
        )

    @staticmethod
    def _field(value: Any, name: str, default: Any = None) -> Any:
        if isinstance(value, dict):
            return value.get(name, default)
        return getattr(value, name, default)

    def check_readiness(self) -> None:
        """Fail closed unless the cluster has the exact isolation controls this runner needs.

        This performs read-only metadata checks. It never reads Secret resources or
        Secret contents. RuntimeClass and Namespace lookups are narrowly constrained
        by the runner service account's resourceNames-scoped ClusterRole.
        """
        if self.networking is None or self.node is None:
            raise SandboxError("runner readiness APIs are not configured")

        namespace = self.core.read_namespace(self.namespace)
        metadata = self._field(namespace, "metadata", {})
        labels = self._field(metadata, "labels", {}) or {}
        required_psa = {
            "pod-security.kubernetes.io/enforce": "restricted",
            "pod-security.kubernetes.io/audit": "restricted",
            "pod-security.kubernetes.io/warn": "restricted",
        }
        if any(labels.get(key) != expected for key, expected in required_psa.items()):
            raise SandboxError("execution namespace does not enforce Restricted Pod Security")

        runtime = self.node.read_runtime_class(self.runtime_class_name)
        if self._field(runtime, "handler") != "runsc":
            raise SandboxError("gVisor RuntimeClass handler is not runsc")

        quota = self.core.read_namespaced_resource_quota(self.quota_name, self.namespace)
        quota_spec = self._field(quota, "spec", {})
        hard = self._field(quota_spec, "hard", {}) or {}
        for key, minimum in (("pods", 8), ("count/jobs.batch", 8), ("count/secrets", 10)):
            try:
                actual = int(str(hard.get(key, "0")))
            except (TypeError, ValueError):
                actual = 0
            if actual < minimum:
                raise SandboxError("execution namespace ResourceQuota is below the safe capacity baseline")

        # NetworkPolicies are additive: a second policy can re-open traffic even
        # when this named policy denies everything. The execution namespace is
        # dedicated, so fail closed unless this is its only NetworkPolicy.
        policy_list = self.networking.list_namespaced_network_policy(self.namespace)
        policies = self._field(policy_list, "items", []) or []
        if len(policies) != 1:
            raise SandboxError("execution namespace must contain exactly one NetworkPolicy")
        policy = policies[0]
        policy_metadata = self._field(policy, "metadata", {})
        policy_name = self._field(policy_metadata, "name")
        if policy_name != self.network_policy_name:
            raise SandboxError("execution namespace NetworkPolicy name is unexpected")
        policy_spec = self._field(policy, "spec", {})
        selector = self._field(policy_spec, "pod_selector", {})
        match_labels = self._field(selector, "match_labels", {}) or {}
        match_expressions = self._field(selector, "match_expressions", []) or []
        policy_types = set(self._field(policy_spec, "policy_types", []) or [])
        ingress = self._field(policy_spec, "ingress", []) or []
        egress = self._field(policy_spec, "egress", []) or []
        if (match_labels != {"app.kubernetes.io/name": "codivara-runner-execution"}
                or match_expressions):
            raise SandboxError("execution deny-all NetworkPolicy has an unexpected selector")
        if not {"Ingress", "Egress"}.issubset(policy_types) or ingress or egress:
            raise SandboxError("execution NetworkPolicy does not deny all ingress and egress")

    def _verify_admitted_pod(self, pod: Any, *, job_name: str, job_uid: str,
                             secret_name: str, limits: dict[str, int]) -> None:
        """Verify the actual Pod admitted by Kubernetes before trusting its result.

        Admission webhooks and cluster defaults can change a Job's Pod template.
        Check the created Pod, not only the desired Job manifest, so a sidecar,
        hostPath, service token, different runtime or weakened security context
        causes the testcase to fail closed.
        """
        def require(condition: bool, message: str) -> None:
            if not condition:
                raise SandboxError(message)

        metadata = self._field(pod, "metadata", {})
        require(self._field(metadata, "namespace") == self.namespace,
                "sandbox Pod was admitted into an unexpected namespace")
        labels = self._field(metadata, "labels", {}) or {}
        require(labels.get("app.kubernetes.io/name") == "codivara-runner-execution"
                and labels.get("codivara.io/job") == job_name,
                "sandbox Pod labels do not match the submitted Job")
        owners = self._field(metadata, "owner_references", []) or []
        require(len(owners) == 1 and any(self._field(owner, "kind") == "Job"
                    and self._field(owner, "name") == job_name
                    and self._field(owner, "uid") == job_uid
                    and self._field(owner, "controller") is True for owner in owners),
                "sandbox Pod is not controlled by the submitted Job")

        pod_spec = self._field(pod, "spec", {})
        require(self._field(pod_spec, "runtime_class_name") == "gvisor",
                "admitted sandbox Pod is not using the gVisor RuntimeClass")
        require(self._field(pod_spec, "automount_service_account_token") is False,
                "admitted sandbox Pod may receive a service-account token")
        require(self._field(pod_spec, "enable_service_links") is False,
                "admitted sandbox Pod has Kubernetes service links enabled")
        for field in ("host_network", "host_pid", "host_ipc", "share_process_namespace"):
            require(self._field(pod_spec, field) is not True,
                    "admitted sandbox Pod enables a host namespace")
        require(not (self._field(pod_spec, "init_containers", []) or [])
                and not (self._field(pod_spec, "ephemeral_containers", []) or []),
                "admitted sandbox Pod contains an unexpected auxiliary container")

        pod_security = self._field(pod_spec, "security_context", {})
        require(self._field(pod_security, "run_as_non_root") is True
                and self._field(pod_security, "run_as_user") == 10001
                and self._field(pod_security, "run_as_group") == 10001,
                "admitted sandbox Pod has an unexpected process identity")
        pod_seccomp = self._field(self._field(pod_security, "seccomp_profile", {}), "type")
        require(pod_seccomp == "RuntimeDefault",
                "admitted sandbox Pod does not use the RuntimeDefault seccomp profile")

        containers = self._field(pod_spec, "containers", []) or []
        require(len(containers) == 1, "admitted sandbox Pod must contain exactly one container")
        container = containers[0]
        require(self._field(container, "name") == "runner-agent"
                and self._field(container, "image") == self.image
                and self._field(container, "image_pull_policy") == "IfNotPresent"
                and self._field(container, "command") == ["python3", "-m", "runner_agent.agent"]
                and not (self._field(container, "args", []) or []),
                "admitted sandbox container differs from the pinned runner agent")
        require(not (self._field(container, "ports", []) or [])
                and not (self._field(container, "env_from", []) or [])
                and not (self._field(container, "volume_devices", []) or [])
                and self._field(container, "stdin") is not True
                and self._field(container, "tty") is not True
                and self._field(container, "lifecycle") is None,
                "admitted sandbox container exposes an unexpected process interface")

        container_security = self._field(container, "security_context", {})
        capabilities = self._field(container_security, "capabilities", {})
        require(self._field(container_security, "privileged") is not True
                and self._field(container_security, "allow_privilege_escalation") is False
                and self._field(container_security, "read_only_root_filesystem") is True
                and self._field(container_security, "run_as_non_root") is True
                and self._field(container_security, "run_as_user") == 10001
                and self._field(container_security, "proc_mount") not in {"Unmasked"}
                and self._field(capabilities, "drop", []) == ["ALL"]
                and not (self._field(capabilities, "add", []) or []),
                "admitted sandbox container has a weakened security context")
        container_seccomp = self._field(
            self._field(container_security, "seccomp_profile", {}), "type")
        require(container_seccomp == "RuntimeDefault",
                "admitted sandbox container does not use RuntimeDefault seccomp")

        expected_env = {
            "RUNNER_TIME_LIMIT_MS": str(limits["timeLimitMs"]),
            "RUNNER_MEMORY_LIMIT_MB": str(limits["memoryLimitMb"]),
            "RUNNER_OUTPUT_LIMIT_BYTES": str(limits["outputLimitBytes"]),
            "RUNNER_COMPILE_TIMEOUT_MS": str(limits["compileTimeoutMs"]),
        }
        env_items = self._field(container, "env", []) or []
        env_map = {self._field(item, "name"): item for item in env_items}
        require(len(env_items) == len(expected_env) and set(env_map) == set(expected_env),
                "admitted sandbox container has unexpected environment variables")
        for name, expected_value in expected_env.items():
            item = env_map[name]
            require(self._field(item, "value") == expected_value
                    and self._field(item, "value_from") is None,
                    "admitted sandbox container environment differs from execution limits")

        volumes = self._field(pod_spec, "volumes", []) or []
        volume_map = {self._field(volume, "name"): volume for volume in volumes}
        require(len(volumes) == 2 and set(volume_map) == {"runner-input", "runner-work"},
                "admitted sandbox Pod contains an unexpected volume")
        input_secret = self._field(volume_map["runner-input"], "secret", {})
        require(self._field(input_secret, "secret_name") == secret_name,
                "admitted sandbox Pod mounts an unexpected testcase Secret")
        work_volume = self._field(volume_map["runner-work"], "empty_dir", {})
        require(self._field(work_volume, "medium") == "Memory"
                and self._field(work_volume, "size_limit") == "64Mi",
                "admitted sandbox workspace is not bounded in-memory storage")
        mounts = self._field(container, "volume_mounts", []) or []
        mount_map = {self._field(mount, "name"): mount for mount in mounts}
        require(len(mounts) == 2 and set(mount_map) == {"runner-input", "runner-work"}
                and self._field(mount_map["runner-input"], "mount_path") == "/runner-input"
                and self._field(mount_map["runner-input"], "read_only") is True
                and self._field(mount_map["runner-work"], "mount_path") == "/tmp/work"
                and self._field(mount_map["runner-work"], "read_only") is not True,
                "admitted sandbox container has an unexpected volume mount")

        pod_memory_mb = max(256, limits["memoryLimitMb"]) + 96
        expected_requests = {
            "cpu": "100m", "memory": f"{pod_memory_mb}Mi", "ephemeral-storage": "16Mi",
        }
        expected_limits = {
            "cpu": "1", "memory": f"{pod_memory_mb}Mi", "ephemeral-storage": "128Mi",
        }
        resources = self._field(container, "resources", {})
        for field, expected in (("requests", expected_requests), ("limits", expected_limits)):
            actual = self._field(resources, field, {}) or {}
            require(set(actual) == set(expected)
                    and all(str(actual[key]) == value for key, value in expected.items()),
                    "admitted sandbox container resource bounds differ from the approved limits")

    def execute_one(self, request: dict[str, Any], test_case: dict[str, Any]) -> dict[str, Any]:
        suffix = uuid.uuid4().hex[:16]
        job_name = f"codivara-exec-{suffix}"
        secret_name = f"codivara-input-{suffix}"
        job = make_job(
            job_name=job_name, namespace=self.namespace, secret_name=secret_name, image=self.image,
            memory_limit_mb=request["limits"]["memoryLimitMb"],
            time_limit_ms=request["limits"]["timeLimitMs"],
            compile_timeout_ms=request["limits"]["compileTimeoutMs"],
            output_limit_bytes=request["limits"]["outputLimitBytes"],
            suspend=True,
        )
        created_secret = False
        created_job = False
        job_uid = None
        try:
            # Create the Job suspended to obtain its UID. The per-case Secret is
            # owned by that Job, so Kubernetes garbage collection removes it even
            # if the control process dies before best-effort explicit cleanup.
            created = self.batch.create_namespaced_job(self.namespace, job)
            created_job = True
            job_uid = getattr(getattr(created, "metadata", None), "uid", None)
            if not job_uid:
                raise SandboxError("sandbox job did not receive a UID")
            owner_reference = {
                "apiVersion": "batch/v1", "kind": "Job", "name": job_name,
                "uid": job_uid, "controller": True, "blockOwnerDeletion": False,
            }
            secret = make_secret(secret_name, self.namespace, request["sourceCode"],
                                 test_case["stdin"], request["language"], owner_reference)
            self.core.create_namespaced_secret(self.namespace, secret)
            created_secret = True
            self.batch.patch_namespaced_job(job_name, self.namespace, {"spec": {"suspend": False}})
            deadline = time.monotonic() + self.wait_seconds
            final = None
            while time.monotonic() < deadline:
                current = self.batch.read_namespaced_job(job_name, self.namespace)
                status = getattr(current, "status", None)
                if status and getattr(status, "succeeded", 0):
                    final = "SUCCEEDED"
                    break
                if status and getattr(status, "failed", 0):
                    final = "FAILED"
                    break
                time.sleep(self.poll_seconds)
            if final is None:
                raise SandboxError("sandbox job timed out")
            pods = self.core.list_namespaced_pod(
                self.namespace, label_selector=f"codivara.io/job={job_name}"
            ).items
            if len(pods) != 1:
                raise SandboxError("sandbox job did not create exactly one Pod")
            pod = pods[0]
            self._verify_admitted_pod(
                pod, job_name=job_name, job_uid=job_uid, secret_name=secret_name,
                limits=request["limits"],
            )
            if final == "FAILED":
                reason = self._termination_reason(pod)
                if reason == "OOMKilled":
                    return self._result(test_case["testCaseId"], "MEMORY_LIMIT_EXCEEDED")
                if reason in {"DeadlineExceeded", "DeadlineExceededByKubelet"}:
                    return self._result(test_case["testCaseId"], "TIME_LIMIT_EXCEEDED")
            logs = self.core.read_namespaced_pod_log(
                pod.metadata.name, self.namespace, container="runner-agent", tail_lines=10, limit_bytes=500_000
            )
            payload = json.loads(logs)
            if payload.get("compileStatus") == "COMPILE_ERROR":
                return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
            result = payload.get("result")
            if not isinstance(result, dict):
                raise SandboxError("sandbox returned malformed result")
            result["testCaseId"] = test_case["testCaseId"]
            return result
        finally:
            # Best-effort immediate deletion; Job TTL remains a second cleanup mechanism.
            if created_job:
                try:
                    self.batch.delete_namespaced_job(job_name, self.namespace, propagation_policy="Foreground")
                except Exception:
                    pass
            if created_secret:
                try:
                    self.core.delete_namespaced_secret(secret_name, self.namespace)
                except Exception:
                    pass

    @staticmethod
    def _termination_reason(pod: Any) -> str | None:
        statuses = getattr(getattr(pod, "status", None), "container_statuses", None) or []
        for status in statuses:
            terminated = getattr(getattr(status, "state", None), "terminated", None)
            if terminated:
                return getattr(terminated, "reason", None)
        return None

    @staticmethod
    def _result(test_case_id: int, status: str) -> dict[str, Any]:
        return {
            "testCaseId": test_case_id, "status": status, "stdout": "", "stderr": "",
            "exitCode": None, "executionTimeMs": 0, "memoryMb": 0,
        }
