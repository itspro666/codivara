# Codivara isolated code runner (gVisor + Kubernetes)

This is a separate runner control plane and one-testcase execution agent for the Spring Boot `DsaRunnerClient` protocol v1. It is intentionally **not** included in the default application Compose stack. The API-side runner integration remains disabled by default until an operator completes the deployment gates below.

## Security model

- The runner control service authenticates the application with a high-entropy bearer token using constant-time comparison. The token is held only by the control service, never by execution Pods or the browser.
- The control service `/readyz` preflight is fail-closed: before it reports ready, it reads the execution Namespace's Restricted Pod Security Admission labels, the `gvisor` RuntimeClass handler (`runsc`), the named execution ResourceQuota and all NetworkPolicies in the dedicated execution namespace. The namespace must contain exactly one policy, `deny-all-sandbox-network`; that policy must select all execution Pods (without match expressions) and deny both ingress and egress. This is necessary because Kubernetes NetworkPolicies are additive: a second policy could otherwise re-open traffic. The backend uses `/internal/readyz`, which requires the same bearer token used by `/v1/execute`; the unauthenticated `/readyz` response is intentionally limited to generic health status for Kubernetes/container probes. Neither route reads Secret resources or Secret contents. The namespaced runner Role can list NetworkPolicy metadata/specs only inside `codivara-runner-jobs`; it cannot list policies in other namespaces.
- The service accepts a strict schema, caps source/input/testcase sizes, rejects duplicate testcase IDs and rejects unexpected fields. Expected output is not part of the schema.
- Each testcase is executed in a **separate short-lived Kubernetes Job and Pod**. The Secret mounted in that Pod contains only the submitted source, language and the one input for that testcase; it does not contain expected output or any other testcase input.
- Every execution Pod explicitly selects `runtimeClassName: gvisor`. Do not remove this requirement or silently fall back to `runc`.
- Execution Pods run non-root with a read-only root filesystem, no privilege escalation, all Linux capabilities dropped, `RuntimeDefault` seccomp, no host namespaces, no hostPath, no service-account token, bounded memory/CPU/ephemeral storage and an in-memory temporary workspace.
- A default-deny NetworkPolicy blocks all ingress and egress to execution Pods. Network access is not a supported feature for judged submissions.
- Job and input Secret cleanup is attempted immediately and the Job has a TTL fallback. A separate low-privilege janitor CronJob also deletes execution Jobs older than 180 seconds, including suspended Jobs stranded if the control process exits before unsuspending them. Per-case Secrets are owner-referenced to their Job and are garbage-collected with it; the janitor never lists Secrets or receives Secret-read permission. Namespace ResourceQuota bounds concurrent jobs and storage.
- Stdout and stderr are read with a strict byte cap; child process groups are killed on timeout or output overflow. Python source is syntax-compiled with the built-in `compile()` function without evaluating learner statements; Python execution uses `-I -S`. Node.js source is checked with `node --check` before execution. Java/C++ use their native compiler phase. Compiler diagnostics are discarded rather than returned, because they can contain source excerpts.
- Kubernetes etcd encryption-at-rest must be enabled for Secrets, and API audit policy must not log Secret request/response bodies. Kubernetes node, control-plane, ingress and container registry access must be isolated from the learner workload network.

This is defense in depth, not a guarantee against every kernel/runtime escape. gVisor adds a user-space application-kernel isolation layer; Kubernetes Restricted Pod Security controls remain required as a second layer. See the [gVisor overview](https://gvisor.dev/docs/), [gVisor networking guide](https://gvisor.dev/docs/user_guide/networking/) and [Kubernetes Restricted Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/).

## Layout

- `control/`: authenticated FastAPI protocol endpoint and Kubernetes job coordinator.
- `agent/`: one-testcase toolchain agent for Python 3.12, Java 21, C++20 and Node.js 22. Python and Node.js sources receive a bounded syntax/compile phase before runtime; Python executes with isolated mode and system site initialization disabled.
- `kubernetes/`: separate namespaces, narrow Role/RoleBinding, default-deny execution NetworkPolicy, control-plane ingress/egress policies, ResourceQuota, service manifests and a separate stale-Job cleanup CronJob.
- `tests/`: protocol, policy, one-testcase isolation and resource-limit and stale-Job janitor unit tests (51 unit tests in the current source tree).

## Build images

Build and publish both images in a trusted CI environment. Resolve their final immutable registry digests; do not deploy floating tags.

```bash
docker build -f runner/Dockerfile.control -t ghcr.io/YOUR_ORG/codivara-runner-control:release .
docker build -f runner/Dockerfile.agent -t ghcr.io/YOUR_ORG/codivara-runner-agent:release .
```

Replace the placeholder images/digests in `kubernetes/control-deployment.yaml` with the published `@sha256:<64-hex>` references. The control service validates the agent image digest at startup and fails closed when it is not immutable. The control image itself must also be pinned by digest before deployment.

## Cluster prerequisites and apply order

1. Use a dedicated Kubernetes cluster or dedicated worker pool for hostile code. Install and configure gVisor `runsc` on every eligible worker node and register a Kubernetes RuntimeClass named `gvisor`. Do not apply workloads until a runtime smoke test proves that Pods requesting this class actually start under gVisor.
2. Configure Pod Security Admission with the `restricted` profile (labels are included), default-deny network policy support, resource quotas, etcd encryption at rest for Secrets, and metadata-only audit logging for Secret resources.
3. Create a high-entropy runner token outside source control and create the `codivara-runner-auth` Secret in `codivara-runner-control` using your secret manager or an interactive `kubectl create secret generic` process. Never paste the token into manifests or commit it.
4. Apply `namespaces.yaml`, `jobs-network-policy.yaml`, `jobs-resource-quota.yaml` and `rbac.yaml`. Apply the execution namespace's default-deny policy and quotas before any runner Job can be created. The janitor receives a separate Role that can list/delete Jobs only; it cannot list or read Secrets. The control service receives read-only access to the execution Namespace metadata, the `gvisor` RuntimeClass, the named ResourceQuota and NetworkPolicy listing only inside the dedicated `codivara-runner-jobs` namespace. The readiness preflight rejects any second NetworkPolicy because policies are additive and an additional allow policy could re-open sandbox traffic.
5. Restrict control-plane egress before deploying the control service. Replace `<KUBE_API_SERVER_CIDR>` in `control-egress-policy-template.yaml` with the CIDR(s) that the network-policy engine sees for the Kubernetes API endpoint; verify the API port (the template assumes TCP 443) and CoreDNS namespace/labels. Apply the policy and verify the controller can still resolve DNS and reach the Kubernetes API. Do not deploy while the placeholder or DNS/API assumptions are unresolved.
6. Restrict control-plane ingress. Replace `<BACKEND_EGRESS_CIDR>` in `control-ingress-template.yaml` with the Codivara backend's static egress CIDR(s), configure the operator-managed TLS certificate and DNS name, and confirm the ingress controller preserves the client source address used by the allow-list. Do not expose the HTTP service port directly. Do not deploy while the placeholder remains. Apply `control-network-policy.yaml` with the nginx ingress topology; it admits ingress only from the `ingress-nginx` namespace. Replace it for a different ingress/service-mesh topology.
7. Only after the network policies are active, apply `control-deployment.yaml`, `control-service.yaml` and `cleanup-cronjob.yaml`, then the configured TLS ingress. The janitor CronJob uses the control image pinned to the same immutable digest, runs once per minute, and removes only execution Jobs at least 180 seconds old. Deleting a Job triggers owner-reference garbage collection for its per-case Secret. The control deployment defaults to one replica, two in-flight submissions and four testcase workers, matching the eight-Job quota baseline. Keep one control replica unless a cluster-wide concurrency coordinator and quota model are added.
8. Set the backend runtime configuration `JUDGE_ENABLED=true`, `JUDGE_RUNNER_URL=https://<private-runner-host>` and `JUDGE_RUNNER_TOKEN` via a secret manager. The application and runner token are disabled/absent by default in the normal Compose stack.
9. Before enabling submissions, verify toolchain version output and digest provenance, gVisor runtime enforcement, network egress denial, process-tree cleanup, output flooding, CPU/memory pressure, namespace quotas, cross-tenant data separation, secret cleanup, TLS/token rotation and load behavior.

The image placeholders in the deployment manifest are intentionally unusable until replaced. The project has not yet been deployed to a Kubernetes/gVisor cluster, and no production sandbox penetration test or cluster end-to-end test has been performed. Do not enable learner submissions based only on the local unit tests.

## Local tests

```bash
python -m pip install -r runner/requirements.txt
python -m unittest discover -s runner/tests -v
```

The unit tests use mocked Kubernetes API objects and local toolchains; they do not prove cluster runtime isolation. Docker image build, live gVisor RuntimeClass, Kubernetes API RBAC, network policy enforcement and hostile workload testing remain deployment gates. The runner requires a single valid request `Content-Length` and enforces a 6 MiB body ceiling (matching the maximum bounded multi-case UTF-8/JSON expansion); runner bearer tokens shorter than 32 characters fail readiness. Each testcase has a distinct disposable Job/Pod and Secret; the execution agent caps combined stdout and stderr bytes before emitting its result.
