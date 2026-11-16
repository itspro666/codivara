# Codivara Session 1 progress — V84 (actuator access control)

Date: 2026-11-16  
Baseline: V83 production CORS origin strictness

## Delivered

- Restricted `/actuator/info`, `/actuator/metrics` and `/actuator/metrics/**` to `ROLE_ADMIN`.
- Kept `/actuator/health` and health probe paths public for orchestrator liveness/readiness checks. Health details remain `when_authorized`.
- Added `scripts/validate_actuator_access_contracts_v84.py` and wired it into CI.

## Verification performed

- Actuator access static contracts: 6/6 passed.
- V83 CORS origin contracts: 7/7 passed.
- V82 production security guard contracts: 11/11 passed.
- CI workflow contracts: 8/8 passed and all 50 referenced Python scripts exist.
- Authenticated HTTP authorization behavior is not claimed as runtime-tested; Spring/Maven integration remains unavailable here.

## Limitations and safety

- Maven/JUnit, MySQL/Flyway, Docker Compose integration, frontend dependency-aware build, browser E2E/accessibility, hosted CI and live Kubernetes/gVisor runner isolation remain external release gates.
- No `.env` or `.env.*` file was opened, read, inspected, modified or packaged; exclusions remain filename/path-only.
- No DB schema/migration, database identity, Compose project/service/port/volume, runner enablement or content publication state changed. Never run `docker compose down -v`.
- All 540 learning records remain DRAFT / NOT_PUBLISHED. Public runner and judge remain disabled pending live isolation and independent approval.
- Continue cumulatively from V84 without pausing for feature-by-feature confirmation; document genuine blockers and proceed to the next practical workstream.
