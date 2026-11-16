# Codivara V81 — registration conflict correctness

Date: 2026-11-16  
Baseline: V80 API security response-header hardening.

## Work completed

### Consistent duplicate-registration conflict responses

- A duplicate email detected by the existing registration pre-check now raises HTTP **409 Conflict** instead of `IllegalArgumentException` / HTTP 400.
- A database uniqueness/integrity race that reaches persistence is also mapped to HTTP 409 by `ApiExceptionHandler`. The response is generic and does not expose SQL text, constraint names, database messages or submitted values.
- The duplicate pre-check remains before password hashing and persistence. No account or password data was modified.

### Regression coverage and CI

- Added `AuthServiceTest.duplicateEmailReturnsConflictBeforePasswordHashingOrPersistence`, asserting 409 and no hashing/save.
- Added `ApiExceptionHandlerStatusTest.mapsDatabaseUniquenessAndIntegrityConflictsToSafeConflictResponse`, asserting a generic safe response.
- Added `scripts/validate_auth_conflict_contracts_v81.py`; result: **6/6 PASS**.
- Wired the validator into the CI content-validation job. CI workflow contract validation: **8/8 PASS**, with all **47** referenced Python scripts present.
- Rechecked existing source contracts: V80 security headers **6/6**, V77 backend security **20/20**, V79 auth registration **9/9**.

## Verification limits

- Maven/JUnit and concurrent MySQL registration tests were not executed because Maven and MySQL are unavailable locally. The race path is structurally handled but still requires live integration verification.
- No TypeScript/UI change was made in V81; V80 frontend dependency-free tests passed 13/13.
- Docker Compose integration, browser E2E/accessibility, hosted CI and live Kubernetes/gVisor security were not run.

## Safety and preservation

- No database schema or Flyway migration changed.
- No account data, password hashes, runner configuration, judge enablement, publication state, service names, ports, named volumes or Compose identity changed.
- `.env` and `.env.*` remain strictly off-limits and are excluded by filename/path only, before any file read.
- All 540 learning records remain DRAFT / NOT_PUBLISHED. Public runner and judge remain disabled.

## Decision

The duplicate-registration response path is now consistent for both the pre-check and persistence-conflict boundary. Continue from V81 without waiting on local MySQL; verify concurrent registration behavior in the provisioned CI/integration environment.
