from __future__ import annotations

import json
import re
import time
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from fastapi.testclient import TestClient

from runner.control.app import create_app
from runner.control.execution_spec import make_job, make_secret, require_digest_image
from runner.control.executor import SubmissionExecutor
from runner.control.kubernetes_gateway import KubernetesGateway, SandboxError

TOKEN = "codivara-test-runner-token-longer-than-32-bytes"
IMAGE = "ghcr.io/example/codivara-runner-agent@sha256:" + "a" * 64


def request_payload() -> dict:
    return {
        "submissionId": "a1b2c3d4-e5f6-4789-8123-456789abcdef",
        "language": "python",
        "languageVersion": "Python 3.12",
        "sourceCode": "print(42)",
        "tests": [{"testCaseId": 21, "stdin": ""}],
        "limits": {"timeLimitMs": 1000, "memoryLimitMb": 128,
                   "outputLimitBytes": 16384, "compileTimeoutMs": 5000},
    }


class FakeExecutor:
    def execute(self, payload):
        return {"compileStatus": "SUCCESS", "compilerMessage": "", "results": [{
            "testCaseId": 21, "status": "COMPLETED", "stdout": "42\n", "stderr": "",
            "exitCode": 0, "executionTimeMs": 3, "memoryMb": 12,
        }]}


class RunnerServiceTests(unittest.TestCase):
    def test_authenticated_protocol_v1_and_response(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        response = client.post("/v1/execute", json=request_payload(), headers={"Authorization": f"Bearer {TOKEN}"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["results"][0]["stdout"], "42\n")

    def test_missing_or_wrong_token_is_rejected(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        self.assertEqual(client.post("/v1/execute", json=request_payload()).status_code, 401)
        self.assertEqual(client.post("/v1/execute", json=request_payload(), headers={"Authorization": "Bearer wrong"}).status_code, 401)

    def test_expected_output_and_unknown_fields_are_rejected(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        payload = request_payload()
        payload["tests"][0]["expectedOutput"] = "42"
        response = client.post("/v1/execute", json=payload, headers={"Authorization": f"Bearer {TOKEN}"})
        self.assertEqual(response.status_code, 422)

    def test_utf8_source_and_stdin_byte_limits_are_enforced(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        headers = {"Authorization": f"Bearer {TOKEN}"}

        payload = request_payload()
        payload["sourceCode"] = "🙂" * 8193  # 32,772 UTF-8 bytes while below the character limit.
        self.assertEqual(client.post("/v1/execute", json=payload, headers=headers).status_code, 422)

        payload = request_payload()
        payload["tests"][0]["stdin"] = "é" * 8193  # 16,386 UTF-8 bytes.
        self.assertEqual(client.post("/v1/execute", json=payload, headers=headers).status_code, 422)

        payload = request_payload()
        payload["sourceCode"] = "print('x')\u0000"
        self.assertEqual(client.post("/v1/execute", json=payload, headers=headers).status_code, 422)

    def test_case_count_and_execution_limits_are_bounded(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        headers = {"Authorization": f"Bearer {TOKEN}"}

        payload = request_payload()
        payload["tests"] = [{"testCaseId": index + 1, "stdin": ""} for index in range(51)]
        self.assertEqual(client.post("/v1/execute", json=payload, headers=headers).status_code, 422)

        payload = request_payload()
        payload["limits"]["timeLimitMs"] = 10_001
        self.assertEqual(client.post("/v1/execute", json=payload, headers=headers).status_code, 422)

    def test_duplicate_test_ids_and_language_mismatch_are_rejected(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        payload = request_payload()
        payload["tests"].append(dict(payload["tests"][0]))
        self.assertEqual(client.post("/v1/execute", json=payload, headers={"Authorization": f"Bearer {TOKEN}"}).status_code, 422)
        payload = request_payload()
        payload["languageVersion"] = "Java 21"
        self.assertEqual(client.post("/v1/execute", json=payload, headers={"Authorization": f"Bearer {TOKEN}"}).status_code, 422)

    def test_runner_unconfigured_is_not_ready_and_fails_closed(self):
        client = TestClient(create_app(None, ""))
        self.assertEqual(client.get("/readyz").status_code, 503)
        self.assertEqual(client.post("/v1/execute", json=request_payload(), headers={"Authorization": f"Bearer {TOKEN}"}).status_code, 503)

    def test_short_service_token_never_makes_runner_ready(self):
        client = TestClient(create_app(FakeExecutor(), "too-short"))
        self.assertEqual(client.get("/readyz").status_code, 503)
        self.assertEqual(client.post("/v1/execute", json=request_payload(), headers={"Authorization": "Bearer too-short"}).status_code, 503)

    def test_internal_readiness_requires_the_service_bearer_token(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        self.assertEqual(client.get("/internal/readyz").status_code, 401)
        self.assertEqual(client.get("/internal/readyz", headers={"Authorization": "Bearer wrong"}).status_code, 401)
        response = client.get("/internal/readyz", headers={"Authorization": f"Bearer {TOKEN}"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_readiness_failure_is_generic_and_fails_closed(self):
        class UnreadyExecutor(FakeExecutor):
            def check_readiness(self):
                raise RuntimeError("private cluster or RBAC diagnostic")

        response = TestClient(create_app(UnreadyExecutor(), TOKEN)).get("/readyz")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"detail": "runner unavailable"})
        self.assertNotIn("private cluster", response.text)

    def test_request_body_limit_rejects_declared_oversize_before_parsing(self):
        client = TestClient(create_app(FakeExecutor(), TOKEN))
        response = client.post("/v1/execute", content=b"{}", headers={
            "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
            "Content-Length": str(6 * 1024 * 1024 + 1),
        })
        self.assertEqual(response.status_code, 413)

    def test_request_body_limit_rejects_missing_content_length(self):
        from runner.control.app import RequestBodyLimitMiddleware
        # ASGI-level check because ordinary HTTP clients automatically add Content-Length.
        app = RequestBodyLimitMiddleware(lambda scope, receive, send: None)
        sent = []
        async def receive():
            return {"type": "http.request", "body": b"{}", "more_body": False}
        async def send(message):
            sent.append(message)
        import asyncio
        asyncio.run(app({"type": "http", "method": "POST", "path": "/v1/execute", "headers": []}, receive, send))
        self.assertEqual(sent[0]["status"], 411)

    def test_request_body_limit_checks_actual_stream_size_and_duplicate_lengths(self):
        import asyncio
        from runner.control.app import RequestBodyLimitMiddleware
        sent = []
        async def send(message):
            sent.append(message)
        async def receive_large():
            return {"type": "http.request", "body": b"x" * (6 * 1024 * 1024 + 1), "more_body": False}
        async def drain(scope, receive, send):
            while True:
                message = await receive()
                if not message.get("more_body", False):
                    break
        middleware = RequestBodyLimitMiddleware(drain)
        scope = {"type": "http", "method": "POST", "path": "/v1/execute",
                 "headers": [(b"content-length", b"1")]}
        asyncio.run(middleware(scope, receive_large, send))
        self.assertEqual(sent[0]["status"], 413)

        sent.clear()
        async def receive_small():
            return {"type": "http.request", "body": b"{}", "more_body": False}
        scope["headers"] = [(b"content-length", b"2"), (b"content-length", b"2")]
        asyncio.run(middleware(scope, receive_small, send))
        self.assertEqual(sent[0]["status"], 400)


class KubernetesIsolationSpecTests(unittest.TestCase):
    @staticmethod
    def readiness_gateway(*, labels=None, handler="runsc", hard=None, ingress=None, egress=None,
                          selector=None, policy_types=None):
        core = Mock()
        core.read_namespace.return_value = SimpleNamespace(metadata=SimpleNamespace(labels=labels or {
            "pod-security.kubernetes.io/enforce": "restricted",
            "pod-security.kubernetes.io/audit": "restricted",
            "pod-security.kubernetes.io/warn": "restricted",
        }))
        core.read_namespaced_resource_quota.return_value = SimpleNamespace(spec=SimpleNamespace(hard=hard or {
            "pods": "8", "count/jobs.batch": "8", "count/secrets": "10",
        }))
        networking = Mock()
        networking.list_namespaced_network_policy.return_value = SimpleNamespace(items=[
            SimpleNamespace(
                metadata=SimpleNamespace(name="deny-all-sandbox-network"),
                spec=SimpleNamespace(
                    pod_selector=SimpleNamespace(
                        match_labels=selector or {
                            "app.kubernetes.io/name": "codivara-runner-execution",
                        },
                        match_expressions=[],
                    ),
                    policy_types=policy_types or ["Ingress", "Egress"],
                    ingress=[] if ingress is None else ingress,
                    egress=[] if egress is None else egress,
                ),
            )
        ])
        node = Mock()
        node.read_runtime_class.return_value = SimpleNamespace(handler=handler)
        return KubernetesGateway(batch_api=Mock(), core_api=core, networking_api=networking,
                                 node_api=node, namespace="codivara-runner-jobs", image=IMAGE)

    def test_readiness_passes_only_with_expected_cluster_isolation_controls(self):
        gateway = self.readiness_gateway()
        gateway.check_readiness()
        gateway.core.read_namespace.assert_called_once_with("codivara-runner-jobs")
        gateway.core.read_namespaced_resource_quota.assert_called_once_with(
            "codivara-runner-jobs-capacity", "codivara-runner-jobs")
        gateway.networking.list_namespaced_network_policy.assert_called_once_with(
            "codivara-runner-jobs")
        gateway.node.read_runtime_class.assert_called_once_with("gvisor")
        gateway.core.read_namespaced_secret.assert_not_called()

    def test_readiness_rejects_non_restricted_namespace(self):
        labels = {
            "pod-security.kubernetes.io/enforce": "baseline",
            "pod-security.kubernetes.io/audit": "restricted",
            "pod-security.kubernetes.io/warn": "restricted",
        }
        with self.assertRaises(SandboxError):
            self.readiness_gateway(labels=labels).check_readiness()

    def test_readiness_rejects_non_runsc_runtime_class(self):
        with self.assertRaises(SandboxError):
            self.readiness_gateway(handler="runc").check_readiness()

    def test_readiness_rejects_insufficient_execution_quotas(self):
        with self.assertRaises(SandboxError):
            self.readiness_gateway(hard={
                "pods": "4", "count/jobs.batch": "8", "count/secrets": "10",
            }).check_readiness()

    def test_readiness_rejects_execution_network_policy_that_allows_egress(self):
        with self.assertRaises(SandboxError):
            self.readiness_gateway(egress=[{"to": [{"ipBlock": {"cidr": "0.0.0.0/0"}}]}]).check_readiness()

    def test_readiness_rejects_policy_that_does_not_select_execution_pods(self):
        with self.assertRaises(SandboxError):
            self.readiness_gateway(selector={"app.kubernetes.io/name": "other"}).check_readiness()

    def test_readiness_rejects_additional_network_policies_that_could_reopen_access(self):
        gateway = self.readiness_gateway()
        gateway.networking.list_namespaced_network_policy.return_value.items.append(
            SimpleNamespace(metadata=SimpleNamespace(name="unexpected-allow-egress"), spec=SimpleNamespace())
        )
        with self.assertRaises(SandboxError):
            gateway.check_readiness()

    def test_readiness_rejects_restrictive_match_expression_selector(self):
        gateway = self.readiness_gateway()
        policy = gateway.networking.list_namespaced_network_policy.return_value.items[0]
        policy.spec.pod_selector.match_expressions = [
            {"key": "tier", "operator": "In", "values": ["special"]}
        ]
        with self.assertRaises(SandboxError):
            gateway.check_readiness()

    def test_readiness_rejects_extra_selector_label_that_excludes_runner_pods(self):
        gateway = self.readiness_gateway()
        policy = gateway.networking.list_namespaced_network_policy.return_value.items[0]
        policy.spec.pod_selector.match_labels["tier"] = "special"
        with self.assertRaises(SandboxError):
            gateway.check_readiness()

    def test_agent_image_must_be_digest_pinned(self):
        self.assertEqual(require_digest_image(IMAGE), IMAGE)
        with self.assertRaises(ValueError):
            require_digest_image("ghcr.io/example/runner-agent:latest")

    @staticmethod
    def admitted_pod(*, job_name="codivara-exec-unit", job_uid="job-uid", secret_name="codivara-input-unit"):
        job = make_job(job_name=job_name, namespace="codivara-runner-jobs",
                       secret_name=secret_name, image=IMAGE, memory_limit_mb=128,
                       time_limit_ms=1000, compile_timeout_ms=5000, output_limit_bytes=16384)
        pod_data = {
            "metadata": {
                "namespace": "codivara-runner-jobs",
                "name": "sandbox-pod",
                "labels": job["spec"]["template"]["metadata"]["labels"],
                "ownerReferences": [{"kind": "Job", "name": job_name, "uid": job_uid, "controller": True}],
            },
            "spec": job["spec"]["template"]["spec"],
        }

        def to_api_model(value):
            if isinstance(value, dict):
                attrs = {}
                map_fields = {"labels", "requests", "limits"}
                for key, item in value.items():
                    attr = re.sub(r"(?<!^)(?=[A-Z])", "_", key).lower()
                    attrs[attr] = dict(item) if key in map_fields else to_api_model(item)
                return SimpleNamespace(**attrs)
            if isinstance(value, list):
                return [to_api_model(item) for item in value]
            return value

        return to_api_model(pod_data)

    def test_admitted_pod_security_contract_accepts_the_expected_sandbox(self):
        gateway = self.readiness_gateway()
        gateway._verify_admitted_pod(
            self.admitted_pod(), job_name="codivara-exec-unit", job_uid="job-uid",
            secret_name="codivara-input-unit", limits=request_payload()["limits"],
        )

    def test_admitted_pod_security_contract_rejects_runtime_downgrade(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.runtime_class_name = "runc"
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_privilege_or_token_mutation(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.containers[0].security_context.privileged = True
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )
        pod = self.admitted_pod()
        pod.spec.automount_service_account_token = True
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_changed_resource_bounds(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.containers[0].resources.limits["memory"] = "4Gi"
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_duplicate_environment_and_unmasked_proc(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.containers[0].env.append(pod.spec.containers[0].env[0])
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )
        pod = self.admitted_pod()
        pod.spec.containers[0].security_context.proc_mount = "Unmasked"
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_injected_environment_sources(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.containers[0].env_from = [SimpleNamespace(config_map_ref=SimpleNamespace(name="unexpected"))]
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_sidecar_and_unexpected_volume(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.spec.containers.append(pod.spec.containers[0])
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )
        pod = self.admitted_pod()
        pod.spec.volumes.append(SimpleNamespace(name="host-etc", host_path=SimpleNamespace(path="/etc")))
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_admitted_pod_security_contract_rejects_wrong_owner_or_secret(self):
        gateway = self.readiness_gateway()
        pod = self.admitted_pod()
        pod.metadata.owner_references[0].uid = "another-job"
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )
        pod = self.admitted_pod()
        pod.spec.volumes[0].secret.secret_name = "different-testcase-secret"
        with self.assertRaises(SandboxError):
            gateway._verify_admitted_pod(
                pod, job_name="codivara-exec-unit", job_uid="job-uid",
                secret_name="codivara-input-unit", limits=request_payload()["limits"],
            )

    def test_job_has_gvisor_and_restricted_security_context(self):
        job = make_job(job_name="codivara-exec-unit", namespace="codivara-runner-jobs",
                       secret_name="codivara-input-unit", image=IMAGE, memory_limit_mb=128,
                       time_limit_ms=1000, compile_timeout_ms=5000, output_limit_bytes=16384)
        pod = job["spec"]["template"]["spec"]
        container = pod["containers"][0]
        self.assertEqual(pod["runtimeClassName"], "gvisor")
        self.assertFalse(job["spec"]["suspend"])
        self.assertFalse(pod["automountServiceAccountToken"])
        self.assertFalse(pod["hostNetwork"])
        self.assertFalse(pod["hostPID"])
        self.assertFalse(pod["hostIPC"])
        self.assertTrue(container["securityContext"]["readOnlyRootFilesystem"])
        self.assertFalse(container["securityContext"]["allowPrivilegeEscalation"])
        self.assertEqual(container["securityContext"]["capabilities"]["drop"], ["ALL"])
        self.assertTrue(all("hostPath" not in volume for volume in pod["volumes"]))

    def test_ephemeral_secret_contains_no_expected_output_or_other_cases(self):
        secret = make_secret("codivara-input-unit", "codivara-runner-jobs", "print(42)", "sample input", "python")
        self.assertTrue(secret["immutable"])
        self.assertEqual(set(secret["stringData"]), {"source_code", "stdin_data", "language"})
        self.assertNotIn("expected_stdout", secret["stringData"])
        self.assertNotIn("expectedOutput", secret["stringData"])
        owned_secret = make_secret("owned", "codivara-runner-jobs", "code", "input", "python", {
            "apiVersion": "batch/v1", "kind": "Job", "name": "owner", "uid": "abc",
            "controller": True, "blockOwnerDeletion": False,
        })
        self.assertEqual(owned_secret["metadata"]["ownerReferences"][0]["uid"], "abc")

    def test_gateway_cleans_owned_secret_and_job_when_resuming_fails(self):
        batch = Mock()
        batch.create_namespaced_job.return_value = SimpleNamespace(metadata=SimpleNamespace(uid="job-uid"))
        batch.patch_namespaced_job.side_effect = RuntimeError("simulated patch failure")
        core = Mock()
        gateway = KubernetesGateway(batch_api=batch, core_api=core, namespace="codivara-runner-jobs",
                                    image=IMAGE, wait_seconds=10, poll_seconds=0.1)
        with self.assertRaises(RuntimeError):
            gateway.execute_one(request_payload(), request_payload()["tests"][0])
        batch.delete_namespaced_job.assert_called_once()
        core.delete_namespaced_secret.assert_called_once()
        created_job = batch.create_namespaced_job.call_args.args[1]
        self.assertTrue(created_job["spec"]["suspend"])

    def test_gateway_cleans_job_and_secret_and_returns_only_one_case_result(self):
        batch = Mock()
        batch.create_namespaced_job.return_value = SimpleNamespace(metadata=SimpleNamespace(uid="job-uid"))
        batch.read_namespaced_job.return_value = SimpleNamespace(status=SimpleNamespace(succeeded=1, failed=0))
        core = Mock()
        def create_job(namespace, body):
            job_name = body["metadata"]["name"]
            secret_name = body["spec"]["template"]["spec"]["volumes"][0]["secret"]["secretName"]
            valid_pod = self.admitted_pod(job_name=job_name, secret_name=secret_name)
            valid_pod.status = SimpleNamespace(container_statuses=[])
            core.list_namespaced_pod.return_value = SimpleNamespace(items=[valid_pod])
            return SimpleNamespace(metadata=SimpleNamespace(uid="job-uid"))
        batch.create_namespaced_job.side_effect = create_job
        core.read_namespaced_pod_log.return_value = json.dumps({
            "compileStatus": "SUCCESS", "result": {"status": "COMPLETED", "stdout": "42\n",
            "stderr": "", "exitCode": 0, "executionTimeMs": 4, "memoryMb": 13}
        })
        gateway = KubernetesGateway(batch_api=batch, core_api=core, namespace="codivara-runner-jobs", image=IMAGE,
                                    wait_seconds=10, poll_seconds=0.1)
        request = request_payload()
        testcase = request["tests"][0]
        result = gateway.execute_one(request, testcase)
        self.assertEqual(result["testCaseId"], 21)
        self.assertEqual(result["stdout"], "42\n")
        batch.create_namespaced_job.assert_called_once()
        batch.patch_namespaced_job.assert_called_once_with(
            batch.create_namespaced_job.call_args.args[1]["metadata"]["name"],
            "codivara-runner-jobs", {"spec": {"suspend": False}},
        )
        core.create_namespaced_secret.assert_called_once()
        core.delete_namespaced_secret.assert_called_once()
        batch.delete_namespaced_job.assert_called_once()
        created_secret = core.create_namespaced_secret.call_args.args[1]
        self.assertNotIn("expected_stdout", created_secret["stringData"])
        self.assertEqual(created_secret["metadata"]["ownerReferences"][0]["uid"], "job-uid")

    def test_gateway_refuses_output_and_cleans_up_when_admitted_pod_is_mutated(self):
        batch = Mock()
        batch.read_namespaced_job.return_value = SimpleNamespace(status=SimpleNamespace(succeeded=1, failed=0))
        core = Mock()

        def create_job(namespace, body):
            job_name = body["metadata"]["name"]
            secret_name = body["spec"]["template"]["spec"]["volumes"][0]["secret"]["secretName"]
            mutated_pod = self.admitted_pod(job_name=job_name, secret_name=secret_name)
            mutated_pod.status = SimpleNamespace(container_statuses=[])
            mutated_pod.spec.containers[0].security_context.allow_privilege_escalation = True
            core.list_namespaced_pod.return_value = SimpleNamespace(items=[mutated_pod])
            return SimpleNamespace(metadata=SimpleNamespace(uid="job-uid"))

        batch.create_namespaced_job.side_effect = create_job
        gateway = KubernetesGateway(batch_api=batch, core_api=core, namespace="codivara-runner-jobs",
                                    image=IMAGE, wait_seconds=10, poll_seconds=0.1)
        request = request_payload()
        with self.assertRaises(SandboxError):
            gateway.execute_one(request, request["tests"][0])
        core.read_namespaced_pod_log.assert_not_called()
        core.delete_namespaced_secret.assert_called_once()
        batch.delete_namespaced_job.assert_called_once()

    def test_executor_launches_distinct_sandboxes_and_restores_request_order(self):
        gateway = Mock()
        def run_one(request, test_case):
            if test_case["testCaseId"] == 21:
                time.sleep(0.03)
            return {"testCaseId": test_case["testCaseId"], "status": "COMPLETED",
                    "stdout": str(test_case["testCaseId"]), "stderr": "", "exitCode": 0,
                    "executionTimeMs": 1, "memoryMb": 1}
        gateway.execute_one.side_effect = run_one
        payload = request_payload()
        payload["tests"].append({"testCaseId": 22, "stdin": "second input"})
        response = SubmissionExecutor(gateway).execute(payload)
        self.assertEqual([item["testCaseId"] for item in response["results"]], [21, 22])
        self.assertEqual(gateway.execute_one.call_count, 2)

    def test_executor_fails_closed_before_creating_jobs_when_cluster_is_not_ready(self):
        gateway = Mock()
        gateway.check_readiness.side_effect = RuntimeError("missing isolation policy")
        executor = SubmissionExecutor(gateway)
        with self.assertRaises(RuntimeError):
            executor.execute(request_payload())
        gateway.execute_one.assert_not_called()

    def test_executor_returns_compile_error_without_partial_case_results(self):
        gateway = Mock()
        def run_one(request, test_case):
            if test_case["testCaseId"] == 21:
                return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
            return {"testCaseId": test_case["testCaseId"], "status": "COMPLETED",
                    "stdout": "ok", "stderr": "", "exitCode": 0, "executionTimeMs": 1, "memoryMb": 1}
        gateway.execute_one.side_effect = run_one
        payload = request_payload()
        payload["tests"].append({"testCaseId": 22, "stdin": "second input"})
        response = SubmissionExecutor(gateway).execute(payload)
        self.assertEqual(response, {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []})

    def test_executor_rejects_unknown_or_duplicate_testcase_results(self):
        for returned_id in (999, 21):
            with self.subTest(returned_id=returned_id):
                gateway = Mock()
                gateway.execute_one.return_value = {"testCaseId": returned_id, "status": "COMPLETED",
                    "stdout": "ok", "stderr": "", "exitCode": 0, "executionTimeMs": 1, "memoryMb": 1}
                payload = request_payload()
                if returned_id == 21:
                    payload["tests"].append({"testCaseId": 22, "stdin": "second input"})
                with self.assertRaises(RuntimeError):
                    SubmissionExecutor(gateway).execute(payload)


if __name__ == "__main__":
    unittest.main()
