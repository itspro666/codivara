# Codivara cumulative continuation handoff — 2026-11-16 (V87)

## Starting point

Continue from `Codivara-Session1-Checkpoint-2026-11-16-V87-PRODUCTION-COMPOSE-OVERLAY.zip`, cumulative from V75 through V87. Preserve Java 21 / Spring Boot 4, React / TypeScript / Vite, MySQL 8.4, Redis, Kafka, Flyway and Docker Compose.

Preserve `com.backendatlas`, Compose project `backend-atlas`, database `backend_atlas`, service names, ports, named volumes and existing features. Never run `docker compose down -v`.

## V87 changes

- Added explicit `docker-compose.production.yml` overlay that forces the production Spring profile and requires database/root/JWT/admin/CORS deployment values with no fallback.
- Keeps `JUDGE_ENABLED=false` in the production overlay.
- Does not redefine service names, ports, project name or named volumes; base development Compose defaults remain intact.
- Added nine static contract checks and CI integration.

## Verification and limits

- V87 overlay contracts 9/9; V86 CORS credential mode 6/6; V85 admin email 6/6; V84 actuator access 6/6; V83 CORS 7/7; V82 production guard 11/11.
- YAML parse was checked; Docker Compose merge/config and live startup remain unverified because Docker is unavailable.
- Maven/JUnit, MySQL/Flyway, frontend dependency-aware build, browser E2E, hosted CI and live runner isolation remain pending.
- See `docs/SESSION_PROGRESS_V87.md` and `docs/RELEASE_GATE_MATRIX.md`.

## Continue safely

- `.env` and `.env.*` are strictly off-limits; exclude by filename/path only.
- Keep 540 learning records DRAFT / NOT_PUBLISHED and keep public runner/judge disabled until required independent approvals and live isolation gates pass.
- Preserve database and Compose identities; never run `docker compose down -v`.
- Continue pragmatically from V87 without feature-by-feature confirmation; do not claim background execution after a chat turn ends.
