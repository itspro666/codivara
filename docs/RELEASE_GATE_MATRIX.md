# Codivara release gate matrix

This document separates implemented project scope from evidence that can only be established in a fully provisioned build/deployment environment. Static checks, local fixtures and mocked Kubernetes tests are not substitutes for production deployment validation.

## Current hosted evidence and remaining gates (2026-11-18)

The historical V78–V88 notes below explain how the implementation evolved. For current release decisions, use `docs/RELEASE_ACCEPTANCE_PLAN_V93.md`; it supersedes any older "pending" statements in the historical notes.

Baseline commit: `24e0bf0445823d9b100177ae2dd94bb8df7ed84c`  
Hosted CI: [run #56](https://github.com/itspro666/codivara/actions/runs/44068135113), all five jobs successful.

| Workstream | Current verified implementation/evidence | Remaining acceptance work |
|---|---|---|
| 1. Language learning content and source traceability | V75 author-side mapping covers 15/15 tracks, 180/180 reference topics and 867 factual claims; 524 source entries and 434 unique URLs. All 540 reference/tutorial/interview records are still DRAFT / NOT_PUBLISHED. | 417 mapped source entries still need page-body verification; resolve flagged source access/version issues; claim-review tutorials and interviews separately; independent editorial and legal/licensing approval. |
| 2. DSA content and implementations | 36 topics, 36 lesson drafts, 72 exercise drafts, 36 interview drafts and 144 four-language implementation candidates. Run #56 executed 144/144 seeded programs successfully. | Independent teaching/example review; approved trusted-runner evidence for code-bearing learning material; all DSA records remain draft pending review. |
| 3. Judge testcase suites | Candidate suites have passed their recorded independent-oracle checks; judge contract/privacy gates and Docker API integration assertions passed. | Candidate testcase administrator review and approval; live isolated runner certification; keep `JUDGE_ENABLED=false` until both are accepted. |
| 4. Isolated execution infrastructure | Runner unit tests passed in hosted CI; 108 runner security/infrastructure checks passed. Readiness, restricted Pod, gVisor RuntimeClass, default-deny network and admitted-Pod mutation contracts are covered by automated tests/static validation. | Actual target Kubernetes/gVisor/CNI runtime tests, hostile workloads, network isolation, resource-exhaustion, tenant separation, image provenance and cleanup evidence. |
| 5. Backend, database and security | Java 21 Maven verification passed with 111 tests. Run #56 also built/started a fresh MySQL 8.4/Redis/Kafka Compose stack and passed JWT, authorization, account-isolation, publication and hidden-test privacy assertions. | Upgrade/rollback migration rehearsal, production database backup/restore, concurrency/load testing, production secret/network controls and deployment operations. CI fresh-stack success is not production certification. |
| 6. Frontend, browser and CI | Run #86 passed all five jobs on V97 commit `76f828e0`. Four WCAG A/AA scans reported zero violations; persisted dark-theme bootstrap passed under unchanged strict CSP; full learner journeys passed with zero console errors and zero uncaught exceptions. The dashboard screenshot and Playwright trace were retained/reviewed. One axe incomplete item remains per route; V98 now captures the underlying rule/node/check details to support human review. | V98 hosted verification and human review of the four incomplete axe items; manual keyboard, screen-reader, zoom/reflow and visual accessibility review; cross-browser acceptance. |
| 7. Production release and governance | Production Compose overlay, localhost-only frontend binding and TLS reverse-proxy example exist; CI validates the rendered network policy contract. `docs/GITHUB_RELEASE_GOVERNANCE.md` defines branch/tag rulesets, required checks, protected publishing environment and release controls. | Repository-admin actions remain OPEN: activate `main`/tag rulesets, configure the `codivara-release` environment and signer variables, enable security features, and complete live TLS/network/deployment verification. |
| 8. Backup, disaster recovery and monitoring | `docs/PRODUCTION_OPERATIONS_RUNBOOK.md` defines recovery objectives requiring owner approval, MySQL backup/restore controls, Redis/Kafka data classification, external monitoring, alerting, log controls and incident response. | All operational evidence remains OPEN until implemented and exercised in an isolated recovery environment; no live backup/restore or alert-delivery claim is made. |
| 9. Live runner security certification | `docs/LIVE_RUNNER_SECURITY_CERTIFICATION.md` defines target-cluster identity, admitted-Pod/runtime verification, effective CNI isolation, bounded hostile-workload tests, tenant isolation, resource limits, cleanup and fail-closed readiness evidence. | OPEN — requires an owner-authorized disposable Kubernetes/gVisor/CNI cluster, actual runtime tests, independent security review and administrator approval. Keep public runner disabled and `JUDGE_ENABLED=false`. |
| 10. Supply-chain and release integrity | `.github/workflows/supply-chain-security.yml` adds dependency review and Trivy configuration/four image scans; Dependabot covers GitHub Actions, Maven, npm, pip and Docker. The first `npm audit` detected three HIGH advisory groups in React Router/Vite; `frontend/package.json` was updated from 7.9.5/7.1.11 to 7.18.6/7.3.8. `.github/workflows/release-integrity.yml` builds backend/web images only for published signed releases, includes SBOM/provenance, signs and verifies immutable digests; `scripts/validate_release_integrity_contracts.py` guards the policy. | Rerun npm audit and all image scans after the patches. The first Trivy source-dependency scan hit Maven Central HTTP 429, so source scan now focuses on misconfiguration while built-image scans check package vulnerabilities. Dependency Review initially returned HTTP 403; job now includes `pull-requests: read`, but dependency-graph availability/permissions need confirmation. Frontend has no committed npm lockfile yet, so deterministic transitive dependency resolution remains OPEN. Repository administrator must activate required checks, tag protection, release-environment approval/signing variables, dependency graph and secret-scanning/push-protection settings. Do not publish runner images before live sandbox certification. |

### Current source-review evidence boundary

The 524 V75 source-entry statuses are: 59 prior-batch bodies opened, 39 exact-URL bodies opened, 4 official Swift source-repository bodies opened, 1 search-result content verification, 417 mapped but not body-verified, 3 partial body/access warnings and 1 cached-page version mismatch. A mapped URL/section is not proof that the linked page body supports every claim. V75 covers the 180 reference records only, not the 360 tutorial/interview records.

### Release rules

- All 540 learning records remain `DRAFT` and `NOT_PUBLISHED`; do not publish them based on automated checks alone.
- The public judge and runner remain disabled until actual cluster isolation evidence and accountable administrator approval are recorded.
- Do not merge into `main` until all seven required PR checks pass and repository branch protection is configured as specified in `docs/GITHUB_RELEASE_GOVERNANCE.md`.
- Session 1 implementation remains closed. Make only targeted fixes justified by release-acceptance failures; do not add speculative features.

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
