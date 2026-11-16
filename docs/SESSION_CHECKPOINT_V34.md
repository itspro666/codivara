# Codivara session checkpoint V34 — 15 November 2026

## Starting baseline

Continues cumulatively from `Codivara-Session-Checkpoint-2026-11-15-V33.zip`. Preserve all earlier platform stabilization, language-learning content, DSA curriculum, code judge, trusted testcase review workflow, isolated runner, frontend/backend and standalone Code Playground additions. Flyway migrations V1–V33 remain unchanged.

## V34 — isolated runner deployment-readiness preflight

The runner used to report ready when the HTTP executor existed and its bearer token was long enough. That was insufficient to detect missing or weakened Kubernetes isolation prerequisites. V34 adds a read-only preflight before readiness is advertised and again immediately before any untrusted execution is admitted.

The preflight verifies:

1. The execution namespace has Pod Security Admission `enforce`, `audit` and `warn` labels all set to `restricted`.
2. The `gvisor` RuntimeClass exists and its handler is exactly `runsc`.
3. The named ResourceQuota provides at least 8 Pods, 8 Jobs and 10 Secrets.
4. The named sandbox NetworkPolicy selects Codivara execution Pods, declares both ingress and egress policy types, and has no ingress or egress allow rules.

`/readyz` returns generic readiness for Kubernetes/container probes and a generic 503 on failure. The backend uses `/internal/readyz`, which requires the same bearer token as `/v1/execute`; it does not disclose namespace names, cluster errors, policy details or RBAC diagnostics. The backend probe uses HTTPS, a 1 KiB response ceiling, a 5-second timeout and a 2-second cache. The orchestrator repeats the check before job admission, rather than relying only on Kubernetes readiness probe timing.

## Least-privilege RBAC changes

- Added exact-name `get` on `codivara-runner-jobs` Namespace and `gvisor` RuntimeClass through a resourceNames-scoped ClusterRole / ClusterRoleBinding for the runner control ServiceAccount.
- Added exact-name `get` on `codivara-runner-jobs-capacity` ResourceQuota and `deny-all-sandbox-network` NetworkPolicy through the namespaced runner Role.
- No Secret read/list/watch permission was added. Readiness never reads Secret resources or their contents. The janitor's separate list/delete-only Jobs role remains unchanged.

## V34 test and verification snapshot

- Runner Python unit suite: 39/39 passed.
- Runner infrastructure validator: 93 checks passed.
- Code Playground static checks: 19 passed.
- DSA judge contracts: 126 passed.
- Judge candidate coverage: 595 passed.
- DSA migration safety: 1,820 passed.
- DSA implementation coverage: 561 passed.
- DSA curriculum contracts: 147 passed.
- Platform stabilization: 83 passed.
- DSA content structure audit: 1,445 passed.
- Frontend dependency-free Node tests: 11/11 passed.
- Python runner compileall completed. The four toolchains (Python, Java, C++ and JavaScript) executed one local smoke case each as part of the runner suite.

## Outstanding release gates

Maven/JUnit and dependency-aware Spring compilation, full TypeScript typecheck and Vite production build, actual MySQL/Flyway V1–V33 execution, Docker integration, browser E2E/accessibility tests, real Kubernetes API client deployment, live gVisor RuntimeClass enforcement, CNI NetworkPolicy enforcement, tenant isolation, load tests, image provenance and hostile-workload penetration tests remain outstanding. Maven, Docker, MySQL and Kubernetes are unavailable in the current development environment; the attempt to install the Kubernetes Python client was blocked by unavailable network/DNS.

The Playground and DSA Judge remain disabled when the external runner is not securely configured. This checkpoint is not a production release. Continue the six agreed Codivara workstreams cumulatively; do not ask the user for feature-by-feature testing.

## Session handoff rules

- Start the next chat from `Codivara-Session-Checkpoint-2026-11-15-V34.zip`.
- Continue all earlier work; do not revert to V14/V32 or omit V33 features.
- Do not ask the user to test individual features or download intermediate feature ZIPs.
- At the end of each chat session, create one complete cumulative checkpoint ZIP for continuity.
- Never open, read, print, inspect, modify or package `.env` or `.env.*` files. Skip them strictly by filename/path without reading contents.
- Preserve the existing Compose project name and named volume identifiers; never run `docker compose down -v`.
