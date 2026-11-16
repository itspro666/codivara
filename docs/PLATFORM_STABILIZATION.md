# Codivara platform stabilization

Date: 2026-11-14

This update is reconstructed from the saved Codivara 15-language content batch and the Platform Stabilization requirements recorded in the development conversation. It is an additive source update; it does not claim that the unavailable intermediate archive was present in the saved files.

## Authentication and authorization

- JWTs remain HS256-signed. The service checks signature, token structure, non-empty subject, positive account ID, issue time, expiry and optional not-before time.
- Tokens issued in the future, expired tokens, malformed identities and access-token lifetimes greater than 24 hours are rejected. Configured lifetime is capped at 24 hours.
- The filter loads the account from MySQL by `uid` on every authenticated request. It checks that the returned account ID equals the token ID, that the token subject matches the account email and that the account is enabled.
- Spring authorities come only from the current `app_users.role` value. The JWT role claim is retained for compatibility but is not trusted for access decisions. Database role changes therefore take effect on the next request; disabled accounts lose access even when they hold an otherwise valid token.
- Unknown database roles fail closed. Supported application roles remain `USER` and `ADMIN`.

The `app_users.enabled` column already exists in V1. No destructive schema change or change to V1 is required for this protection.

## Content execution evidence

Migration V10 adds `evidence_origin`, `runner_id` and `observed_result` to `learning_code_verifications`. Since the saved baseline has no trusted-runner provenance, any existing verification records are conservatively relabelled `MANUAL_ATTESTED`; their previously reported outcome (`PASSED`, `FAILED`, compile error or timeout) is copied to `observed_result` before the status is changed. Legacy `VERIFIED` code flags with no evidence row are reset to `PENDING` rather than being treated as proof. Matching content records are also marked `MANUAL_ATTESTED`.

The `/api/admin/learning-content/verification` endpoint accepts manual observations only. It validates that the submitted code hash matches the saved code and, when an expected output is defined, validates its hash and exact stdout. It does not execute code and cannot produce a trusted pass.

Publishing a code-bearing record requires all of the following: the current code hash, a `PASSED` result, exit code 0, `TRUSTED_RUNNER` provenance, a non-empty runner identity, a pinned compiler/runtime/dialect version, verified exact source details and completed editorial review. A manually attested observation cannot pass this gate. The isolated trusted runner itself is deliberately a later milestone.

## Browser and build-context security

The frontend Nginx configuration sets:

- Content Security Policy with same-origin scripts, restricted resources, `object-src 'none'` and `frame-ancestors 'none'`.
- `X-Frame-Options`, `X-Content-Type-Options` and `Referrer-Policy`.
- `Permissions-Policy` and `Cross-Origin-Resource-Policy: same-origin`.
- Additional `X-Permitted-Cross-Domain-Policies: none`.

`style-src 'unsafe-inline'` is retained because the existing React UI uses inline style properties for charts and progress indicators. `script-src` remains same-origin only. HSTS is not enabled at the local HTTP Nginx layer; production TLS termination and HSTS must be configured at the HTTPS edge.

Both Docker build contexts exclude `.env`, `.env.*`, nested environment files, common secrets directories, private-key/certificate extensions and generated/developer folders. Application `.yml` configuration stays included. No `.env` file is part of this change or was read during reconstruction.

## CI pipeline

`.github/workflows/ci.yml` defines four jobs:

1. Content inventory, SQL lexical checks and platform-stabilization contracts.
2. Java 21 Maven `verify` (tests and backend verification).
3. Frontend TypeScript type-check and Vite production build.
4. Full Compose integration: health checks; registration; forged JWT role rejection; database role promotion/demotion; disabled-account rejection; admin content creation; source review; editorial review; manual-evidence publication rejection; public DRAFT exclusion; universal search; frontend security-header assertions.

The integration job uses ephemeral CI data and calls `docker compose down --remove-orphans` without `-v`. Existing project/volume identifiers are kept intact: `backend-atlas`, `atlas-mysql-data`, `atlas-redis-data` and `atlas-kafka-data-v2`.

## Validation performed in the reconstruction environment

- Learning-library structure validator passed: 15 language folders, 180 topics, 540 DRAFT Markdown files, 576 source rows and 360 links.
- V7–V10 migration files passed lexical quote/comment/parenthesis checks.
- 83 static platform-stabilization contract checks passed.
- Python validation and Docker integration scripts passed Python syntax compilation.
- Compose, Spring application configuration and GitHub Actions workflow parsed as YAML.
- Nginx configuration syntax was checked with the Compose upstream name replaced only in a temporary validation copy, to avoid local DNS resolution of the `backend` service outside Docker.

## Validation not performed here

The reconstruction environment does not have Maven or Docker installed. Frontend npm dependencies are not installed. Therefore this update does **not** claim that Maven tests, full Spring compilation, the V10 migration (now nine additive SQL statements) on MySQL 8.4, the Vite production build, live Nginx-in-container behavior, Docker Compose integration or browser end-to-end tests have passed here. Those checks are configured in GitHub Actions and must run there or on the target machine before treating the stabilization as fully runtime-verified.

The existing 540 educational records remain DRAFT. Static coverage checks do not certify their factual completeness or code correctness.
