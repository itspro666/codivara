# Codivara Session 1 progress — V86 (stateless API CORS credentials)

Date: 2026-11-16  
Baseline: V85 production administrator email policy

## Delivered

- Set Spring CORS `allowCredentials` to `false`. The API is stateless, authentication is supplied through an explicit `Authorization: Bearer` header, and frontend source does not opt into cookie credentials.
- Preserved the explicit allowed-origin list, allowed methods and Authorization request header.
- Added `scripts/validate_cors_credentials_contracts_v86.py` and wired it into CI.

## Verification

- V86 CORS credential-mode static contracts: 6/6 passed.
- V85 admin-email contracts: 6/6 passed.
- V84 actuator access contracts: 6/6 passed.
- V83 strict CORS origin contracts: 7/7 passed.
- V82 production guard contracts: 11/11 passed.
- CI workflow contract validator should report 52 Python script references; final result is recorded in the checkpoint builder output.
- Runner tests 55/55 and frontend dependency-free tests 13/13 passed in V84 and are carried forward without redundant reruns.

## Limitations and safety

- Browser CORS preflight, frontend typecheck/build, Maven/JUnit, MySQL/Flyway, Docker integration, hosted CI and live runner isolation remain release gates.
- If cookie authentication is ever added, revisit this decision with a CSRF threat model; do not enable credentialed CORS as a shortcut.
- No `.env` or `.env.*` file was opened, read, inspected, modified or packaged; exclusions are filename/path-only.
- No schema/migration, DB identity, Compose project/service/port/volume, runner enablement or publication status changed. Never run `docker compose down -v`.
- All 540 learning records remain DRAFT / NOT_PUBLISHED; public runner and judge remain disabled.
