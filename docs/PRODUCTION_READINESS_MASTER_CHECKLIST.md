# Codivara — Production Readiness Master Checklist

> **READ THIS FIRST before making any future Codivara changes.**
>
> This is the single operational source of truth for the remaining work required to make Codivara ready for a controlled launch and then a full production launch. Every future AI agent, developer or contributor must read this file before starting work, update it when work is completed, and continue from the first genuinely open item. Do not work aimlessly, recreate completed work, or add unrelated features.

**Last reviewed:** 2026-11-20  
**Repository:** `itspro666/codivara`  
**Working branch:** `feature/futuristic-learning-workspace`  
**Latest observed branch head:** `dd8f62feb06b395fd510e549e652a2f5972ff8d5`  
**Latest observed hosted workflow:** run #165, ID `44611768784`, on the head above, is the current verification after source-body review batch 8. Three jobs have started; isolated-runner validation is complete and the other jobs are still running. Run #162 / ID `44610795700` on the previous checklist commit passed all five jobs. Runs #163 and #164 are also running after the targeted CERT source URL updates; their four non-Docker jobs passed and Docker integration is underway. Re-check #165 before relying on this state: https://github.com/itspro666/codivara/actions/runs/44611768784

## 1. Release decision and scope

**Current decision: NOT PRODUCTION READY.**

Codivara has a substantial implemented application foundation. Production readiness is blocked primarily by external acceptance, real deployment and operational evidence, live code-runner security certification, and human content/accessibility approvals—not by a need to keep adding speculative features.

There are two release milestones:

1. **Core Learning Platform release:** launch only reviewed and approved learning content and verified non-code-execution learning workflows. Code execution and judge remain disabled.
2. **Full Coding Platform release:** enable Code Playground and DSA judge only after the dedicated Kubernetes/gVisor runner passes live security acceptance and the accountable administrator approves activation.

Do not treat the first milestone as permission to publish draft content. Do not treat a green CI run as production certification.

## 2. Status legend and update rules

Use these exact status markers in this file:

- `[x]` — completed, with verifiable evidence recorded in the Evidence / notes column.
- `[ ]` — open; work remains.
- `[BLOCKED]` — cannot proceed until a named external dependency, environment or accountable human approval is available.
- `[N/A]` — explicitly not applicable, with a reason.

Rules:
1. Mark an item `[x]` only after the actual acceptance criteria pass. A code change, mock, static validator or local-only test is not enough where live evidence is required.
2. Add the commit SHA, CI run/job, test report, deployment record, reviewer/approval record or other evidence next to every completed gate.
3. If a check fails, record the exact failure and fix only the underlying defect. Do not weaken security or acceptance tests to make a run green.
4. Before editing, fetch the latest branch head and the current file version. Preserve other contributors' work.
5. Do not rerun already-passed checks without a concrete reason. Run only affected verification after a targeted fix, then the required final release suite.
6. When this file is updated, commit the checklist update on the active approved working branch with a meaningful commit message.
7. Keep this file concise enough to operate, but detailed enough that a new agent can continue without reconstructing the whole project history.
8. Do not create duplicate roadmaps, trackers or competing release checklists. This file points to the detailed technical documents where needed.

## 3. Non-negotiable project and safety rules

Every future contributor must preserve these constraints:

- [ ] **Never inspect, read, print, upload, modify, copy or disclose any `.env` file.** Treat all `.env` files as strictly off-limits. Do not include them in archives or support bundles.
- [ ] Do not merge to `main`, push to `main`, approve/merge a PR, or open a PR unless the repository owner explicitly authorizes that action.
- [ ] Do not enable the public code runner or judge until the live runner security gates and administrator approval are complete.
- [ ] Keep all unapproved educational content and judge testcase candidates unpublished.
- [ ] Preserve account authentication and account-scoped data isolation. DSA practice and coding features require registration/login; do not weaken protected routes or API authorization.
- [ ] Preserve hidden testcase privacy, source-code privacy, fail-closed runner behavior, quotas and existing security boundaries.
- [ ] Never claim tests, deployments, security reviews, approvals or backups passed unless actual evidence exists.
- [ ] Do not make speculative feature additions while release acceptance is open. Fix defects found by the gates below; separately scope any genuinely new product feature.
- [ ] Preserve user data and database volumes. Never run destructive volume/database commands as a convenience.
- [ ] Do not expose secrets, tokens, credentials, private user data or sensitive runtime contents in commits, logs, artifacts or responses.

These are standing requirements, not work items to be “completed” or removed.

## 4. Implemented foundation — do not rebuild without evidence of a defect

The following areas already exist in the repository. Future agents should inspect and extend them rather than creating parallel implementations:

- React + TypeScript + Vite frontend and Java 21 / Spring Boot backend.
- MySQL 8.4 with additive Flyway migrations; Redis caching; Kafka quiz-completion event integration.
- Authentication, JWT, USER/ADMIN authorization and account-scoped learning records.
- Existing question bank, quizzes, bookmarks, revision, progress, analytics and admin workflows.
- 15 language tracks and 180 language-reference topic entries.
- Separate Programming Language Reference, Practical Tutorials and Interview Preparation domains.
- Content source-traceability metadata and admin review/publication workflow.
- DSA catalogue, 8 areas, 36 topic drafts, 72 exercise drafts, interview guides and multi-language implementation candidates.
- DSA problem explorer with search, category/difficulty/state filters and account-specific solved/attempted progress.
- DSA judge integration, hidden-test privacy protections, submission history, hints and guided-solution workflow.
- Authenticated Code Playground using an external runner adapter; source/stdin are not intended to be persisted by the application.
- Separate runner control/agent implementation and Kubernetes/gVisor manifests.
- Study plan, personalized recommendations, project workspace and interview journal.
- Production Compose overlay, Nginx TLS reverse-proxy example and security/CI validators.
- Browser-based Chromium journey and automated axe accessibility checks.

**Do not mistake “implemented” for “production accepted.”** The following sections define the remaining acceptance work.

## 5. P0 — CI, browser and integration acceptance

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Re-check latest hosted workflow on the current branch head. Confirm all five required jobs completed successfully. | Run #162 / ID `44610795700` on `e5f9fd7a0fc6bf2baef109db883ad76657f09fb3` passed all five jobs. Targeted source-link correction commits `a125ead756d2cab623a032e8d4146360159f7b4e` and `49315221edb541ee8f6fddf99865f878817e6f69` each triggered runs #163/#164; four jobs passed in each and Docker integration was in progress. Current run #165 / ID `44611768784` tests latest summary commit `dd8f62feb06b395fd510e549e652a2f5972ff8d5`; three jobs are still running, with isolated-runner validation passed. Keep open until all five jobs pass. |
| [x] | Review Docker integration/security smoke-test logs and confirm authentication, authorization, account isolation, publication gates, DSA API boundaries, hidden-test privacy and runner fail-closed assertions all pass. | Full integration/security suite passed in run #146 / ID `44607929165`, Docker job `135856911491`: registration/identity, JWT-role tampering, USER/ADMIN role enforcement, disabled accounts, draft/publication gates, protected DSA APIs, account isolation, hidden-test privacy and runner fail-closed response all passed. Earlier detailed per-assertion log is retained in run #130 / job `135138763321`. |
| [x] | Review Playwright browser journey, screenshots, trace and axe report. Confirm registration/login deep-link return, protected routes, DSA navigation, USER/admin separation, logout/login, mobile navigation and persisted theme behavior. | Browser journey passed on run #145 / ID `44607168108`: protected-route redirect, registration returning to original `/study-plan`, DSA navigation/slash-key search, USER redirect from admin, logout/login deep-link return and labelled mobile navigation. Browser artifact `14570208484` was inspected: study-plan screenshot and accessibility report show the intended desktop layout and zero axe violations on all four routes. Run #146 repeated the same browser journey successfully. |
| [x] | Confirm zero uncaught browser-console errors and no CSP errors on all tested routes. | Run #145 / ID `44607168108`: same-origin theme bootstrap reported 0 console errors; browser journey reported 0 browser-console errors and 0 uncaught JavaScript errors. Run #146 repeated the browser journey with the same zero-error result. |
| [x] | Manually evaluate every axe `incomplete` item and record the result. | Reviewed the detailed axe report artifact from run #147 / ID `44608469068` (`14571153291`). All four scanned routes have zero definite axe violations; the single `color-contrast` incomplete rule per route is explicitly due to axe being unable to resolve CSS gradient backgrounds, with 107 route/node occurrences grouped by shared CSS declarations. Manual worst-case luminance calculations for the affected style groups: auth logo accent 4.59:1 (bold 19px, 3:1 threshold); auth kicker 4.79:1; auth title/body 5.36:1; benefit/footer small text 4.83:1; auth form labels/description/switch 5.31:1; sign-in link 4.82:1; secure icon 4.21:1 (non-text 3:1); primary buttons 5.54:1; sidebar brand accent 5.17:1, brand small 5.24:1, section labels 5.45:1, navigation links 8.09:1, workspace text 6.06:1 or better; DSA hero white text 4.90:1 and dark-glass node labels 10.34:1. The one-character avatar `C` initially failed the 4.5:1 threshold at 3.82:1; CSS was corrected from `#473c99` to `#382d7e`, giving a 4.91:1 minimum. Run #147 passed all five CI jobs after that correction and reported zero definite violations on all four routes. |
| [x] | If a defect is found, make a targeted correction on the working branch, run affected checks, then obtain one successful complete hosted run. | Gradient-backed auth/DSA text and primary-button contrast were corrected in `1909cfea3721099cf3a06f2232b7ffe264c1632e`; run #145 / ID `44607168108` passed all five jobs. The compact account avatar initial was corrected to `#382d7e` in `595043dd2a2dfee0444be2c80d0f9bf96d8acfb3`; run #147 / ID `44608469068` passed all five jobs and confirmed zero definite axe violations on all four routes. No CSP, authorization or accessibility assertions were weakened. |

Required CI jobs (verify their exact names in GitHub Actions):
- Content structure and publication policy
- Backend Java 21 Maven verification
- Frontend TypeScript and production build
- Isolated runner protocol, toolchain and infrastructure validation
- Docker integration and security smoke tests (includes browser/accessibility acceptance)

## 6. P0 — Production environment, deployment and network security

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Provision a production or production-like host and record ownership, OS/runtime versions, region and recovery access. | External operator/environment task. |
| [ ] | Select and configure production DNS; verify records from outside the host. | Record domain and DNS verification evidence without exposing credentials. |
| [ ] | Configure operator-managed TLS certificates and Nginx/reverse proxy. Verify certificate chain, expiry/renewal, HTTPS redirect and secure forwarded headers. | Use `deploy/nginx/codivara.conf.example` as a starting point; validate actual deployed configuration. |
| [ ] | Render and validate the merged production Compose configuration with the deployment's actual Compose version. | `docker-compose.production.yml` documents Compose v2.24.4+ merge-tag requirement. |
| [ ] | Verify only intended public ports (normally 80/443) are externally reachable. Frontend upstream remains loopback-only; backend, MySQL, Redis and Kafka are not publicly exposed. | Perform an external port scan and retain report. |
| [ ] | Deploy immutable application image versions and record image digests and release commit. | Do not deploy floating/unreviewed image tags. |
| [ ] | Start the production stack and verify service health, application startup, Flyway migration results, authentication and protected API behavior over HTTPS. | Record deployment ID, commit, image digests and health evidence. |
| [ ] | Verify CSP, HSTS and other security headers in the deployed environment. | Do not weaken CSP to bypass browser failures. |
| [ ] | Verify CORS allows only the intended production frontend origins. | Production HTTPS-origin guard must remain enabled. |
| [ ] | Verify production startup guard rejects missing/weak secrets and unsafe configuration. | No development defaults in production. |
| [ ] | Conduct external vulnerability/dependency/container-image review and remediate release-blocking findings. | Retain scan reports and dispositions. |

Relevant references: `docker-compose.yml`, `docker-compose.production.yml`, `deploy/nginx/codivara.conf.example`, `docs/PRODUCTION_DEPLOYMENT_NETWORK.md`, `docs/RELEASE_ACCEPTANCE_PLAN_V93.md`.

## 7. P0 — Database durability and recovery

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Run clean-install Flyway migration rehearsal against the production MySQL version. | Capture migration output and schema verification. |
| [ ] | Run upgrade-path migration rehearsal from a representative existing database snapshot. | Historical migrations must not be edited to repair an upgrade. |
| [ ] | Verify backup schedule, encryption, retention, access control and off-host/independent storage. | Record policy and successful backup ID. |
| [ ] | Perform a restore into an isolated environment and verify schema, users, learning progress and key application workflows. | A backup without a successful restore test is not accepted. |
| [ ] | Document recovery point objective (RPO), recovery time objective (RTO), restore owner and incident procedure. | Obtain operational sign-off. |
| [ ] | Test database connection loss, restart/recovery and application behavior. | No data corruption or silent loss. |

## 8. P0 — Live Code Playground / DSA judge runner certification

**This entire section is a hard gate for Full Coding Platform release. Keep `JUDGE_ENABLED=false` until every required item is complete and the accountable administrator has approved activation.**

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Provision a dedicated Kubernetes cluster or dedicated worker pool for untrusted learner code. | No production cluster certification currently recorded. |
| [ ] | Install gVisor `runsc` on every eligible worker and verify the Kubernetes RuntimeClass named `gvisor` uses that handler. | A manifest or mocked test is insufficient. |
| [ ] | Pin control and agent images by immutable SHA-256 digest; verify image provenance/signatures and toolchain versions. | Replace intentional placeholders in deployment manifests. |
| [ ] | Configure restricted Pod Security Admission, narrow RBAC, namespace separation and resource quotas. | Verify actual admitted Pod specifications. |
| [ ] | Configure execution namespace default-deny ingress/egress policy and prove no additional policy or CNI route reopens network access. | Test actual CNI enforcement. |
| [ ] | Configure etcd encryption at rest for Secrets and audit policy that does not log Secret bodies. | Retain cluster configuration evidence. |
| [ ] | Configure runner authentication token through an external secret manager; verify minimum entropy, rotation and no token exposure to execution Pods/browser. | Never commit or print the token. |
| [ ] | Configure private control-plane ingress/egress restrictions, TLS and backend allow-list. | Resolve all manifest placeholders before deployment. |
| [ ] | Run hostile workload suite: prohibited syscalls, privilege escalation, filesystem/host access, metadata access, service-account token access, network/DNS egress and cross-tenant attempts. | Independent security review required. |
| [ ] | Test CPU, memory, process-count, wall-clock, output-size, queue and concurrency exhaustion. | Confirm hard limits and graceful failure. |
| [ ] | Verify each testcase runs in a distinct disposable Job/Pod and hidden inputs/expected outputs never reach learner responses or logs. | Retain test evidence. |
| [ ] | Verify cleanup after success, compile failure, timeout, cancellation, controller restart and stranded/suspended Job. | Confirm Jobs, Pods and per-case Secrets are removed. |
| [ ] | Verify readiness fails closed when RuntimeClass, policy, quota, namespace or required security controls are missing or mutated. | Test against the actual cluster. |
| [ ] | Perform load and soak tests with concurrency, queue and cleanup monitoring. | Record limits and observed results. |
| [ ] | Obtain independent runner security sign-off and accountable administrator approval. | Required before activation. |
| [ ] | Only after all above: enable runner/judge in a controlled staged rollout and verify monitoring/rollback. | Record explicit approval and change commit. |

Detailed technical contract and deployment instructions: `runner/README.md`, `docs/CODE_JUDGE_RUNNER_CONTRACT.md`, `docs/CODE_PLAYGROUND_SECURITY.md`, `docs/RELEASE_ACCEPTANCE_PLAN_V93.md`.

## 9. P1 — Educational content, source verification and publication

**Current state:** 15 language tracks, 180 reference topics, 180 tutorial records and 180 interview records (540 total) exist as drafts. DSA content also remains draft. None may be bulk-published based only on automated validation.

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Verify the actual page body for each of the 417 mapped-but-not-body-verified language-reference source entries. Confirm the cited section supports the specific claim. | V75 baseline: 417 pending. Incremental body-review batches 1–8 now cover 80 entries across Python, JavaScript/Node.js, Java and C; **337 entries remain**. Batch 5 covers 10 JavaScript entries, Batch 6 covers 3 Node.js + 7 Java entries, Batch 7 adds 10 Java entries, and Batch 8 adds 8 Java + 2 C entries. The old MEM31-C wiki URL timed out; its canonical SEI CERT C page was opened and the link corrected in `content/source-catalogue.json` and the C topic reference (commits `a125ead...` and `4931522...`). Java material is scoped to SE/JLS/JVMS 21; Node `latest-v22.x` pages served v22.23.5. See `docs/SESSION_1_CLAIM_TO_SOURCE_REVIEW_SUMMARY_V75.md`. |
| [ ] | Resolve the three partial-access warnings and one cached-version mismatch. | Python collection tutorial section-label drift was corrected in source-map batch 4 (§5.4 Sets, §5.5 Dictionaries and §5.6 Looping Techniques). The three partial-access warnings and one cached-version mismatch remain outstanding; the Python readability recommendation still needs an authoritative style-guide source. See the incremental V75 summary. |
| [ ] | Re-check redirects, availability, edition/version/platform scope and source section for all reference citations. | A URL/section mapping alone is not proof of claim support. |
| [ ] | Complete independent claim-level technical review for all 180 language-reference records. | V75 maps 867 claims but is author-side mapping, not independent approval. |
| [ ] | Complete separate claim-level review for all 180 tutorial records. | No equivalent completed review is claimed. |
| [ ] | Complete separate claim-level review for all 180 interview-preparation records. | No equivalent completed review is claimed. |
| [ ] | Complete independent editorial/teaching-quality review of all content intended for release. | Reviewer, date, disposition and unresolved issues recorded. |
| [ ] | Complete source-specific copyright, licensing and legal review. | Preliminary source-family triage is not legal clearance. |
| [ ] | Verify all code-bearing examples using approved toolchains and trusted execution evidence. | Fixture execution alone is not human/editorial approval. |
| [ ] | Review DSA lessons, 72 exercises, interview guides and 144 implementation candidates for technical correctness and teaching quality. | Keep DSA records unpublished until approved. |
| [ ] | Review candidate judge suites/testcases and approve only after runner certification. | Candidate oracle tests are not administrator approval. |
| [ ] | Obtain accountable administrator approval and publish only individually approved records. | Preserve audit trail and draft status for all unapproved records. |

References: `docs/LEARNING_LIBRARY_STATUS.md`, `docs/SESSION_1_LEARNING_CONTENT_AUDIT.md`, `docs/SESSION_1_CLAIM_TO_SOURCE_REVIEW_SUMMARY_V75.md`, `docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md`, `docs/PRIMARY_LANGUAGE_SOURCES.md`, `docs/DSA_LEARNING_PLATFORM.md`.

## 10. P1 — Accessibility and real-user acceptance

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Complete manual keyboard-only review of login, registration, dashboard, search, language workspace, tutorials, DSA, playground (when enabled), admin and mobile navigation. | Record issues and outcomes. |
| [ ] | Complete screen-reader review of key learner and administrator journeys. | Record assistive technology/browser combination. |
| [ ] | Verify zoom/reflow, text resizing, focus visibility, reduced motion and responsive layouts. | Test mobile, tablet and desktop. |
| [ ] | Manually review all automated axe incomplete items and any minor/moderate findings. | Attach report or reference CI artifact. |
| [ ] | Complete cross-browser testing on supported browsers. | Define and record supported browser matrix. |
| [ ] | Conduct end-to-end learner acceptance: registration, login, learning, quiz, saved progress, DSA browse/practice and return visit. | Use test accounts; verify persistence and account isolation. |
| [ ] | Conduct end-to-end administrator acceptance: review sources, editorial evidence, draft approval and controlled publication. | No unapproved content should become public. |
| [ ] | Complete responsive visual review and fix release-blocking usability defects. | Do not add unrelated redesign work. |

## 11. P1 — Production operations and observability

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Configure application, database, cache, Kafka, host and runner monitoring. | Dashboards and health checks verified. |
| [ ] | Configure actionable alerts for availability, error rate, latency, database capacity, queue saturation, disk and runner failures. | Test alert delivery. |
| [ ] | Establish centralized logs, retention and access controls; ensure secrets, passwords, tokens, hidden tests and submitted source are not leaked. | Verify redaction and retention. |
| [ ] | Document incident response, escalation, security incident handling and on-call ownership. | Operational sign-off. |
| [ ] | Document deploy, rollback, migration and recovery procedures. | Rehearse rollback in staging. |
| [ ] | Configure dependency and image update cadence and vulnerability response ownership. | Record policy and first review date. |
| [ ] | Verify capacity/load behavior for expected launch traffic and define scaling thresholds. | Retain test results and capacity assumptions. |

## 12. P1 — GitHub release governance

| Status | Requirement / acceptance criteria | Evidence / notes |
|---|---|---|
| [ ] | Configure `main` branch protection/ruleset to require pull requests and prevent direct/force pushes. | GitHub repository setting; verify after saving. |
| [ ] | Require all five named CI jobs as status checks before merge. | Verify exact check names from successful workflow run. |
| [ ] | Require branch to be up to date and conversations resolved. | Repository setting verified. |
| [ ] | Apply rules to administrators where supported by repository policy. | Record exception only if intentionally approved. |
| [ ] | Keep release branch separate from `main` until explicit owner authorization and release approval. | No merge is authorized by this checklist. |
| [ ] | Obtain separate accountable human approvals for editorial, legal, infrastructure/security and production release decisions. | Do not substitute a CI pass for human approval. |

## 13. Release exit criteria

### Core Learning Platform release may be considered only when:

- [ ] Latest required CI run is green, including Docker/browser acceptance.
- [ ] Production environment, TLS, firewall and external network boundary are verified.
- [ ] Production secrets/startup configuration are verified.
- [ ] Database migrations, backup and restore are rehearsed successfully.
- [ ] Manual accessibility and real-user acceptance are signed off.
- [ ] Monitoring, alerting, incident response and rollback are operational.
- [ ] Every learning record made public has passed its required technical, source, editorial and legal review and has explicit administrator approval.
- [ ] GitHub release governance is configured and the owner explicitly authorizes release.

### Full Coding Platform release additionally requires:

- [ ] Every runner certification item in Section 8 is complete.
- [ ] Independent security sign-off is recorded.
- [ ] Administrator explicitly approves judge activation.
- [ ] Controlled staged rollout, monitoring and rollback are verified.

**Until these criteria are met, the release decision remains NOT READY.**

## 14. How the next AI/developer must continue

At the start of every future Codivara work session:

1. Read this file first.
2. Fetch the latest working branch head and inspect the latest CI run.
3. Identify the first open item whose dependencies are satisfied.
4. Check whether that item has already been completed elsewhere; do not repeat it.
5. If it needs an external environment or human approval, mark it `[BLOCKED]` and state exactly what is needed. Move to another independent open task only when doing so does not bypass a gate.
6. Work in a finite batch with a clear acceptance test.
7. Preserve all security, account isolation, publication and no-`.env` rules.
8. Update this file with status, evidence, date and commit/run references.
9. Report what changed, what passed, what remains open and the next exact task.

**Do not:**
- restart completed feature work;
- invent new features to appear productive;
- repeatedly rerun already-passed checks;
- create another competing roadmap/checklist;
- publish drafts to make the product look complete;
- enable the runner to bypass missing security evidence;
- merge to `main` or open/merge a PR without explicit authorization.

## 15. Authoritative detailed references

Use this master checklist for task selection and status. Use these files for technical detail:

- `docs/RELEASE_ACCEPTANCE_PLAN_V93.md` — release acceptance plan and external gates.
- `docs/RELEASE_GATE_MATRIX.md` — release gate matrix and verification commands.
- `docs/SESSION_1_FINAL_STATUS_V91.md` — implementation closure and historical verification boundary.
- `docs/ARCHITECTURE.md` — application architecture.
- `docs/API_REFERENCE.md` — API contracts.
- `docs/PRODUCTION_DEPLOYMENT_NETWORK.md` — production network and deployment.
- `docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md` — content research/verification.
- `docs/LEARNING_LIBRARY_STATUS.md` — learning content inventory/status.
- `docs/DSA_LEARNING_PLATFORM.md` — DSA platform.
- `docs/CODE_JUDGE_RUNNER_CONTRACT.md` and `runner/README.md` — runner protocol and live deployment/security.
- `docs/CODE_PLAYGROUND_SECURITY.md` — playground execution boundary.

---

**Owner instruction:** Future work must be driven by this checklist and its evidence. When a requirement is genuinely completed, mark it complete here so the next person or AI can immediately see what is done and exactly where to continue.
