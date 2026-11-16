# Codivara V77 — backend security and CI continuation

Date: 2026-11-16  
Baseline: user-provided V75 cumulative checkpoint, continued through V76.  
Principle: complete a strong practical pass, preserve existing features, document unrun release gates, and move forward rather than endlessly polishing already-advanced workstreams.

## Workstream 5 — backend tests and security

### Changes made

- Added `DsaServiceAccountIsolationTest` with five focused JUnit test cases covering account-scoped progress reads, progress writes using the authenticated account ID, account-scoped judge attempt aggregates, solution unlocks requiring the current learner's attempt, and self-reported attempts written for the current account.
- Strengthened `CodePlaygroundService` result validation. A successful runner response must contain exactly one result for the expected test ID, non-null bounded resource metrics, and complete fields for a `COMPLETED` process. A non-zero exit code now maps to `RUNTIME_ERROR` rather than `SUCCESS`.
- Added independent API-side enforcement of configured time, memory and output limits even when the runner reports `COMPLETED`. Out-of-range metrics and incomplete results fail closed with HTTP 503.
- Output truncation now uses the configured byte budget and avoids cutting through a multi-byte UTF-8 code point.
- Added seven Code Playground regression tests for non-zero exit handling, server-enforced time/memory/output bounds, UTF-8 truncation, invalid metrics and incomplete completed results.
- Tightened the existing reservation test to assert that the learner account row is locked (`FOR UPDATE`) before quota counting, complementing its existing quota and account-state checks.
- Added `scripts/validate_backend_security_contracts_v77.py` with 20 dependency-free structural checks for ADMIN authorization, database-backed JWT identity/roles, owner-scoped submission/progress queries, hidden-case privacy, account-row quota locking, bounded runner transport and Code Playground response safety.
- Added this validator to `.github/workflows/ci.yml`, so it runs in content validation before Maven/frontend/Docker jobs.

### Verification actually run

- Backend security structural validator: **20/20 PASS**.
- Existing standalone Code Playground static validator: **23/23 PASS**.
- Existing DSA code-judge static validator: **126/126 PASS**.
- Java 21 syntax-only parse: **106 production/test Java files, 0 parse errors**.
- Backend test inventory: **99 `@Test` annotations across 16 test classes**; 12 new JUnit test cases were authored in this update.
- Maven/JUnit was **not run**. `mvn` and the Maven dependency cache are unavailable in this environment. Java syntax parsing is not dependency-aware compilation and does not prove the tests compile or pass.

## Workstream 6 — frontend, CI and release verification

- Frontend dependency-free Node test suite: **11/11 PASS**.
- `npm run typecheck` was attempted and blocked by missing installed dependencies/type declarations, including React, React Router, Vite and the React Vite plugin. The emitted JSX/type diagnostics are downstream of those unresolved modules; they are not treated as proven application-code defects.
- `npm run build` was attempted and stopped at the same TypeScript dependency-resolution stage. No Vite production bundle was produced.
- CI workflow now includes the V77 backend security structural validator; existing Maven verify, frontend install/typecheck/build and Docker integration jobs remain configured for dependency-equipped CI.
- No browser E2E, accessibility automation, MySQL 8.4/Flyway migration rehearsal or Docker Compose integration test was run.

## Regression and inherited evidence

- Runner Python unit suite: **55/55 PASS**.
- Existing V76 evidence remains: 144/144 DSA local implementation executions; six judge oracle suites at 70/70 each; runner infrastructure validator 108 checks; implementation coverage validator 561 checks; candidate coverage validator 595 checks; migration validator 1,820 checks; platform stabilization validator 83 checks.
- The 540 learning records remain DRAFT / NOT_PUBLISHED. No educational content, exercise, testcase or judge configuration was approved or published by V77.
- The public code runner and online judge remain gated off pending live Kubernetes/gVisor/CNI, network egress, hostile-workload, tenant isolation, image provenance, load and independent security verification.

## Database and compatibility impact

- No Flyway migration was added or edited.
- No database schema, Compose service identity, port, volume, service name, package name, or database identity was changed.
- Existing `com.backendatlas`, `backend-atlas`, `backend_atlas` and named volumes are preserved.
- Do not run `docker compose down -v`.

## Environment limits

- Maven: unavailable; backend JUnit/compile not run.
- Docker: unavailable; Compose build/integration not run.
- MySQL: unavailable; Flyway clean-install/upgrade/rollback not run.
- Frontend dependency installation: not performed; installed React/Vite dependencies are absent locally.
- Browser E2E/accessibility and live cluster testing: not run.

These are carried release gates, not a reason to stall unrelated work. V77 is a cumulative development checkpoint, not production approval.

## Privacy handling

`.env` and `.env.*` remain strictly off-limits. Archive creation excludes those names by path only and does not open, read, print, inspect or modify such files. No secret, private key, certificate, local database volume or user runtime data is included.
