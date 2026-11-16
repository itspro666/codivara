# Codivara cumulative continuation handoff — 2026-11-16 (V88)

## Starting point

Continue from `Codivara-Session1-Checkpoint-2026-11-16-V88-PRODUCTION-NETWORK-EXPOSURE.zip`, cumulative from V75 through V88. Preserve Java 21 / Spring Boot 4, React / TypeScript / Vite, MySQL 8.4, Redis, Kafka, Flyway and Docker Compose.

Preserve `com.backendatlas`, Compose project `backend-atlas`, database `backend_atlas`, service names, development ports, named volumes and existing features. Never run `docker compose down -v`.

## V88 changes

- Production overlay resets inherited host-published ports for Redis, Kafka and backend.
- Frontend is bound only to `127.0.0.1:3000:80`; TLS must terminate at a host-managed reverse proxy.
- Compose `!reset` requires Docker Compose v2.24+.
- CI renders the production two-file Compose merge and validates the resulting network exposure using the rendered JSON.
- Base development Compose remains independently validated and its integration stack is unchanged.

## Verification and limits

- V87 overlay validator 9/9; V88 source network validator 9/9; rendered-config fixture 13/13; CI workflow contracts 8/8 (54 script refs).
- Base Compose, production overlay and workflow YAML parsed locally. Docker and Maven are unavailable, so real Compose rendering and startup are not locally verified; CI now performs the rendered production config check.
- TLS reverse-proxy behavior, external firewall/network reachability, Maven/JUnit, MySQL/Flyway, frontend build, browser E2E, hosted CI and live runner isolation remain pending.

## Continue safely

- `.env` and `.env.*` are strictly off-limits; exclude by filename/path only.
- Keep 540 learning records DRAFT / NOT_PUBLISHED and public runner/judge disabled until independent approvals and live isolation gates pass.
- Preserve database and Compose identities; never run `docker compose down -v`.
- Continue pragmatically without feature-by-feature confirmation; do not claim background execution after a chat turn ends.
