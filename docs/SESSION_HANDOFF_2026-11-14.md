# Codivara — cumulative engineering handoff

**Checkpoint baseline date:** 2026-11-14
**Cumulative continuation update:** 2026-11-15  
**Purpose:** Continue Codivara development in a new chat from this complete source tree. This is an internal development checkpoint, not the final user-testing release.

## Project baseline

This archive is the cumulative project derived from `Codivara-DSA-Learning-Platform-Update.zip`, retaining the Platform Stabilization (V10), initial DSA learning platform (V11), learner code-judge integration (V12), and the 36-topic DSA content expansion (V13). Continue from this project; do not fall back to the older `codivara-dsa-work` snapshot or the 15-language-only archive.

## Architecture and preservation constraints

- Modular monolith: Java 21 / Spring Boot 4.x backend; React + TypeScript + Vite frontend; MySQL 8.4, Redis, Kafka, Flyway, Docker Compose and Nginx.
- Preserve existing `com.backendatlas` Java package, `backend-atlas` Compose project name, `backend_atlas` database name, `atlas.quiz.completed` Kafka topic, service names, ports and named volumes.
- Preserve all existing language reference/tutorial/interview domains, question bank, quizzes, secure quiz sessions, bookmarks, learner progress/revision, analytics, Admin Studio and universal search.
- Keep DSA as a separate learning domain. Keep reference, tutorials and interview content as distinct domains.
- All generated learning resources are reviewable DRAFT content. No auto-publication. Exact-source review, technical validation and editorial review remain required.
- Never open, read, print, inspect or package `.env` or `.env.*` files. Keep them excluded from future archives and Docker contexts.
- Do not run `docker compose down -v`, reset databases, or alter existing volume identifiers.

## Cumulative work in this checkpoint

### Platform stabilization (V10)

- Authenticated requests derive current identity, enabled status and roles from MySQL, rather than trusting the role embedded in a JWT.
- Manual code observations are distinct (`MANUAL_ATTESTED`); code-bearing content publication requires trusted automated execution evidence.
- Nginx browser security headers and Docker build-context exclusions are present.
- Four-job CI pipeline covers content validation, backend, frontend and Docker integration.

### DSA learning (V11, V13 and V14)

- 8 DSA areas, 36 roadmap topics.
- 36 lesson drafts, 72 exercise drafts, 36 expanded interview-question guides, 24 language implementation examples (six topics × Python/Java/C++/JavaScript), 36 source-review candidates.
- All 36 lessons contain data-driven `STEP_TRACE` walkthroughs. These are illustrative, not measured benchmarks.
- Of 72 exercises, 70 are executable machine-I/O candidates with draft contracts/sample cases; the two algorithm-analysis exercises remain explanation-only.
- All teaching resources and implementation records remain DRAFT; source candidates remain PENDING review.
- V13 is additive and inserts 24 lessons, 48 exercises, 24 interview prompts and 24 source candidates. V14 is additive and seeds judge scaffolds for the 70 executable exercises; the two algorithm-analysis exercises are explanation-only. V13/V14/V15 have not been executed against a live MySQL database in this environment. V15 updates the 12 previously terse interview guides, only while their rows remain DRAFT.

### Learner code judge (V12 and V14)

- Administrator-only judge contract/testcase authoring and review, learner code editor, submission endpoint and account-scoped history.
- Python 3.12, Java 21, C++20 and Node.js 22 are supported by the API contract.
- Source text is forwarded to a separately deployed HTTPS runner and is not stored by Codivara; only its SHA-256 digest is stored.
- At least three approved cases including visible and hidden cases are required before a judge config can become READY.
- Hidden case details are withheld from learners; changes invalidate testcase/config approval.
- V14 adds draft-only configs/sample cases for 70 executable exercises; the two algorithm-analysis exercises remain explanation-only. A bounded admin JSON bulk-import endpoint supports atomic insertion of up to 50 testcases/256 KB, all DRAFT.
- External runner is not included and judge is disabled by default. Do not enable public submissions until a real sandbox service is independently built/deployed, threat-modeled and security/load tested.

### 2026-11-15 continuation work

- Expanded the 12 interview guides that previously contained only a short answer and follow-up prompts. Each now includes a topic-specific detailed discussion, assumptions/limitations, and a common misconception or practical interview angle. The other 24 guides already had detailed discussion content.
- Added additive Flyway V15 to update those 12 matching interview records in place only when both `status` and `editorial_status` remain DRAFT. V15 does not approve or publish content.
- Added `scripts/audit_dsa_content_quality.py` and wired it into CI. It checks 36 lessons, 72 exercises, 70 executable candidates, two explanation-only exercises, all 36 interview guides, and V15 draft-only safeguards.
- Fixed a portability defect in `scripts/verify_dsa_candidate_samples.py`: it used a hard-coded `/mnt/data/codivara_work` path. It now resolves the project root relative to its own file and runs from any checkout location.
- Local audit: 1,274 DSA content-structure checks passed. This is not source review or editorial approval; all resources remain DRAFT.

## Latest internal validation

See `docs/VERIFICATION.md` for complete detail. At this checkpoint:

- Learning-library inventory: 15 languages, 180 topics, 540 DRAFT Markdown records.
- Platform stabilization: 83 static contract checks passed.
- DSA platform: 147 static contract checks passed.
- DSA code judge: 84 static contract checks passed.
- DSA judge candidate coverage: 589 static policy checks passed; 70 executable candidates and two explanation-only exercises are correctly classified.
- 22/22 newly formalized executable exercise samples matched independent Python reference oracles.
- 24/24 DSA implementation examples passed isolated execution with exact stdout.
- 71 backend production/test Java files passed JDK syntax parsing (syntax only; dependency-aware compilation not run).
- 31 frontend TypeScript/TSX/JS/JSX files passed syntax transpilation.
- Python scripts compiled; key YAML configs parsed; V14 was checked for 140 additive insert statements and all 70 candidate slugs resolve to V11/V13 exercise seeds.

Not completed here: Maven/JUnit execution, semantic TypeScript typecheck, Vite production build, MySQL migration execution, Docker builds/integration, browser E2E, Redis/Kafka live checks, external runner validation and GitHub Actions execution. Do not present this checkpoint as production-ready.

## Recommended next development sequence

1. Continue the DSA authoring/quality phase: improve all 36 lesson drafts (explanations, examples, complexity caveats, edge cases), 72 exercises (complete statements, constraints, examples, edge cases and solution outlines) and 36 interview prompts. Use authoritative sources; record exact section/version and keep source statuses pending until actually reviewed.
2. Expand verified implementation coverage beyond the six initial topics. Do not label a program trusted-runner-verified from local execution alone.
3. Verify and complete the 70 judge candidate suites: each currently has only its source sample as a DRAFT case, so add independent boundary, edge and hidden cases and manually review the exact input/output contract before activation.
4. Design and implement the isolated external code runner as a separately deployable service. Evaluate language toolchains and sandbox design; prohibit unrestricted host execution, host networking, host filesystem mounts and exposed Docker sockets. Add tests for isolation boundaries, resource abuse, output flooding, fork bombs, network egress, process cleanup, tenant isolation and runner authentication.
5. Add robust backend integration/unit tests for all new DSA services and judge policy. Verify administrative authorization, account isolation, hidden testcase confidentiality, concurrency, quotas, runner errors and history integrity.
6. Finish frontend type-check/build, responsive/accessibility review and browser E2E coverage.
7. Run all Flyway migrations V1–V15 against a disposable MySQL 8.4 database first; then test upgrade behavior against a safe database copy. Preserve existing data.
8. Run Docker integration and the complete four-job CI pipeline. Fix all regressions before producing the eventual final user-testing archive.
9. Only at the end of the whole agreed feature scope provide the final full ZIP for the user's first Windows-side testing. Until then, any ZIP delivered at the end of a chat is a cumulative chat-session checkpoint for continuity, not a request to test.

## Key files

- `docs/DSA_LEARNING_PLATFORM.md` — DSA architecture, inventory, publication workflow and APIs.
- `docs/CODE_JUDGE_RUNNER_CONTRACT.md` — external-runner protocol and sandbox responsibilities.
- `docs/PLATFORM_STABILIZATION.md` — stabilization requirements.
- `docs/VERIFICATION.md` — dated verification history and test limitations.
- `scripts/validate_platform_stabilization.py` — stabilization source contracts.
- `scripts/validate_dsa_platform.py` — DSA structure/publication policy contracts.
- `scripts/validate_dsa_code_judge.py` — judge policy contracts.
- `scripts/validate_dsa_judge_candidate_coverage.py` and `scripts/verify_dsa_candidate_samples.py` — draft candidate inventory, import safeguards and sample-oracle checks.
- `scripts/verify_dsa_implementations.py` — isolated language execution checks.
- `backend/src/main/resources/db/migration/` — additive migrations through V15.
