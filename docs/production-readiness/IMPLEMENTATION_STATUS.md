# Codivara production-readiness implementation status

**Last reconciled:** 2026-11-26  
**Working branch:** `production/readiness-hardening`  
**Latest branch head at review:** `b73339055e530dd71213d0d1344fef1157f0417c`  
**Latest code change:** `492f9cb8f9053be18efeed7aebd7f67839580145`  
**Overall:** IN PROGRESS — NOT PRODUCTION READY

This ledger is intentionally conservative. It distinguishes repository assets, source-level observations, automated test evidence and live-environment evidence.

## Summary

| Area | Status | Current evidence / gap |
|---|---|---|
| Production network topology | IMPLEMENTED_UNVERIFIED | Production Compose overlay and Nginx topology guide exist; no real host/firewall/TLS verification |
| Production configuration guard | IMPLEMENTED_UNVERIFIED | Guard rejects weak/known-local production credentials and unsafe origins; unit tests exist but current candidate CI has not executed |
| CI pipeline | BLOCKED_RUNNER | Candidate run #1158 failed before any job step; all four jobs had empty step lists and no runner name; investigate GitHub-hosted runner allocation/account status rather than changing application code blindly |
| Supply-chain pipeline | BLOCKED_RUNNER | Candidate run #962 failed before job steps; runner name empty and steps empty; scan result is not available |
| Browser accessibility automation | IMPLEMENTED_UNVERIFIED | Prior run #86 passed on an earlier commit; axe incomplete items need human disposition; current head not proven |
| Backend/core learner flows | IN_PROGRESS_AUDIT | Controllers/services/routes exist; route-to-service-to-repository integration and real user journeys still need systematic verification |
| Authentication/authorization | EDGE_RATE_LIMIT_CONFIGURED_UNVERIFIED | JWT bearer API, database-backed enabled/role lookup and USER/ADMIN boundaries exist; login enforces the BCrypt 72 UTF-8 byte limit; host Nginx example now rate-limits login/register by client IP; live host installation and 429 behavior remain unverified |
| Database migrations | IMPLEMENTED_UNVERIFIED | Flyway enabled, Hibernate schema mode is validate and migrations are additive by policy; clean-install and upgrade-path verification against isolated MySQL required |
| Backup/restore | NOT_STARTED | No successful isolated restore evidence in this working audit |
| Observability/logging | IN_PROGRESS_AUDIT | Actuator health probes and metrics are configured; log redaction, actionable alerting and operations evidence need review |
| Dependency/container security | IN_PROGRESS_AUDIT | Local npm audit reports zero vulnerabilities; hosted Trivy workflow did not reach a scan step in the latest observed run |
| Content publication safety | IMPLEMENTED_UNVERIFIED | Public learning-content list/detail queries inspected in the service filter records to PUBLISHED; all 540 initial learning records remain DRAFT/NOT_PUBLISHED and editorial/licensing review is incomplete |
| Public coding judge | EXTERNAL_BLOCKED | Must remain disabled until live gVisor/CNI/cluster hostile-workload certification and approval |
| Production hosting | EXTERNAL_BLOCKED | Requires approved host, DNS, TLS, secret manager, firewall and operator verification |
| Git branch protection | EXTERNAL_BLOCKED | GitHub API confirmed `main` and the working branch are unprotected in this snapshot; repository owner must configure/review rules |
| Final ZIP | DEFERRED | Create only from latest accepted GitHub release candidate after agreed readiness gates; never create from an arbitrary branch |

## Source-level audit observations

These are static observations from the current working branch, not runtime test results:

- `application.yml`: Flyway is enabled; Hibernate schema mode is `validate`; JPA open-in-view is disabled; graceful shutdown is enabled; Actuator exposes health/info/metrics and health probes are enabled.
- `ProductionSecurityGuard`: production profile rejects weak/known-local JWT, admin and database credentials, rejects local admin email, and requires explicit HTTPS CORS origins. A dedicated unit-test class covers representative rejection cases. The latest local Windows verification run passed all 7 `ProductionSecurityGuardTest` tests.
- `SecurityConfig`: stateless bearer-token authentication; CSRF is disabled consistently with the non-cookie API contract; CORS credentials are disabled; API auth failures return 401 and authorization failures 403; admin APIs require ROLE_ADMIN; info/metrics require ROLE_ADMIN.
- `AuthService`: registration creates a user and returns an access token immediately; password length is bounded to BCrypt's 72 UTF-8 byte limit. A gap was found: login did not apply the same byte bound. Login now rejects passwords over 72 UTF-8 bytes before database lookup, and tests cover over-limit rejection plus exact-limit acceptance. Local Windows verification on 2026-11-26 passed all 5 `AuthServiceTest` tests, including the new login byte-limit regressions. The full backend suite passed: 113 tests, 0 failures, 0 errors, 0 skipped. Hosted CI remains separately blocked before job steps start.
- `AuthController` maps register and login directly to `AuthService`; no application-level limiter was found. To address the immediate public-edge abuse gap without account lockout, the host Nginx example applies shared-memory per-client-IP limits: login 10r/m with burst 10; registration 1r/m with burst 2. The public edge overwrites `X-Forwarded-For` with the actual remote address. The rate-zone include must be installed at Nginx `http` scope. These are source/config changes only; live host installation, `nginx -t` and 429 behavior are unverified. Users behind shared NAT may share the IP bucket; distributed attacks still require upstream WAF/bot controls.
- `JwtService` issues HS256 access tokens, requires a secret of at least 32 UTF-8 bytes, caps token lifetime at 24 hours and validates signature, algorithm, timestamps, subject, user ID and role-claim shape. The configured default is 720 minutes (12 hours). The authentication filter resolves enabled state and role from MySQL on every request rather than trusting the token role. Review refresh/revocation/session policy and operational key rotation before production.
- `AuthContext` / `lib/api.ts`: access token and cached identity are stored in browser localStorage and sent as a Bearer header. This is an explicit XSS-sensitive design choice; do not casually migrate to cookies because that changes the CSRF/session architecture. Verify CSP, output encoding, token expiry and unauthorized-session behavior.
- `App.tsx`: protected routes and client-side admin route guards exist. These are UX guards only; backend authorization remains the security boundary.
- `/api/learning-content/**` is permitted anonymously by the security matcher. The inspected public list/detail SQL queries for language curricula, topics, reference articles, tutorials and interviews explicitly filter records to `PUBLISHED`. Preserve and test this server-side filter; DRAFT and IN_REVIEW content must never be exposed.
- Frontend includes learner, admin, content, DSA, playground, study-plan, recommendations, projects and interview-journal routes. Presence of a route does not prove its API integration is complete.

## Verified repository assets (existence only)

- `docker-compose.production.yml`
- `docs/PRODUCTION_DEPLOYMENT_NETWORK.md`
- `docs/PRODUCTION_OPERATIONS_RUNBOOK.md`
- `deploy/nginx/codivara.conf.example`
- `deploy/nginx/codivara-rate-limits.conf.example`
- `docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md`
- `docs/LEARNING_LIBRARY_STATUS.md`
- `docs/RELEASE_ACCEPTANCE_PLAN_V93.md`
- `docs/CODE_PLAYGROUND_SECURITY.md`
- `docs/LIVE_RUNNER_SECURITY_CERTIFICATION.md`

These assets are not evidence of successful live production deployment, recovery, content approval or judge certification.

## CI evidence snapshot

| Evidence | Result | Interpretation |
|---|---|---|
| Latest observed Codivara CI run #1161 / ID `45684344218`, head `2ead9c8db422f6c5bf8869843203d857506f2c9b` | FAILURE; four jobs failed, Docker integration skipped | All four jobs had empty step lists, blank runner names and completed in about two seconds. Job-log download returned BlobNotFound. No test step is shown as executed; root cause is runner allocation/startup until GitHub provides further evidence |
| Latest observed supply-chain run #965 / ID `45684344242`, same head | FAILURE | Security job also had empty steps and blank runner name; no Trivy scan result was produced |
| Earlier candidate CI run #1153 / ID `45683905100` | FAILURE | Same pre-step/empty-log behavior |
| `main` run #138 / ID `44602987782`, commit `de7da43d51219d5f337024708b81e3234edda464` | FAILURE (previous snapshot) | Must inspect current status; do not confuse dynamic Dependabot Graph Update success with application CI |
| `ci/fix-first-run-failures` run #56 / ID `44068135113`, commit `24e0bf0445823d9b100177ae2dd94bb8df7ed84c` | SUCCESS | Historical evidence only |
| `feature/futuristic-learning-workspace` run #175 / ID `44614679181`, commit `6867c4840bfb5e8d942fe5dad4def7c23acca088` | SUCCESS | Historical branch-specific evidence only |
| Browser/release run #86, commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c` | SUCCESS (five jobs) | Earlier commit; axe incomplete checks still require human evaluation |

**Important:** Current candidate CI metadata shows the hosted jobs did not start executing steps (blank runner names, zero steps). Treat this as a GitHub runner/account/hosted-service issue to investigate, not as proof that the application code or new auth tests failed. Do not weaken CI requirements or disable security scans to get a green badge.

## Repository governance snapshot

- GitHub default branch is `main`, head `de7da43d51219d5f337024708b81e3234edda464`.
- GitHub API reports `main.protected=false` and `production/readiness-hardening.protected=false`.
- No branch protection or ruleset changes were made.
- GitLab remains authoritative according to project policy; this working branch is currently a GitHub staging branch.

## Immediate next actions

1. Resolve hosted-runner availability with GitHub Actions account/repository settings or wait for GitHub runner service recovery; then run the candidate checks once and inspect actual step logs.
2. Install the Nginx rate-limit zone file at `http` scope with the host site configuration, run `nginx -t`, reload safely and exercise login/registration 429 responses through the real public hostname. Confirm the actual proxy trust chain first.
3. Run focused auth integration tests for token expiry, disabled accounts, role changes and unauthorized-session behavior.
4. Audit critical learner/admin journeys route → API → controller → service → repository → migration → tests; fix the highest-impact integration gaps.
5. Validate production Compose rendering and startup guard contracts without reading any `.env` file.
6. Add a backup/restore rehearsal only against an isolated disposable database.
7. Update this ledger with exact commits, commands, run IDs, test counts and honest results.

## Local verification evidence — 2026-11-26

The user ran local verification on Windows 11 from `D:\\codivar-github`.

| Area | Result | Evidence |
|---|---|---|
| Backend Maven verification | PASS | 113 tests; 0 failures, 0 errors, 0 skipped; Maven BUILD SUCCESS. Includes 5 AuthServiceTest and 7 ProductionSecurityGuardTest cases. |
| Frontend dependency installation | PASS | Node v24.21.0; npm 11.19.0; npm install exit code 0. |
| Frontend TypeScript | PASS | `npm run typecheck` exit code 0. |
| Frontend production build | PASS | `npm run build` exit code 0; Vite transformed 1,629 modules. |
| Frontend tests | PASS | 13 tests; 0 failures, 0 skipped. |
| Frontend dependency audit | PASS | `npm audit --audit-level=high` reported 0 vulnerabilities. |
| esbuild install-script review | REVIEWED — NO POLICY CHANGE | `vite@7.3.8` resolves `esbuild@0.28.2`; npm 11 warns its install script is not yet explicitly approved. No script approval or security-policy weakening was performed. |

The first frontend readiness attempt failed only because dependencies were not installed in the local clone; after `npm install`, all frontend checks passed. The install-script warning remains documented for review.

The local install generated an untracked `frontend/package-lock.json`. The user supplied lockfile metadata showing lockfile version 3 and esbuild 0.28.2 with an integrity hash; the full lockfile itself has not been made available for inspection, so it has not been reviewed or committed. The GitHub workflow currently uses `npm install --no-audit --no-fund`, followed by `npm audit --audit-level=high`, so the absence of a committed lockfile is not the cause of the previously observed hosted-runner failures. Review the complete lockfile before committing it.

These local results do not establish a successful hosted GitHub Actions run, Docker integration/browser acceptance, production deployment, or external security certification.

## Not completed

No production host deployment, external port scan, real DNS/TLS validation, live Kubernetes/gVisor/CNI hostile-workload certification, backup restore rehearsal, human accessibility certification, independent content/licensing review, administrator approval, branch protection change, merge or deployment is claimed by this ledger.
