# Codivara cumulative continuation handoff — 2026-11-16 (V89)

## Starting point

Continue from `Codivara-Session1-Checkpoint-2026-11-16-V89-PRODUCTION-TLS-PROXY-GUIDANCE.zip`, cumulative from V75 through V89. Preserve Java 21 / Spring Boot 4, React / TypeScript / Vite, MySQL 8.4, Redis, Kafka, Flyway and Docker Compose.

## V89 changes

- Added `docs/PRODUCTION_DEPLOYMENT_NETWORK.md` and `deploy/nginx/codivara.conf.example` to operationalize the V88 host TLS proxy requirement.
- Host Nginx example redirects HTTP to HTTPS, terminates TLS 1.2/1.3 and forwards to loopback `127.0.0.1:3000`; it overwrites forwarding headers at the public trust boundary. Certificate files are external and must not be committed.
- Frontend Nginx preserves the public `X-Forwarded-Proto` value when forwarding `/api/` requests to the backend.
- Added `scripts/validate_production_tls_proxy_v89.py` and CI invocation.

## Verification and limits

- Refer to `docs/SESSION_PROGRESS_V89.md` and `docs/RELEASE_GATE_MATRIX.md` for exact checks.
- Static contracts do not prove actual host Nginx syntax, certificate validity, TLS handshake, firewall exposure, browser behavior or production Compose startup.
- Maven/JUnit, MySQL/Flyway, frontend build, browser E2E, hosted CI and live runner isolation remain outstanding unless independently evidenced.

## Continue safely

- `.env` and `.env.*` are strictly off-limits; exclude by filename/path only.
- Keep 540 learning records DRAFT / NOT_PUBLISHED and public runner/judge disabled until independent approval and live isolation gates pass.
- Preserve database and Compose identities; never run `docker compose down -v`.
