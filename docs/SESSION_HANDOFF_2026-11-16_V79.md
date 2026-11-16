# Codivara cumulative continuation handoff — 2026-11-16 (V79)

## Starting point

Continue from `Codivara-Session1-Checkpoint-2026-11-16-V79-AUTH-REGISTRATION-HARDENING.zip`. This archive is cumulative from the user-provided V75 baseline through V76, V77, V78 and V79. Preserve the Java 21 / Spring Boot 4 modular monolith, React/TypeScript/Vite frontend, MySQL 8.4, Redis, Kafka, Flyway and Docker Compose setup.

Preserve `com.backendatlas`, Compose project `backend-atlas`, database `backend_atlas`, service names, ports, named volumes and all existing features. Never run `docker compose down -v`.

## V79 changes

1. `AuthService` normalizes email with `Locale.ROOT` for both registration and login lookup.
2. New registrations reject passwords longer than 72 UTF-8 bytes before hashing or persistence, aligning backend behavior with the BCrypt input boundary. The registration UI uses a matching `TextEncoder` check. Existing login behavior is intentionally unchanged to avoid breaking legacy accounts.
3. Added JUnit source tests for default-locale independence and 72-byte Unicode boundary behavior. Added dependency-free frontend tests and a static auth registration validator wired into CI.
4. Exact evidence and limitations are in `docs/SESSION_PROGRESS_V79.md` and `docs/RELEASE_GATE_MATRIX.md`.

## Continue the project safely

- `.env` and `.env.*` are strictly off-limits. Exclude only by filename/path; never open, read, print, inspect, modify or package them.
- Keep all 540 learning records DRAFT / NOT_PUBLISHED. Do not approve/publish content or testcase/judge configuration without required human/admin review.
- Keep the public runner and judge disabled until live Kubernetes/gVisor/CNI and independent security gates pass.
- No database migration or schema change was made in V79. Preserve the additive Flyway history and all persistent Compose identities.
- Maven/JUnit, frontend typecheck/build, MySQL/Flyway, Docker integration, browser E2E/accessibility, hosted CI and live runner security remain release gates. Do not claim they passed.
- Continue with best practical progress rather than polishing completed work indefinitely; create one complete cumulative checkpoint at the end of each work session.
