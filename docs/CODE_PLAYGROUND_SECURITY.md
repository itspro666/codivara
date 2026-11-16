# Codivara Code Playground — security and operating contract

## Separation from DSA judging

The standalone Code Playground is an ad-hoc single-run workspace. It does not reference a DSA exercise, approved testcase contract, learner submission record or hidden testcase. The DSA judge continues to own structured exercise evaluation and review workflows.

## Request path

1. An authenticated browser sends the selected language, source and one custom stdin value to `POST /api/playground/run`.
2. Spring validates the account through the existing database-backed JWT filter, checks supported language and UTF-8 byte limits, and reserves a per-account quota.
3. Spring forwards a one-case execution request to the existing runner over HTTPS with its bearer token.
4. The runner creates an isolated execution Job through the Kubernetes/gVisor adapter. Each execution receives a disposable sandbox, no service-account token, no network access, bounded CPU/time/memory/output and an ephemeral work volume.
5. Before launching the learner program, the runner performs a syntax/compile phase for all supported languages: CPython builds a code object without evaluating it, Node.js runs `--check`, and Java/C++ use their normal compilers. A syntax/compiler failure is returned as `COMPILE_ERROR`; a valid program that later throws is returned as `RUNTIME_ERROR`. The API returns only the bounded status/output/exit-code/resource data and never returns raw compiler diagnostics.

The API never compiles or executes learner code itself. Python learner programs run with isolated mode and without loading system site packages (`-I -S`); Python syntax validation uses the built-in `compile()` function, which creates a code object but does not evaluate learner statements. Node syntax validation uses `node --check` before the normal execution process. Compiler diagnostics remain generic because some toolchains echo submitted source excerpts and filesystem details. No source code, stdin, stdout or stderr is inserted into application tables. The quota table stores only one counter row per user with minute/day bucket counters.

## Limits

| Control | Default |
|---|---:|
| Source code | 32 KB UTF-8 |
| Custom stdin | 16 KB UTF-8 |
| Runs per account | 2/minute and 20/day |
| Program time | 3 seconds |
| Program memory | 128 MB |
| Combined stdout/stderr | 16 KB |
| Compile time | 10 seconds |
| Languages | Python 3.12, Java 21, C++20, Node.js 22 |

Server property values are clamped to the protocol ceilings before creating a runner request. The runner independently validates its request schema and applies its own execution-agent and Kubernetes controls.

## Compile-versus-runtime result semantics

The Playground distinguishes source compilation/syntax failures from failures after a valid program starts. Python syntax validation catches `SyntaxError`, invalid compiler inputs and bounded compile failures before launching the program. Node.js syntax validation uses the same CommonJS file mode as execution. Java and C++ retain their existing compiler-first path. The validation step never executes learner statements; the actual program still runs only in the disposable gVisor Job. Compiler messages intentionally remain generic in the browser/API response to avoid echoing submitted source or sandbox filesystem details.

## Fail-closed behavior and release gates

The `/status` endpoint reports whether execution is configured without exposing runner credentials. The `/run` endpoint returns service unavailable unless the same secure runner configuration required by DSA judging is valid. The configured runner base URL must use HTTPS; redirects are not followed. Compile diagnostics are intentionally generic because some compiler toolchains echo portions of submitted source in diagnostics.

Before public deployment, independently verify the runner image digest, gVisor runtime class, network policies, quota limits, runner credentials, namespace RBAC, Pod/Job cleanup, resource quotas, TLS termination and monitoring. The local validation script is a static contract check, not a substitute for live Kubernetes security testing.

## Runner deployment readiness

The external runner's `/readyz` endpoint is not satisfied merely because its HTTP process and bearer token exist. When Kubernetes execution is enabled, it performs read-only preflight checks and returns unavailable unless the execution namespace carries `enforce`, `audit` and `warn` Pod Security Admission labels set to `restricted`; the `gvisor` RuntimeClass handler is `runsc`; the named execution ResourceQuota meets the minimum eight-Pod/eight-Job/ten-Secret capacity baseline; and the dedicated execution namespace contains exactly one NetworkPolicy, named `deny-all-sandbox-network`, which selects all execution Pods (without restrictive match expressions) and denies both ingress and egress. This exact-one rule is important because Kubernetes NetworkPolicies are additive; a second policy could otherwise re-open traffic. The backend calls `/internal/readyz`, which requires the same service bearer token used by `/v1/execute`; `/readyz` remains a generic, non-sensitive health route for Kubernetes/container probes. The check does not read Secret resources or Secret contents. Its extra Kubernetes read permissions are scoped to the exact namespace and RuntimeClass at cluster scope, and NetworkPolicy list access is limited to the dedicated `codivara-runner-jobs` namespace.

The API remains fail-closed when preflight fails. Readiness responses do not return internal namespace, RBAC or cluster error details. `DsaRunnerClient` uses a bounded 1 KiB response body, five-second request timeout and a two-second in-process readiness cache so status polling does not repeatedly fan out to the Kubernetes API. This preflight detects missing or misconfigured declared controls; it does not prove that a CNI enforces NetworkPolicy, that gVisor is correctly installed on every eligible node, or that hostile-workload penetration tests have passed. Those live deployment checks remain mandatory.
