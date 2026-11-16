# Codivara release gate matrix

This document separates implemented project scope from evidence that can only be established in a fully provisioned build/deployment environment. Static checks, local fixtures and mocked Kubernetes tests are not substitutes for production deployment validation.

## Six development workstreams

| Workstream | Implemented in the cumulative project | Current local evidence | Remaining release evidence |
|---|---|---|---|
| 1. DSA content quality | 36 lesson drafts, 72 exercise drafts, 36 expanded interview guides; V23–V25 lesson-depth and V27–V31 solution-workshop expansions | Content audit: 1,445 checks; V27–V31 verifiers: 108, 108, 108, 108 and 109 checks | Source-by-source fact review, editorial review and approval. All content remains DRAFT. |
| 2. DSA implementation coverage | Four-language examples for all 36 topics (144 fixtures) | 144/144 exact-output runs passed with Python, Java 21, C++20 and Node.js 22 | Human review before any example is marked VERIFIED/PUBLISHED; exercise-specific runtime evidence after trusted runner deployment. |
| 3. Judge testcase suites | 70 executable exercises, each with six draft candidates across sample, boundary, stress, edge, additional public sample and regression batches | All six 70/70 oracle suites passed; migration validator: 1,820 checks; candidate coverage: 595 checks | Independent administrator review and approval. No config is READY; no testcase is auto-approved. |
| 4. Isolated execution infrastructure | Separate control/agent services, per-case disposable Jobs, gVisor RuntimeClass contract, Restricted PSA checks, exact default-deny policy preflight, admitted-Pod verification, bounded resource controls and stale-Job cleanup | Runner unit tests: 55/55; infrastructure validator: 108 checks; all four local toolchain smoke tests passed | Live Kubernetes/gVisor/CNI tests, admission/RBAC verification, image digest provenance, tenant-isolation, hostile-workload/escape, resource-exhaustion, load and cleanup tests. Keep runner disabled until all pass. |
| 5. Backend testing and security | Database-backed JWT role checks, account-scoped quotas, fail-closed runner client, DSA review gates, account-isolation/privacy JUnit source coverage, stricter standalone Playground result validation, and locale-safe email plus BCrypt UTF-8 registration boundary checks, production-profile credential/CORS startup guard | DSA judge static contracts: 126 checks; Playground static contracts: 23 checks; V77 backend security structure: 20/20; V79 auth registration structure: 9/9; V80 API security-header structure: 6/6; V82 production guard structure: 11/11; V83 strict CORS origin parsing: 7/7; V84 actuator access contracts: 6/6; V85 production admin-email contracts: 6/6; V86 CORS credential-mode contracts: 6/6; V88 production Compose network source contracts: 9/9 plus 13/13 rendered-config fixture assertions; V87 production Compose overlay contracts: 9/9; runner unit tests 55/55 and frontend dependency-free tests 13/13 re-run in V84; Java 21 syntax parse previously covered 107 files / 0 errors; AuthService and production guard JUnit tests added but not executed | Maven dependency-aware compile and JUnit execution; MySQL 8.4/Flyway V1–V36 integration; authenticated API, quota concurrency and database-backed registration tests. |
| 6. Frontend, CI and release verification | React/TypeScript learning platform, DSA judge review, standalone Playground, GitHub Actions content/runner/Maven/frontend/Docker jobs; CI validates V75 claim-to-source traceability and draft-only publication state alongside V78 workflow contracts and V79 auth-registration policy | Dependency-free frontend tests: 13/13; V75 claim/source validator: 180/180 topics and 540/540 records DRAFT / NOT_PUBLISHED; CI workflow structure: 9/9 with all 56 referenced Python scripts present; typecheck/build still blocked by missing React/React Router/Vite dependencies | Dependency-equipped semantic TypeScript/Vite production build, browser E2E/accessibility and full Docker Compose integration. |

## One-command high-value local checks

From the project root:

```bash
python scripts/validate_learning_library.py
python scripts/validate_platform_stabilization.py
python scripts/validate_dsa_platform.py
python scripts/audit_dsa_content_quality.py
python scripts/validate_dsa_code_judge.py
python scripts/validate_code_playground.py
python scripts/validate_dsa_judge_candidate_coverage.py
python scripts/validate_dsa_judge_migration.py
python scripts/validate_dsa_implementation_coverage.py
python scripts/verify_dsa_implementations.py --jobs 4
python scripts/validate_runner_infrastructure.py
python -m unittest discover -s runner/tests -v
python -m compileall -q runner/control runner/agent runner/tests scripts
cd frontend && node --experimental-strip-types --test
```

The implementation verifier uses a bounded worker pool to run the independent fixtures concurrently. `--jobs` accepts 1–8; the CI default is 4.

## Release rule

The public code runner and judge must remain disabled until the live infrastructure, dependency-aware backend/frontend builds, database migrations, Docker integration and browser acceptance gates have passed. A green static/unit suite is necessary but not sufficient for production approval.

## Additional feature added after V38

**Personal Study Plan (V34):** authenticated daily goals, quiz-based activity tracking, current/longest streaks, and a 30-day heatmap are implemented. Static contract validation passed 23/23 and the streak algorithm compiled and passed smoke checks. The JUnit test is included but awaits Maven execution; V34 awaits live MySQL/Flyway verification.


## Additional feature added after V39

**Personalised Learning Recommendations (V40):** added authenticated, read-only topic recommendations derived from per-account mastery/revision state and topic-scoped quiz results. Ranking is explainable, prioritises overdue revision and repeated low accuracy, filters unpublished questions and inactive catalogue entries, and excludes mixed-topic quiz attempts from topic accuracy. Added learner page, dashboard preview, topic-targeted practice deep links, seven policy tests and CI static contract validation (34 checks). Full Maven/JUnit and live database verification remain outstanding release gates.

## Additional feature added after V40

**Personal Project Workspace (V41):** added account-owned project tracking with bounded project/milestone counts, HTTP(S)-only repository links, status/target dates, milestone completion, progress summaries, cascade cleanup, learner UI and CI static contract validation (26 checks). V35 requires live MySQL/Flyway verification; dependency-aware Maven/JUnit and browser E2E remain outstanding.


**Interview Journal (V42):** added account-scoped interview planning and reflection with a 100-entry cap, round/status/confidence constraints, indexed queries, cascade cleanup, authenticated CRUD and summary APIs, learner UI, dashboard/navigation entry and a 26-check CI contract validator. V36 awaits live MySQL/Flyway verification; Maven/JUnit, authenticated API integration and browser E2E remain release gates.

## Additional feature added after V42

**Interview Readiness Overview (V43):** added a unified authenticated learner dashboard combining existing concept mastery, quiz history, DSA topic completion, interview-journal confidence and upcoming interview data. The readiness pulse averages only dimensions with a recorded baseline and is explicitly described as an indicative learning signal, not a hiring prediction. It reuses existing account-scoped APIs and requires no migration. Static contract validation passed 27/27; full frontend typecheck/build and browser E2E remain outstanding.


## V44 enhancement note

The existing Interview Readiness feature was refined rather than duplicated. DSA follow-through is explicitly based on started/tracked topics, and a CI validator cross-checks all six API paths against backend controller mappings. Static validation passed 28/28; full frontend typecheck/build and browser E2E remain open.


## V45 DSA practice feedback enhancement

The existing DSA topic page now reveals hints progressively, displays attempt counts, and clearly distinguishes self-reported IDE attempts from secure judge verdicts. Existing solution gating and judge integration are preserved. Static feature validation passed 25/25; full browser interaction and dependency-aware frontend build remain open.

## V46 DSA judge-based mastery feedback

The existing DSA exercise-attempt response now includes account-scoped aggregates from `dsa_code_submissions`. The topic page displays accepted/submitted exercise counts and latest verdict-based revision guidance. Self-reported IDE practice and explicit topic completion remain separate. Runner infrastructure failures are excluded from performance aggregates. Static DSA feedback validation passed 37/37 and TSX syntax transpilation passed. Dependency-aware frontend build, Maven/JUnit, live MySQL/Flyway and browser E2E remain open release gates.


## V77 backend-security and CI continuation (2026-11-16)

- `DsaServiceAccountIsolationTest` adds five focused test cases for authenticated-account progress reads/writes, account-scoped exercise-attempt aggregates, solution unlock checks and self-reported attempt writes. These JUnit tests are source additions only until Maven CI executes them.
- `CodePlaygroundService` now rejects missing/out-of-range runner metrics and incomplete completed results, maps a non-zero exit code to `RUNTIME_ERROR`, applies API-side time/memory/output limits even if the runner returns `COMPLETED`, and truncates stdout/stderr within the configured output budget without splitting UTF-8 code points. Seven regression tests cover these cases; Maven/JUnit has not run here.
- `scripts/validate_backend_security_contracts_v77.py` checks 20 key authorization, account-isolation, hidden-case privacy, quota-lock, runner transport and output-safety invariants. It passed locally and is added as a CI content-validation step.
- Current execution boundary: JDK 21 syntax parse covered 106 backend Java files with zero parse errors; this is not dependency-aware compilation. Maven, Docker, MySQL and React/Vite dependencies are unavailable locally. Frontend Node tests passed 11/11; typecheck/build, DB migrations, Docker integration and browser E2E remain open.

## V78 CI and release-verification continuation (2026-11-16)

- Corrected the learning-library validator's source-heading recognition. The initial reported Rust source-block failure was a validator false-negative caused by a stricter-than-current exact heading match; the source section was present. The corrected validator passes all 540 DRAFT records across 15 languages and 180 topics.
- Added a CI workflow contract validator: 8/8 checks passed, including all 44 Python script references, read-only workflow permissions, required backend/frontend/runner jobs, Docker integration dependencies and safe volume-preserving cleanup. It is wired into the content-validation job. This is static workflow inspection, not a hosted CI run.
- Re-ran runner tests 55/55, frontend Node tests 11/11, DSA implementation executions 144/144, six DSA judge oracle suites at 70/70 each, and the DSA content-quality structural audit at 1,445/1,445. Security/platform/content validators also passed; see `docs/SESSION_PROGRESS_V78.md` for exact counts.
- An npm lockfile-generation attempt timed out; no lockfile or `node_modules` was created. TypeScript semantic checks and Vite production build remain blocked by missing dependencies.
- Maven/JUnit, MySQL/Flyway, Docker Compose integration, browser E2E/accessibility, hosted CI, live Kubernetes/gVisor security and independent editorial/admin review remain open. The judge and runner remain disabled; all 540 learning records remain DRAFT / NOT_PUBLISHED.

## V79 authentication registration correctness continuation (2026-11-16)

- Registration email canonicalization now uses `Locale.ROOT` so account identifiers do not depend on the machine's default locale. Both registration and login lookup use the same normalization helper.
- New registrations now reject password input exceeding 72 UTF-8 bytes before hashing or persistence. This addresses BCrypt's 72-byte input boundary; a UI limit measured only in characters can otherwise permit multi-byte strings beyond that boundary. The OWASP Password Storage Cheat Sheet documents bcrypt's 72-byte maximum: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- The React registration page uses a shared `TextEncoder` byte-count helper and displays the same limit before sending the request. The established login path was intentionally not given a new byte restriction, preserving compatibility for any existing legacy account.
- Added JUnit source tests for Turkish-default-locale email normalization, acceptance at exactly 72 UTF-8 bytes, and rejection above the limit. Maven/JUnit could not be executed in this environment.
- Added frontend tests for ASCII and multibyte boundaries. `npm test` passed 13/13; auth registration static contracts passed 9/9; CI workflow static contracts passed 8/8 and confirm all 45 referenced Python scripts exist.
- No migration, schema, database, Compose service/port/volume, runner enablement or publication status changed. All 540 learning records remain DRAFT / NOT_PUBLISHED. Full frontend typecheck/build, Maven/JUnit, MySQL/Flyway, Docker, browser and live runner gates remain open.



## V80 API response-header hardening continuation (2026-11-16)

- The stateless Spring Security API filter chain now explicitly denies framing (`X-Frame-Options: DENY`) and applies `Referrer-Policy: strict-origin-when-cross-origin`, reducing clickjacking exposure and cross-origin URL referrer leakage.
- Added `scripts/validate_security_headers_contracts_v80.py`; 6/6 source-contract checks passed. The validator is wired into the content-validation CI job, and the workflow contract validator confirms all 46 referenced Python scripts exist.
- Re-ran frontend dependency-free tests: 13/13 passed. Existing V77 backend security contracts passed 20/20 and V79 registration contracts passed 9/9.
- This is source-level verification only. Maven/Spring integration tests and live HTTP response-header checks remain outstanding because Maven and the provisioned backend environment are unavailable.
- No database migration, account data, runner/judge enablement, publication state, Compose service, port, or named volume was changed. All 540 learning records remain DRAFT / NOT_PUBLISHED.


## V81 registration conflict correctness continuation (2026-11-16)

- Duplicate registration email pre-checks now return HTTP 409 Conflict rather than a generic 400 validation response.
- Database uniqueness/integrity races are also mapped to a generic 409 response, without returning SQL, constraint names or submitted values. This closes the check-then-insert race at the API error-mapping boundary; live concurrent MySQL verification remains pending.
- Added JUnit source coverage for duplicate pre-check behavior and safe integrity-conflict responses, plus `scripts/validate_auth_conflict_contracts_v81.py`; 6/6 structural checks passed and the validator is wired into CI.
- CI workflow contracts pass 8/8 with all 47 referenced Python scripts present. Existing security-header, backend-security and registration validators pass 6/6, 20/20 and 9/9 respectively.
- Maven/JUnit and live MySQL concurrency testing remain unexecuted in this environment. No migration/schema or persistent service identity changed.


## V82 production startup security continuation (2026-11-16)

- Added a production-profile startup guard for known local/default JWT/admin/database credentials, minimum secret lengths, local administrator bootstrap email, and wildcard/non-HTTPS/local/path-bearing CORS origins. It runs only under Spring `prod` or `production` profiles; local Compose defaults to `development`.
- Docker Compose now makes the Spring profile, DB password, root password and CORS allowlist configurable; MySQL and backend use the same configurable application DB password, and the healthcheck reads the container's configured password. Compose project/service/volume identities are preserved.
- Added JUnit source coverage and an 11-check static validator wired into CI. Workflow contracts pass 8/8 and verify 48 referenced Python scripts. Runner tests pass 55/55, frontend Node tests 13/13, and the existing security validators pass.
- Maven/JUnit, Docker, MySQL, Spring startup and live Compose healthcheck were not run in this environment. Production deployment must explicitly select `SPRING_PROFILES_ACTIVE=production` and set unique `JWT_SECRET`, `ADMIN_PASSWORD`, `ADMIN_EMAIL`, `DB_PASSWORD`, `MYSQL_ROOT_PASSWORD` and HTTPS `CORS_ALLOWED_ORIGINS`; the app guard does not validate the MySQL root secret.


## V83 production CORS origin parsing hardening (2026-11-16)

- Production CORS origin parsing now preserves empty tokens (`split(",", -1)`) so a trailing comma or doubled comma cannot be silently ignored. Empty entries fail the production startup guard.
- Production CORS origins now require a dotted DNS hostname and reject IP literals (including IPv4 and IPv6 forms), single-label/internal service names, trailing-dot hostnames and local suffixes, in addition to the existing HTTPS/no-path/no-query/no-user-info requirements.
- Expanded `ProductionSecurityGuardTest` regression cases to cover private IPv4 addresses, integer-form IPv4, internal single-label hosts, and empty origin-list entries. Added `scripts/validate_production_cors_origin_contracts_v83.py` and wired it into CI.
- Local static contracts: V83 CORS 7/7; V82 production guard 11/11; CI workflow contracts 8/8 (49 referenced Python scripts present). JUnit source was expanded but Maven/Spring runtime tests remain unexecuted.
- This validation is configuration hardening, not a guarantee against DNS rebinding or malicious control of a legitimate public domain. Production operators must still own and secure their DNS and TLS configuration.
- No DB schema/migration, Compose identity, service/port/volume, runner enablement or content publication state changed. All 540 learning records remain DRAFT / NOT_PUBLISHED; runner and judge remain disabled.


## V84 actuator operational endpoint access control (2026-11-16)

- `/actuator/info`, `/actuator/metrics` and `/actuator/metrics/**` now require the `ADMIN` role. Previously, the authenticated fallback allowed every signed-in account (including learners) to read operational metadata and metrics.
- Public health and health-probe paths remain available for orchestration. Health details remain `when_authorized`, and the web-exposed actuator set remains limited to health, info and metrics.
- Added `scripts/validate_actuator_access_contracts_v84.py` and wired it into CI. Local static contracts passed 6/6. Authenticated Spring HTTP authorization tests remain pending because Maven/Spring integration is unavailable.
- No migration/schema, database identity, Compose project/service/port/volume, runner enablement or content publication state changed.


## V85 production bootstrap administrator email validation (2026-11-16)

- Production startup now requires the bootstrap administrator email to contain exactly one non-edge `@`, a dotted domain, and no local/localhost or IP-literal domain. This closes the previous gap where values such as `admin@localhost` or `admin@internal` could pass the production profile guard despite being non-public hostnames.
- Added JUnit source coverage for localhost, single-label internal domains, `.local` / `.localhost` domains and IP-literal domains, plus a six-check CI static validator.
- Static checks passed 6/6; the V82 production guard validator remains 11/11. Maven/JUnit execution is still required to prove Spring runtime behavior.
- No database migration/schema, Compose identity, runner enablement or learning publication status changed.


## V86 stateless API CORS credential mode (2026-11-16)

- Disabled `Access-Control-Allow-Credentials` for the stateless API. The application authenticates through an explicit `Authorization: Bearer` header, uses `SessionCreationPolicy.STATELESS`, and the frontend source does not opt into cookie credentials. The Authorization header remains explicitly allowed by CORS.
- This avoids unnecessarily authorizing credentialed cross-origin browser requests/cookies. If cookie-based authentication is introduced later, it requires a separate threat-model and CSRF review before re-enabling credentialed CORS.
- Added a six-check static contract validator and CI integration. Static checks passed 6/6; actual browser preflight and authenticated request behavior remain external tests.
- No DB schema/migration, Compose identity, runner enablement or publication status changed.


## V87 fail-closed production Compose overlay (2026-11-16)

- Added `docker-compose.production.yml` as an explicit overlay. It forces `SPRING_PROFILES_ACTIVE=production` and requires externally supplied `DB_PASSWORD`, `MYSQL_ROOT_PASSWORD`, `JWT_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` and `CORS_ALLOWED_ORIGINS` using Compose's required-variable interpolation. It provides no production fallback values.
- The overlay explicitly keeps `JUDGE_ENABLED=false` until live runner isolation and independent approval gates pass. The existing base Compose file and its local-development defaults remain unchanged.
- The overlay does not redefine project name, ports, service identities or named volumes. Added a nine-check static validator and CI step.
- Docker Compose merge/config and live production startup were not run because Docker is unavailable; static contract validation passed 9/9.


## V88 production Compose network exposure hardening (2026-11-16)

- The production Compose overlay now clears inherited host-published ports for Redis, Kafka and the backend API using Compose `!reset` merge tags. Internal services remain reachable to the frontend/backend over the Compose network but are no longer published on host interfaces.
- The frontend is bound only to `127.0.0.1:3000:80`; a host-managed TLS reverse proxy must terminate HTTPS and forward to this loopback listener. Do not expose the frontend container's plain HTTP port directly to the public network. The overlay requires Docker Compose v2.24+ for `!reset` support.
- CI now renders the actual two-file production Compose merge with `docker compose ... config --format json` and validates that Redis, Kafka and backend have no host-published ports and the frontend has exactly the loopback mapping. CI supplies disposable test-only interpolation values. Existing base development Compose configuration remains separately validated and integration-tested.
- Local evidence: production overlay source contracts 9/9; production network policy contracts 9/9; rendered-model validator exercised against a fixture 13/13; CI workflow contracts 8/8 with 54 referenced Python scripts present; base, overlay and workflow YAML parsed successfully.
- Docker is unavailable in this local environment; the actual Compose merge/render is added to the Docker-enabled CI job and has not yet been observed passing. TLS reverse-proxy deployment, external firewall behavior and live network reachability remain release checks.
- No project/service/database identity, port in the development stack, named volume, schema/migration, runner enablement or content publication state was changed. Production overlay only resets host exposure for internal services and binds the frontend to loopback. All 540 learning records remain DRAFT / NOT_PUBLISHED; public runner and judge remain disabled.


## V89 production TLS reverse-proxy deployment guidance (2026-11-16)

- Added `docs/PRODUCTION_DEPLOYMENT_NETWORK.md` and `deploy/nginx/codivara.conf.example` for the host-managed TLS boundary required by V88. The example redirects HTTP to HTTPS, terminates TLS 1.2/1.3, forwards only to `127.0.0.1:3000`, and overwrites forwarded headers at the public trust boundary. Certificates and private keys remain external to the repository.
- Frontend Nginx now preserves the host proxy's public `X-Forwarded-Proto` value when forwarding API requests instead of replacing HTTPS with the container-facing HTTP scheme. Direct development access remains HTTP and does not gain a synthetic HTTPS assertion.
- Added `scripts/validate_production_tls_proxy_v89.py` and wired it into CI. This is static source-contract verification; host Nginx syntax, certificate validity, TLS handshake, external port scan, browser behavior and production Compose startup still require the target deployment environment.
- No application authentication, database schema, Compose identities, service ports, named volumes, runner enablement or content publication state changed. All 540 learning records remain DRAFT / NOT_PUBLISHED; public runner and judge remain disabled.

## V90 canonical host-header handling at TLS edge (2026-11-16)

- Host Nginx now pins the HTTP-to-HTTPS redirect target, upstream `Host` and `X-Forwarded-Host` to the configured `server_name`, rather than reflecting the inbound Host header. This reduces Host-header poisoning and redirect-manipulation risk for deployments where the site is the default virtual host.
- Expanded the TLS proxy static validator to require canonical host pinning. This is source-contract verification only; deployed virtual-host behavior and external host-header tests remain release checks.
- No application, database, Compose identity, service port, named volume, runner setting or learning publication state changed.

## V91 Session 1 implementation closure

The planned Session 1 implementation scope is closed at V91. The final consolidated evidence and the exact distinction between locally completed work and external release gates are recorded in [`SESSION_1_FINAL_STATUS_V91.md`](SESSION_1_FINAL_STATUS_V91.md). Do not treat implementation closure as production certification: Maven/JUnit, MySQL/Flyway, npm lockfile and frontend build, Docker production startup, browser E2E/accessibility, deployed TLS/network checks, live Kubernetes/gVisor/CNI isolation, and independent human approvals remain mandatory before production release. No additional feature churn is planned under Session 1.


## V92 CI enforcement of Session 1 source traceability and publication gates (2026-11-16)

- Added the existing V75 claim-to-source validator to the content-validation CI job. This ensures every hosted CI run checks all 180 reference topics, their 867 mapped claims, source IDs/sections, catalogue synchronization, and the DRAFT / NOT_PUBLISHED state of all 540 learning records.
- Extended the CI workflow contract validator to require this gate. Local evidence: V75 validator passed with 180/180 topics, 867 mapped claims, 524 topic-specific source entries, and 540/540 records DRAFT / NOT_PUBLISHED; CI workflow contracts passed 9/9 and found all 56 referenced Python scripts.
- This is local validator and workflow-wiring evidence only; a GitHub-hosted workflow run remains necessary to establish hosted CI success. It does not replace independent editorial/legal approval or authorize publication.
- No application code, database schema, migrations, runner/judge enablement, or publication state changed.
