# Codivara production-readiness implementation status

**Last reconciled:** 2026-11-28  
**Working branch:** `production/readiness-hardening`  
**Latest branch head:** `e0aa704b5055b270605e91d9463ab2c6364c06d9`  
**Latest implementation:** serialized concurrent learner progress updates
**Overall:** IN PROGRESS — NOT PRODUCTION READY

This ledger is intentionally conservative. It distinguishes repository assets, source-level observations, automated test evidence and live-environment evidence. Tests/builds/migrations and runtime checks remain paused pending completion of the agreed implementation work. The new request-correlation tests have been added but not executed.

## Summary

| Area | Status | Current evidence / gap |
|---|---|---|
| Production network topology | IMPLEMENTED_UNVERIFIED | Production Compose overlay and Nginx topology guide exist; no real host/firewall/TLS verification |
| Production configuration guard | IMPLEMENTED_UNVERIFIED | Guard rejects weak/known-local production credentials and unsafe origins; prior local unit tests passed |
| CI pipeline | BLOCKED_RUNNER | Latest CI run #1209 (ID `46064267180`) on code head `e0aa704b5055b270605e91d9463ab2c6364c06d9` failed with four jobs showing no step data and Docker integration skipped. No test execution evidence. Investigate hosted runner allocation/account status rather than changing application code blindly |
| Supply-chain pipeline | BLOCKED_RUNNER | Supply-chain run #1013 (ID `46064267178`) failed; security job had no step data and its log artifact returned BlobNotFound. No Trivy scan result is available |
| Browser accessibility automation | IMPLEMENTED_UNVERIFIED | Prior browser run passed on an earlier commit; axe incomplete items need human disposition; current head not proven |
| Backend/core learner flows | IN_PROGRESS_AUDIT | Quiz duration is server-authoritative; learner catalogue/question/progress/bookmark/recommendation queries now enforce active language → technology → topic hierarchy. Focused tests exist but are not run; route-to-service-to-repository integration remains open |
| Authentication/authorization | IMPLEMENTED_UNVERIFIED | JWT validation and DB-backed roles remain; V48 adds token-version revocation, authenticated account-wide logout, frontend logout integration and regression tests. Tests and migration have not been run |
| Database migrations | IMPLEMENTED_UNVERIFIED | Flyway enabled, Hibernate schema mode is validate and migrations are additive; V48 is pending local upgrade-path verification |
| Backup/restore | NOT_STARTED | No successful isolated restore evidence in this working audit |
| Observability/logging | IN_PROGRESS | Actuator health probes and metrics are configured; server-generated `X-Request-Id` is now added to responses and MDC, with a logging pattern configured. Redaction, actionable alerting and runtime evidence remain open |
| Dependency/container security | IN_PROGRESS_AUDIT | Prior local npm audit reported zero vulnerabilities; hosted Trivy workflow did not reach a scan step in the latest observed run |
| Content publication safety | IMPLEMENTED_UNVERIFIED | Public learning-content list/detail queries inspected in the service filter records to PUBLISHED; editorial/licensing review remains incomplete |
| Public coding judge | EXTERNAL_BLOCKED | Must remain disabled until live gVisor/CNI/cluster hostile-workload certification and approval |
| Production hosting | EXTERNAL_BLOCKED | Requires approved host, DNS, TLS, secret manager, firewall and operator verification |
| Git branch protection | EXTERNAL_BLOCKED | GitHub API reports the working branch is unprotected in this snapshot; repository owner must configure/review branch rules |
| Final ZIP | DEFERRED | Create only from latest accepted GitHub release candidate after agreed readiness gates; never create from an arbitrary branch |

## Source-level audit observations

These are static observations from source review, not runtime test results:

- `application.yml`: Flyway is enabled; Hibernate schema mode is `validate`; JPA open-in-view is disabled; graceful shutdown is enabled; Actuator exposes health/info/metrics and health probes are enabled. The latest increment adds an MDC request ID to the logging level pattern.
- `ProductionSecurityGuard`: production profile rejects weak/known-local JWT, admin and database credentials, rejects local admin email, and requires explicit HTTPS CORS origins. A dedicated unit-test class covers representative rejection cases. The prior local Windows verification passed all 7 `ProductionSecurityGuardTest` tests.
- `SecurityConfig`: stateless bearer-token authentication; CSRF is disabled consistently with the non-cookie API contract; CORS credentials are disabled; API auth failures return 401 and authorization failures 403; admin APIs require ROLE_ADMIN; info/metrics require ROLE_ADMIN. The new `/api/auth/logout` and `/api/auth/me` routes are explicitly authenticated.
- `AuthService`: registration and login normalize email with `Locale.ROOT`; both reject BCrypt inputs over 72 UTF-8 bytes. The prior local Windows verification passed all 5 `AuthServiceTest` tests before the latest logout changes.
- `JwtService`: issues HS256 access tokens, requires a secret of at least 32 UTF-8 bytes, caps token lifetime at 24 hours and validates signature, algorithm/type, subject, positive user ID, issue/expiry timestamps, optional not-before and claim shape. The current configured default is 720 minutes (12 hours). The JWT/session implementation adds a required non-negative `ver` claim.
- `JwtAuthenticationFilter`: resolves account enabled state, ID/email identity, current role and token version from MySQL on every request. It never grants authority from the token role claim. Only `USER` and `ADMIN` database roles are accepted; unknown roles fail closed.
- `POST /api/auth/logout`: authenticated endpoint returning 204. It atomically increments `app_users.token_version`, invalidating every access token for that account across devices on the next request. There is no refresh-token or per-device session API.
- Migration `V48__add_account_token_version.sql` is additive and leaves all historical migrations unchanged. Existing tokens without `ver` will be rejected after rollout; users must sign in again.
- Frontend `AuthContext` now attempts server-side revocation and always clears the current browser's credentials. If the network is unavailable, local sign-out still occurs but server-side revocation cannot be confirmed; the access token expires normally.
- Frontend `AuthContext` / `lib/api.ts` continue to store the access token and cached identity in browser localStorage and send a Bearer header. This remains an XSS-sensitive design choice; this change does not solve browser-side token theft. CSP, output encoding and dependency hygiene still require verification. Do not casually migrate to cookies because that changes the CSRF/session architecture.
- `App.tsx`: protected routes and client-side admin route guards exist. These are UX guards only; backend authorization remains the security boundary.
- `/api/learning-content/**` is permitted anonymously by the security matcher. Inspected public list/detail SQL paths filter records to PUBLISHED. Preserve and test this server-side filter; DRAFT and IN_REVIEW content must never be exposed.
- Frontend includes learner, admin, content, DSA, playground, study-plan, recommendations, projects and interview-journal routes. Presence of a route does not prove its API integration is complete.
- `RequestCorrelationIdFilter` generates a UUID for each HTTP request, deliberately ignores client-supplied request IDs, returns `X-Request-Id`, places the same value in MDC for log correlation, and restores/removes MDC state in `finally`. Focused tests were added for response/MDC consistency, untrusted incoming IDs and MDC restoration; they have not been run.
- Quiz submission no longer trusts the client-reported `durationSeconds` for persisted attempts, study-plan practice minutes or the response. `QuizSession` measures elapsed seconds between its server-created `created_at` and server-side submission time, clamps negative values to zero and caps recorded time at 7,200 seconds. The request field remains for backward compatibility and retains its validation constraints. `QuizSessionDurationTest` covers normal elapsed time, negative clock deltas and the 2-hour cap; tests have not been run.
- Quiz start may return fewer questions than requested when the published MCQ pool is small; quiz submission DTO validation now permits 1–30 answers, while service-level exact matching against persisted session question IDs remains in force. This closes a dead-end for short rounds without permitting arbitrary question sets. A static lifecycle audit confirmed ownership-scoped session lookup, expiry/replay checks, pessimistic write locking and per-question option ownership checks. No DB-backed concurrency test has been run.
- Dashboard and progress summary previously loaded all due progress rows just to count them, and dashboard loaded all public bookmark entities just to count them. Added aggregate JPQL count methods for due public progress and public bookmarks, applying the published + active language/technology/topic filters. Service regression tests were updated to expect the aggregate queries; tests have not been run.
- Bookmark creation previously used a check-then-insert sequence (`exists` followed by `save`). Two simultaneous requests could both observe absence and race on the unique `(user_id, question_id)` key. `LearningService.addBookmark` now uses a single MySQL `INSERT IGNORE` repository operation, relying on the existing unique constraint to make repeated and concurrent saves idempotent. The public-question check still runs before insertion. This is a source-level correction; no concurrency test or MySQL execution has been run.
- Progress updates had the same absent-row race: concurrent first-time updates could both observe no `question_progress` row and collide on `uk_progress_user_question`. `updateProgress` now obtains a pessimistic write lock on the authenticated account row before checking/inserting progress. The account primary key is used for the lock query; this serializes progress writes for that account, including first writes where there is no child row to lock. The service now reads existing progress once and computes the next review date from the same captured timestamp. Added a focused service regression test for the lock path and single repository read; it has not been run.
- Public catalogue and question visibility now consistently follows the active hierarchy: language, technology and topic must all be active in addition to the question being published. Question search/detail, mixed/topic quiz pools, dashboard question counts, progress/revision lists, bookmark lists, progress counts, recommendations and catalogue technology/topic listings use explicit JPQL queries with the hierarchy constraints. Historical progress/bookmark/attempt rows are preserved; deactivation hides content rather than deleting history. Static call-site review completed; no backend build or runtime query validation has been run.
- Authentication edge abuse protection is configured in the host Nginx example: login 10r/m with burst 10; registration 1r/m with burst 2; 429 JSON with Retry-After; forwarded client IP overwritten at the public trust boundary. Static validator passed 22/22 contracts in the user's local run. Live Nginx installation, `nginx -t` and live 429 behavior remain unverified. Shared NAT users may share an IP bucket; distributed attacks still require upstream WAF/bot controls.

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
- `docs/production-readiness/JWT_AUTH_SESSION_AUDIT.md`

These assets are not evidence of successful live production deployment, recovery, content approval or judge certification.

## CI evidence snapshot

| Evidence | Result | Interpretation |
|---|---|---|
| Latest observed Codivara CI run #1203 / ID `46063549486`, head `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131` | FAILURE; four jobs failed, Docker integration skipped | All four jobs had empty step lists, blank runner names and completed in about two seconds. Job-log download returned BlobNotFound. No test step is shown as executed; exact root cause remains unknown |
| Latest observed supply-chain run #1007 / ID `46063549321`, same head | FAILURE | Security job had empty steps and blank runner name; no Trivy scan result was produced |
| Earlier candidate CI run #1153 / ID `45683905100` | FAILURE | Same pre-step/empty-log behavior |
| `main` run #138 / ID `44602987782`, commit `de7da43d51219d5f337024708b81e3234edda464` | FAILURE (prior snapshot) | Historical snapshot; inspect current status before drawing conclusions |
| `ci/fix-first-run-failures` run #56 / ID `44068135113`, commit `24e0bf0445823d9b100177ae2dd94bb8df7ed84c` | SUCCESS | Historical evidence only |
| `feature/futuristic-learning-workspace` run #175 / ID `44614679181`, commit `6867c4840bfb5e8d942fe5dad4def7c23acca088` | SUCCESS | Historical branch-specific evidence only |
| Browser/release run #86, commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c` | SUCCESS (five jobs) | Earlier commit; axe incomplete checks still require human evaluation |

**Important:** The observed candidate hosted jobs did not start executing steps (blank runner names, zero steps). Treat this as an unresolved runner/account/hosted-service issue, not as proof that application tests failed. Do not weaken CI requirements or disable security scans to obtain a green badge.

## Repository governance snapshot

- GitHub default branch is `main`; this work has only advanced `production/readiness-hardening`.
- The working branch was reported unprotected by the GitHub API at the latest branch inspection. No branch protection or ruleset changes were made.
- GitLab remains authoritative according to project policy; this working branch is a GitHub staging branch.
- No merge, deployment, content publication, production infrastructure change, or main-branch change was made.

## Immediate next actions

1. Pull this branch on the user's Windows machine and run the consolidated backend/frontend checks, including Flyway upgrade validation against a disposable local database and logout/stale-token integration tests.
2. Install the Nginx rate-limit zone file at `http` scope with the host site configuration, run `nginx -t`, reload safely and exercise login/registration 429 responses through the real public hostname. Confirm the proxy trust chain first.
3. Continue auditing critical learner/admin journeys route → API → controller → service → repository → migration → tests; fix the highest-impact integration gaps.
4. Validate production Compose rendering and startup guard contracts without reading any `.env` file.
5. Add a backup/restore rehearsal only against an isolated disposable database.
6. Update this ledger with exact commits, commands, run IDs, test counts and honest results.

## Prior local verification evidence — 2026-11-26

The user ran local verification on Windows 11 from `D:\\codivar-github`. These results predate the JWT/session changes in this branch.

| Area | Result | Evidence |
|---|---|---|
| Backend Maven verification | PASS | 113 tests; 0 failures, 0 errors, 0 skipped; Maven BUILD SUCCESS. Included 5 AuthServiceTest and 7 ProductionSecurityGuardTest cases at that time |
| Frontend dependency installation | PASS | Node v24.21.0; npm 11.19.0; npm install exit code 0 |
| Frontend TypeScript | PASS | `npm run typecheck` exit code 0 |
| Frontend production build | PASS | `npm run build` exit code 0; Vite transformed 1,629 modules |
| Frontend tests | PASS | 13 tests; 0 failures, 0 skipped |
| Frontend dependency audit | PASS | `npm audit --audit-level=high` reported 0 vulnerabilities |
| esbuild install-script review | REVIEWED — NO POLICY CHANGE | `vite@7.3.8` resolves `esbuild@0.28.2`; npm 11 warned its install script was not explicitly approved. No script approval or security-policy weakening was performed |

The first frontend readiness attempt failed only because dependencies were not installed in the local clone; after `npm install`, all frontend checks passed. The install-script warning remains documented for review.

The local install generated an untracked `frontend/package-lock.json`. The user supplied lockfile metadata showing lockfile version 3 and esbuild 0.28.2 with an integrity hash; the full lockfile itself has not been made available for inspection, so it has not been reviewed or committed. The GitHub workflow uses `npm install --no-audit --no-fund`, followed by `npm audit --audit-level=high`. The lockfile is not part of this authentication change batch.

## Latest hosted workflow recheck — 2026-11-28\n\nCodivara CI run #1203 (ID `46063549486`) and supply-chain run #1007 (ID `46063549321`) on code head `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131` completed as failures. Backend, frontend, content-policy and isolated-runner jobs reported `steps: null`; Docker integration was skipped. This is consistent with the previously observed pre-step runner failure. No source tests or security scans are evidenced as having executed.\n\n## Verification state for this change batch

**NOT RUN, by explicit user instruction:** Maven tests, frontend tests, typecheck, build, Flyway migration execution, HTTP integration tests and live logout/revocation checks. Regression tests were edited but not executed. The user will run the consolidated verification locally after the five audit areas are complete.

## Not completed

No production host deployment, external port scan, real DNS/TLS validation, live Kubernetes/gVisor/CNI hostile-workload certification, backup restore rehearsal, human accessibility certification, independent content/licensing review, administrator approval, branch protection change, merge or deployment is claimed by this ledger.


## Learner workflow audit — 2026-11-27

- Source review found that due-review lists, bookmark lists, dashboard totals and progress summaries could include learner records for questions that an administrator had since unpublished. The per-question progress-status endpoint also did not verify the question was still published.
- Updated `QuestionProgressRepository` and `BookmarkRepository` to scope these views to published questions, then updated `LearningService` to use the filtered queries. Existing learner progress and bookmark rows are retained; they are hidden while the associated question is unpublished and become visible again if republished.
- Added `LearningServicePublicationVisibilityTest` regression coverage. **Not executed**, per the user's instruction to defer all test execution until the planned work is complete.
- Source review also confirmed that quiz-session submission looks up the session by both public ID and authenticated user ID and uses a pessimistic write lock; project and interview-journal updates/deletes include the authenticated user's ID. These are source observations, not database-backed concurrency or multi-account test evidence.
- See `docs/production-readiness/LEARNER_FLOW_AUDIT.md`.

**Verification:** No tests, builds, migrations or runtime checks were run for this learner-flow change batch.


## API input-boundary audit — 2026-11-27

- Added Bean Validation size bounds to admin catalog/question payloads, constrained question options to at most 10, and constrained quiz submissions to the supported 3–30 question range.
- Added positive-ID constraints for question creation and quiz topic/answer identifiers. Null quiz answer values remain valid to preserve the existing unanswered-question scoring behavior.
- Admin question metadata now uses locale-independent normalization, and TEXT questions cannot be saved with MCQ options.
- Added an admin regression test for TEXT/MCQ option consistency. **Not executed**, per user instruction.
- See `docs/production-readiness/API_INPUT_HARDENING.md`.

**Verification:** No tests, builds, migrations or runtime checks were run for this API input-hardening change batch.


## Deployment topology and final audit notes — 2026-11-27

- Static review of the production Compose overlay and base services confirmed that the current stack is single-host and single-instance (one MySQL, Redis, Kafka broker, backend and frontend). Health checks/restart policies do not provide high availability or host-level disaster recovery. The deployment guide now states this limitation and requires managed/clustered services and multi-instance orchestration if approved availability objectives demand HA.
- Corrected the deployment guide's frontend port example to match the actual loopback mapping `127.0.0.1:3000:8080`.
- Extended the Nginx/production-topology static validator to assert the documented port and single-instance limitation. The validator was **not run** for this change batch.
- API request validation now bounds admin content fields and quiz payload sizes, constrains positive identifiers and rejects MCQ options attached to TEXT questions. Null selected-option values remain supported for unanswered quiz questions.
- See `docs/production-readiness/API_INPUT_HARDENING.md`, `docs/production-readiness/LEARNER_FLOW_AUDIT.md` and `docs/PRODUCTION_DEPLOYMENT_NETWORK.md`.

**Verification:** No test cases, builds, Docker Compose rendering, migrations, Nginx checks or runtime checks were run for these changes. They are source/documentation changes awaiting local verification.


## Bookmark concurrency audit — 2026-11-28

- Replaced the bookmark check-then-insert sequence with a single native MySQL `INSERT IGNORE` operation. The existing unique constraint `uk_bookmark_user_question` is the atomic deduplication boundary; repeated and simultaneous saves no longer surface a duplicate-key race to the learner. Public question visibility is still checked before the insert.
- The change is limited to bookmark creation and does not alter removal, historical records or public visibility filtering.
- Commit: `5850a660a7cac0fc6978ac24afd9ba3cfa916cea`.
- Static source review only. Maven tests, MySQL execution and concurrent-request tests were not run. Verify the native insert against the supported MySQL version in the user's disposable local test database during the planned consolidated verification.


## Hosted workflow recheck — 2026-11-28 bookmark change

Codivara CI run #1206 (ID `46063825253`) and supply-chain run #1010 (ID `46063825595`) were triggered by bookmark implementation commit `5850a660a7cac0fc6978ac24afd9ba3cfa916cea`. All four CI validation jobs again returned `steps: null`; Docker integration was skipped. The supply-chain security job also returned `steps: null` and dependency review was skipped. No test, build or security scan execution is evidenced. This remains a hosted runner/startup issue with exact root cause unconfirmed, not proof of source failure.


## Hosted workflow recheck — 2026-11-28 progress concurrency change

Codivara CI run #1208 (ID `46063905638`) and supply-chain run #1012 (ID `46063905666`) were triggered by progress implementation commit `e0aa704b5055b270605e91d9463ab2c6364c06d9`'s parent code head `a26b55d7e9f7e7bf41673d5e6e72ee3485b0d7c4`. CI validation jobs returned `steps: null`; Docker integration was skipped. The supply-chain security job returned `steps: null`; dependency review was skipped. No tests, builds or scans are evidenced as executed. Exact hosted runner/startup cause remains unconfirmed.

## Verification state for learner concurrency changes

Bookmark insertion and progress update concurrency fixes are source-level only. No Maven tests, MySQL SQL execution, concurrent-request integration tests, migration execution or runtime checks have been run. Both fixes require disposable-MySQL verification before production reliance.


## Hosted workflow recheck — progress concurrency code head

Codivara CI #1209 (ID `46064267180`) and supply-chain #1013 (ID `46064267178`) ran for `e0aa704b5055b270605e91d9463ab2c6364c06d9`. The CI's four validation jobs had `steps: null` and Docker integration was skipped; the supply-chain security job had `steps: null` and dependency review was skipped. No tests, builds or scans are evidenced as executed. The subsequent documentation checkpoint runs are tracked separately below in the handoff.
