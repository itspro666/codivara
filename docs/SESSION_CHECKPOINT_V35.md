# Codivara session checkpoint V35 — 15 November 2026

## Starting baseline

Continues cumulatively from `Codivara-Session-Checkpoint-2026-11-15-V34.zip`. Preserve all earlier platform stabilization, 15-language learning content, DSA curriculum, DSA judge, draft-only testcase review workflow, isolated Kubernetes runner, standalone Code Playground, and all previous migrations. No previous migration is edited.

## V35 — fail-closed additive NetworkPolicy validation

Kubernetes NetworkPolicies are additive. A named deny-all policy is not sufficient evidence of a deny-all result if another policy in the same namespace could permit ingress or egress. V35 closes this readiness gap.

The preflight now lists NetworkPolicies only in the dedicated `codivara-runner-jobs` namespace and requires exactly one policy named `deny-all-sandbox-network`. It verifies that the policy selects every execution Pod through the required `app.kubernetes.io/name=codivara-runner-execution` match label, has no `matchExpressions`, explicitly includes both Ingress and Egress policy types, and has empty ingress and egress rule lists. Any extra policy, unexpected policy name or restrictive selector expression fails closed.

RBAC grants read-only `list` of NetworkPolicies only through the RoleBinding in `codivara-runner-jobs`; it does not grant NetworkPolicy visibility in other namespaces. Secret access is unchanged: the runner may create/delete per-testcase Secrets but cannot get/list/watch them, and the janitor cannot read/list Secrets.

## Verification

- Runner Python unit suite: **41/41 passed**.
- Runner infrastructure validator: **95 checks passed**.
- The two new regression tests cover an unexpected additional NetworkPolicy and a selector expression that could omit some execution Pods.
- Existing V34 backend readiness probe remains bearer-protected, HTTPS-only, body-bounded, timed and cached.
- Previous V34 and earlier checks remain represented in `docs/VERIFICATION.md`; they were not all rerun for this small V35 change.

## Outstanding release gates

Maven/JUnit and dependency-aware Spring compilation, full TypeScript/Vite production build, live MySQL/Flyway execution, Docker integration, browser E2E/accessibility, real Kubernetes API RBAC validation, live CNI NetworkPolicy enforcement, gVisor RuntimeClass behavior, tenant isolation, resource exhaustion, hostile workload/escape testing, image provenance and load testing remain outstanding. The current environment lacks Maven, Docker, MySQL and a Kubernetes cluster; the Kubernetes Python client dependency could not be installed because external DNS/network access was unavailable.

The external runner remains disabled unless all deployment prerequisites are set and independently verified. This checkpoint is not a production release.

## Next-chat handoff

- Start from `Codivara-Session-Checkpoint-2026-11-15-V35.zip`.
- Continue all six agreed Codivara workstreams cumulatively; do not discard the Playground or previous features.
- Do not ask for feature-by-feature user testing. Produce one cumulative checkpoint ZIP at the end of each chat session.
- Never open, read, print, inspect, modify or package `.env` or `.env.*` files; exclude strictly by filename/path without reading.
- Preserve Compose project/volume identities and never run `docker compose down -v`.
