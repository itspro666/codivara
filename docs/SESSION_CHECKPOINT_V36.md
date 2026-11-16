# Codivara session checkpoint V36 — 15 November 2026

## Starting baseline

Continues cumulatively from `Codivara-Session-Checkpoint-2026-11-15-V35.zip`. All earlier platform, language library, DSA, judging, secure review, runner and standalone Code Playground functionality is preserved. Existing Flyway migrations are unchanged by V35/V36.

## V35 — additive NetworkPolicy fail-closed validation

The dedicated `codivara-runner-jobs` namespace must contain exactly one NetworkPolicy named `deny-all-sandbox-network`. It must select all execution Pods with the exact app-name match label and no match expressions, explicitly declare Ingress and Egress policy types, and have empty ingress/egress rule lists. This detects additive policies that could re-open traffic. The runner Role may list NetworkPolicies only inside this dedicated namespace. No Secret read/list/watch permissions were added.

## V36 — post-admission sandbox Pod verification

The gateway now verifies the actual Pod returned by the Kubernetes API after a Job completes and before it reads logs or trusts the runner-agent result. This protects against unexpected API defaults or admission-webhook mutations that weaken the desired Job template.

The verification requires the Pod to:

- Be in `codivara-runner-jobs`, carry the exact runner-execution/job labels and have a controller owner reference to the specific created Job UID/name.
- Use `runtimeClassName: gvisor`, disable service-account token automount and Kubernetes Service links, and keep host network/PID/IPC and shared process namespace disabled.
- Have no init containers, ephemeral containers, sidecars or additional containers.
- Run under the expected non-root UID/GID with RuntimeDefault seccomp; the agent container must not be privileged, must disallow privilege escalation, use a read-only root filesystem, drop all capabilities and keep the expected user identity.
- Use the exact digest-pinned agent image, `IfNotPresent` pull policy, expected command, no unexpected args/ports/lifecycle/envFrom/volumeDevices and only the four expected numeric execution-limit environment variables (without duplicates). It also rejects `Unmasked` proc mounts.
- Mount only the one testcase Secret (read-only at `/runner-input`) and a 64 MiB in-memory work volume at `/tmp/work`, with no hostPath or other extra volume.
- Keep container CPU, memory and ephemeral-storage requests/limits exactly aligned to the validated execution limits.

Any mismatch fails closed. The gateway does not read the Pod log or use its result, and `finally` cleanup still attempts to delete both Job and per-case Secret. `enableServiceLinks: false` is set in the requested Job template as an additional reduction in Kubernetes service metadata exposed to untrusted code.

## Verification performed

- Runner Python unit suite: **51/51 passed**.
- Runner infrastructure validator: **105 checks passed**.
- Code Playground static validation: **19 checks passed**.
- Frontend dependency-free Node tests: **11/11 passed**.
- The new gateway-path regression test verifies a mutated admitted Pod is rejected before log retrieval and that cleanup still runs.
- The broader DSA content/judge structural and oracle checks were rerun and passed (see the V34/V35 historical notes and current `docs/VERIFICATION.md`). The full 144-program implementation execution script exceeded the five-minute command limit on this rerun; its 144/144 result is retained from the prior V33/V34 baseline, not claimed as a fresh V36 run.

## Outstanding release gates

Maven/JUnit and dependency-aware Spring compilation, full TypeScript/Vite production build, actual MySQL/Flyway execution, Docker image build/integration, browser E2E/accessibility, real Kubernetes API/RBAC/admission-webhook validation, live gVisor RuntimeClass behavior, CNI NetworkPolicy enforcement, multi-tenant isolation, resource exhaustion, image provenance and hostile-workload/escape penetration tests remain outstanding. Maven, Docker, MySQL and a Kubernetes cluster are unavailable in the current environment. The Kubernetes Python client dependency could not be installed because external DNS/network access was unavailable.

This remains a development checkpoint, not a production-ready public compiler. Do not enable learner execution until the live deployment gates are independently verified.

## Next-chat handoff

- Start from `Codivara-Session-Checkpoint-2026-11-15-V36.zip`.
- Continue all six agreed workstreams in the same cumulative codebase; preserve the standalone Playground and all previous DSA features.
- Do not ask the user to test features one by one. Produce one complete cumulative ZIP at the end of each chat session.
- Never open, read, print, inspect, modify or package `.env` or `.env.*` files. Exclude strictly by filename/path without reading content.
- Preserve the existing Compose project name and volume identifiers. Never run `docker compose down -v`.
