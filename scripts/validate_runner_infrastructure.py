#!/usr/bin/env python3
"""Static validation for Codivara's external isolated-runner infrastructure."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
checks = 0

def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    checks += 1

def docs(path: str):
    return [item for item in yaml.safe_load_all((ROOT / path).read_text(encoding="utf-8")) if item]

# Namespace isolation and Pod Security Admission.
ns = docs("runner/kubernetes/namespaces.yaml")
check({item["metadata"]["name"] for item in ns} == {"codivara-runner-control", "codivara-runner-jobs"}, "runner has separate control and execution namespaces")
for item in ns:
    labels = item["metadata"]["labels"]
    check(labels.get("pod-security.kubernetes.io/enforce") == "restricted", f"{item['metadata']['name']} enforces Restricted PSA")

# Execution network policy is default-deny for both directions.
jobs_policy = docs("runner/kubernetes/jobs-network-policy.yaml")[0]
check(set(jobs_policy["spec"]["policyTypes"]) == {"Ingress", "Egress"}, "execution policy isolates ingress and egress")
check(jobs_policy["spec"].get("ingress") == [] and jobs_policy["spec"].get("egress") == [], "execution Pods have no network paths")
check(jobs_policy["spec"]["podSelector"]["matchLabels"].get("app.kubernetes.io/name") == "codivara-runner-execution", "deny-all policy selects only execution Pods")

# Resource quotas bound the number and total resource footprint of hostile workloads.
quota = docs("runner/kubernetes/jobs-resource-quota.yaml")[0]["spec"]["hard"]
check(quota.get("pods") == "8" and quota.get("count/jobs.batch") == "8", "execution namespace has an eight-Pod/eight-Job ceiling")
check(quota.get("count/secrets") == "10", "ephemeral testcase Secrets have a namespace quota")

# RBAC deliberately cannot read/list/watch Secret objects.
rbac = docs("runner/kubernetes/rbac.yaml")
role = next(item for item in rbac if item["kind"] == "Role")
secret_rules = [rule for rule in role["rules"] if "secrets" in rule.get("resources", [])]
check(len(secret_rules) == 1 and set(secret_rules[0]["verbs"]) == {"create", "delete"}, "control service cannot read or list testcase Secrets")
janitor_role = next(item for item in rbac if item["kind"] == "Role" and item["metadata"]["name"] == "codivara-runner-stale-job-cleaner")
janitor_rules = janitor_role["rules"]
check(len(janitor_rules) == 1 and set(janitor_rules[0]["resources"]) == {"jobs"} and set(janitor_rules[0]["verbs"]) == {"list", "delete"}, "janitor RBAC can list/delete Jobs only")
check(not any("secrets" in rule.get("resources", []) for rule in janitor_rules), "janitor cannot list or read testcase Secrets")
quota_read_rules = [rule for rule in role["rules"] if "resourcequotas" in rule.get("resources", [])]
policy_read_rules = [rule for rule in role["rules"] if "networkpolicies" in rule.get("resources", [])]
check(len(quota_read_rules) == 1 and quota_read_rules[0].get("resourceNames") == ["codivara-runner-jobs-capacity"] and quota_read_rules[0].get("verbs") == ["get"], "control can inspect only the named execution ResourceQuota")
check(role["metadata"].get("namespace") == "codivara-runner-jobs" and len(policy_read_rules) == 1 and policy_read_rules[0].get("verbs") == ["list"] and "resourceNames" not in policy_read_rules[0], "control can list NetworkPolicies only inside its dedicated execution namespace to detect additive allow policies")
readiness_role = next(item for item in rbac if item["kind"] == "ClusterRole" and item["metadata"]["name"] == "codivara-runner-readiness-reader")
namespace_read = next(rule for rule in readiness_role["rules"] if "namespaces" in rule.get("resources", []))
runtime_read = next(rule for rule in readiness_role["rules"] if "runtimeclasses" in rule.get("resources", []))
check(namespace_read.get("resourceNames") == ["codivara-runner-jobs"] and namespace_read.get("verbs") == ["get"], "readiness can inspect only the execution namespace metadata")
check(runtime_read.get("resourceNames") == ["gvisor"] and runtime_read.get("verbs") == ["get"], "readiness can inspect only the gVisor RuntimeClass")
readiness_binding = next(item for item in rbac if item["kind"] == "ClusterRoleBinding" and item["metadata"]["name"] == "codivara-runner-readiness-reader")
check(readiness_binding["subjects"][0]["name"] == "codivara-runner-control" and readiness_binding["subjects"][0]["namespace"] == "codivara-runner-control", "readiness metadata access is bound only to the runner control service account")
janitor_binding = next(item for item in rbac if item["kind"] == "RoleBinding" and item["metadata"]["name"] == "codivara-runner-janitor-job-cleaner")
check(janitor_binding["subjects"][0]["name"] == "codivara-runner-janitor", "janitor uses a separate least-privilege service account")
job_rules = [rule for rule in role["rules"] if "jobs" in rule.get("resources", [])]
check(len(job_rules) == 1 and "patch" in job_rules[0]["verbs"], "control may resume only the created suspended Job through its namespaced Role")

# Control plane only accepts network traffic from the configured ingress controller.
control_policy = docs("runner/kubernetes/control-network-policy.yaml")[0]["spec"]
check(control_policy["policyTypes"] == ["Ingress"], "control NetworkPolicy is ingress-only and preserves Kubernetes API egress")
selector = control_policy["ingress"][0]["from"][0]["namespaceSelector"]["matchLabels"]
check(selector.get("kubernetes.io/metadata.name") == "ingress-nginx", "control ingress allow-list names ingress-nginx namespace")
check(control_policy["ingress"][0]["ports"][0]["port"] == 8080, "control ingress allow-list restricts port 8080")
control_egress = docs("runner/kubernetes/control-egress-policy-template.yaml")[0]["spec"]
check(control_egress["policyTypes"] == ["Egress"], "control egress is separately governed by a default-allowlist policy")
check(len(control_egress["egress"]) == 2, "control egress is limited to DNS and the Kubernetes API")
dns_rule, api_rule = control_egress["egress"]
dns_peer = dns_rule["to"][0]
check(dns_peer["namespaceSelector"]["matchLabels"].get("kubernetes.io/metadata.name") == "kube-system" and dns_peer["podSelector"]["matchLabels"].get("k8s-app") == "kube-dns", "control DNS egress targets only kube-system CoreDNS Pods")
check({(port["protocol"], port["port"]) for port in dns_rule["ports"]} == {("UDP", 53), ("TCP", 53)}, "control DNS egress is restricted to TCP/UDP 53")
check(api_rule["to"][0]["ipBlock"]["cidr"] == "<KUBE_API_SERVER_CIDR>", "control API egress requires an operator-supplied API-server CIDR")
check(api_rule["ports"] == [{"protocol": "TCP", "port": 443}], "control API egress is restricted to TCP 443 unless the cluster-specific port is changed")
check("do not deploy while the placeholder" in (ROOT / "runner/README.md").read_text(encoding="utf-8").lower(), "runner deployment guide blocks unresolved API egress policy placeholders")

# Runner control deployment is non-public, single-replica and secret-backed.
deployment = docs("runner/kubernetes/control-deployment.yaml")[0]
check(deployment["spec"]["replicas"] == 1, "runner controller runs one replica without a cluster-wide semaphore")
container = deployment["spec"]["template"]["spec"]["containers"][0]
check("@sha256:" in container["image"], "control image reference is digest-pinned")
check(container["securityContext"].get("allowPrivilegeEscalation") is False, "control container blocks privilege escalation")
check(container["securityContext"].get("readOnlyRootFilesystem") is True, "control container has a read-only root filesystem")
token_env = next(env for env in container["env"] if env["name"] == "CODIVARA_RUNNER_TOKEN")
check("secretKeyRef" in token_env["valueFrom"], "service bearer token is sourced from a Kubernetes Secret")
check(next(env for env in container["env"] if env["name"] == "RUNNER_MAX_PARALLEL_TESTS")["value"] == "4", "controller parallelism matches the quota baseline")

# A separate low-privilege CronJob removes Jobs stranded before/after completion.
janitor = docs("runner/kubernetes/cleanup-cronjob.yaml")[0]
janitor_pod = janitor["spec"]["jobTemplate"]["spec"]["template"]["spec"]
janitor_container = janitor_pod["containers"][0]
check(janitor["spec"]["schedule"] == "*/1 * * * *", "stale execution Job cleanup runs every minute")
check(janitor_pod["serviceAccountName"] == "codivara-runner-janitor", "janitor CronJob uses its isolated service account")
check(janitor_container["command"] == ["python3", "-m", "runner.control.janitor"], "janitor CronJob runs the bounded stale-Job cleaner")
check(janitor_container["securityContext"].get("readOnlyRootFilesystem") is True and janitor_container["securityContext"].get("allowPrivilegeEscalation") is False, "janitor runs with a read-only root and no privilege escalation")
check("@sha256:" in janitor_container["image"], "janitor control image reference is digest-pinned")
janitor_source = (ROOT / "runner/control/janitor.py").read_text(encoding="utf-8")
check("STALE_AFTER_SECONDS = 180" in janitor_source, "janitor requires a 180-second stale age")
check("list_namespaced_job" in janitor_source and "delete_namespaced_job" in janitor_source, "janitor only lists and deletes Job resources")
check("list_namespaced_secret" not in janitor_source, "janitor never lists Secret resources or their data")
check("namespace must be a non-empty, trimmed namespace name" in janitor_source, "janitor refuses an empty/ambiguous namespace configuration")
check(any(env.get("name") == "PYTHONDONTWRITEBYTECODE" and env.get("value") == "1" for env in janitor_container.get("env", [])), "read-only janitor filesystem avoids Python bytecode write attempts")

# HTTPS ingress template has explicit body and request time ceilings.
ingress = docs("runner/kubernetes/control-ingress-template.yaml")[0]
check(bool(ingress["spec"].get("tls")), "control ingress is TLS-only")
annotations = ingress["metadata"].get("annotations", {})
check(annotations.get("nginx.ingress.kubernetes.io/proxy-body-size") == "6m", "ingress request ceiling matches control API")
check(annotations.get("nginx.ingress.kubernetes.io/proxy-read-timeout") == "65", "ingress wait deadline is bounded")
check(annotations.get("nginx.ingress.kubernetes.io/whitelist-source-range") == "<BACKEND_EGRESS_CIDR>", "ingress template has a mandatory backend egress CIDR allow-list placeholder")
check("Do not deploy while the placeholder remains" in (ROOT / "runner/README.md").read_text(encoding="utf-8"), "runner deployment guide blocks applying an unconfigured source allow-list")

# Execution Job builder enforces gVisor and a restricted one-case sandbox.
spec = (ROOT / "runner/control/execution_spec.py").read_text(encoding="utf-8")
for fragment, description in [
    ('"runtimeClassName": "gvisor"', "execution requests the gVisor RuntimeClass"),
    ('"automountServiceAccountToken": False', "execution Pod receives no service-account token"),
    ('"hostNetwork": False', "host networking is disabled"),
    ('"hostPID": False', "host PID namespace is disabled"),
    ('"hostIPC": False', "host IPC namespace is disabled"),
    ('"allowPrivilegeEscalation": False', "privilege escalation is disabled"),
    ('"readOnlyRootFilesystem": True', "agent root filesystem is read-only"),
    ('"drop": ["ALL"]', "all Linux capabilities are dropped"),
    ('"type": "RuntimeDefault"', "RuntimeDefault seccomp profile is applied"),
    ('"suspend": suspend', "Job can be held until its Secret owner reference exists"),
]:
    check(fragment in spec, description)
check('"source_code": source' in spec and '"stdin_data": stdin' in spec and '"language": language' in spec, "per-case Secret contains source, input and language only")
check("ownerReferences" in spec, "per-case Secret is owned by its disposable Job")
check('"enableServiceLinks": False' in spec, "execution Pods do not receive Kubernetes Service environment links")

gateway_source = (ROOT / "runner/control/kubernetes_gateway.py").read_text(encoding="utf-8")
check(gateway_source.index("self._verify_admitted_pod(") < gateway_source.index("self.core.read_namespaced_pod_log("), "runner verifies admitted Pod security before reading or trusting its output")
for fragment, description in [
    ("def check_readiness", "runner has a Kubernetes deployment readiness preflight"),
    ("def _verify_admitted_pod", "runner verifies the actual admitted Pod before trusting output"),
    ("enable_service_links", "runner rejects admitted Pods with Kubernetes Service links enabled"),
    ("ephemeral_containers", "runner rejects injected ephemeral containers"),
    ("image_pull_policy", "runner verifies the admitted agent image pull policy"),
    ("proc_mount", "runner rejects an unmasked container proc mount"),
    ("len(env_items) == len(expected_env)", "runner rejects duplicate or injected environment entries"),
    ("set(actual) == set(expected)", "runner requires exact resource requests and limits after admission"),
    ("pod-security.kubernetes.io/enforce", "readiness verifies Restricted Pod Security Admission"),
    ("read_runtime_class", "readiness verifies the configured gVisor RuntimeClass"),
    ('!= "runsc"', "readiness rejects a RuntimeClass that does not use runsc"),
    ("read_namespaced_resource_quota", "readiness verifies execution namespace capacity"),
    ("list_namespaced_network_policy", "readiness inspects NetworkPolicies in the dedicated execution namespace"),
    ("len(policies) != 1", "readiness rejects additive policies that could reopen sandbox traffic"),
    ('match_labels != {"app.kubernetes.io/name": "codivara-runner-execution"}', "readiness requires the exact execution-Pod selector without extra narrowing labels"),
    ("or match_expressions", "readiness rejects selectors that omit some execution Pods"),
    ('not {"Ingress", "Egress"}.issubset(policy_types) or ingress or egress',  "readiness fails closed if sandbox ingress or egress is permitted"),
]:
    check(fragment in gateway_source, description)
app_source = (ROOT / "runner/control/app.py").read_text(encoding="utf-8")
check('getattr(app.state.executor, "check_readiness", None)' in app_source, "runner /readyz invokes cluster isolation readiness checks")
check('@app.get("/internal/readyz"' in app_source and "hmac.compare_digest" in app_source, "backend-only readiness endpoint requires the service bearer token")
check("Do not expose namespace names, RBAC details or cluster errors" in app_source, "readiness errors remain generic and do not disclose cluster metadata")
check('"expected_output"' not in spec and '"expectedStdout"' not in spec, "execution Secret builder has no expected-output field")

# Control endpoint fails closed and bounds the request without unbounded body buffering.
app = (ROOT / "runner/control/app.py").read_text(encoding="utf-8")
for fragment, description in [
    ("hmac.compare_digest", "bearer token comparison is constant-time"),
    ("MIN_TOKEN_LENGTH = 32", "service token minimum length is enforced"),
    ("MAX_REQUEST_BYTES = 6 * 1_048_576", "request JSON body has a 6 MiB ceiling"),
    ("class RequestBodyLimitMiddleware", "request size is enforced at the ASGI boundary"),
    ("len(content_lengths) != 1", "duplicate Content-Length headers are rejected"),
    ("transfer_encoding", "ambiguous transfer-encoding requests are rejected"),
    ("runner unavailable", "runner errors are returned fail-closed without cluster detail"),
]:
    check(fragment in app, description)

# Execution agent avoids shell invocation and caps time/output/process resources.
agent = (ROOT / "runner/agent/agent.py").read_text(encoding="utf-8")
for fragment, description in [
    ("subprocess.Popen(", "agent starts toolchains using subprocess arrays"),
    ("command, cwd=cwd", "agent passes an argument vector without a shell"),
    ("start_new_session=True", "agent can terminate the complete process group"),
    ("resource.RLIMIT_NPROC", "agent caps process creation"),
    ("resource.RLIMIT_CPU", "agent applies a CPU-time limit"),
    ("output_limit + 1 - total_size", "stdout and stderr share one output budget"),
    ("_cgroup_oom_kill_count", "agent observes cgroup OOM kill events when available"),
    ("resource.RLIMIT_CORE", "core dumps are disabled"),
]:
    check(fragment in agent, description)
check("shell=True" not in agent, "agent never invokes a shell")
check('compile(source, str(source_file), "exec")' in agent,
      "Python syntax validation compiles source without evaluating it")
check('["node", "--check", str(source_file)]' in agent,
      "Node.js syntax validation occurs before learner execution")
check('["python3", "-I", "-S", str(source_file)]' in agent,
      "Python learner execution uses isolated mode without system site initialization")

# Test and CI wiring.
workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
check("runner-validation:" in workflow, "runner validation has a dedicated CI job")
check("python -m unittest discover -s runner/tests -v" in workflow, "runner protocol and sandbox unit tests run in CI")
check("test_janitor.py" in workflow or "unittest discover -s runner/tests" in workflow, "janitor lifecycle tests are included in runner test discovery")
check("python scripts/validate_runner_infrastructure.py" in workflow, "runner infrastructure validator runs in CI")
check("Docker image build, live gVisor RuntimeClass" in (ROOT / "runner/README.md").read_text(encoding="utf-8"), "documentation preserves the unverified deployment gates")

print(f"Codivara runner infrastructure validation: {checks} checks passed, 0 failed")
print("Static checks do not prove live cluster enforcement, image provenance or hostile-workload isolation.")
