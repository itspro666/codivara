# Codivara

**The Universe of Programming Knowledge.**  
*Learn. Practice. Build. Master.*

Codivara is an expandable developer-learning platform. Its existing interview-preparation workspace remains available, while the learning architecture adds a source-led catalogue for 15 programming languages and keeps three educational content domains independent: Programming Language Reference, Practical Tutorials, and Interview Preparation.

## Current Session 1 learning-content and release status (V75/V98 browser acceptance)

The current author-side claim-to-source review maps all **867 factual claims across 180/180 language-reference topics and 15/15 tracks** to 524 topic-specific source entries and 434 unique URLs. This review covers the 180 reference records only; it does not claim equivalent claim-level review for the separate tutorial and interview records, independent editorial approval, or legal clearance. Of the 524 source entries, 417 are mapped to a URL and section but have not had their page bodies verified. Partial-access and cached-version findings are explicitly recorded. See `docs/SESSION_1_CLAIM_TO_SOURCE_REVIEW_SUMMARY_V75.md` and `docs/SESSION_1_CLAIM_TO_SOURCE_REVIEW_V75.md`.

All **540 learning records remain DRAFT / NOT_PUBLISHED**. No language-reference, tutorial, interview or DSA content is automatically published. Judge testcase candidates remain unapproved and the public judge stays disabled until trusted-runner isolation and administrator approval are independently verified.

The latest cumulative implementation baseline is `ci/fix-first-run-failures` at `24e0bf0445823d9b100177ae2dd94bb8df7ed84c`. The release branch adds real Chromium browser journeys and automated WCAG A/AA checks. Run #80 found one critical ARIA issue and 57 serious contrast findings. V95 corrected both; V96 aligned the keyboard test with the accessible search combobox. Run #84 passed the five CI jobs but trace review exposed four CSP console errors caused by inline theme initialization. V97 moved theme initialization to a same-origin external asset. Run #86 on commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c` then passed all five jobs. Its report shows zero axe violations on login, registration, dashboard and DSA; the persisted dark-theme test passed with zero console errors, and all learner journeys completed with zero uncaught JavaScript errors. Each route has one axe incomplete result that still requires human evaluation. V98 adds the incomplete rule/node/check explanations to the report artifact so that review can be performed from evidence rather than counts alone; hosted V98 verification is pending.

**Release status: NOT READY.** Browser/manual accessibility review, real production deployment/TLS/network verification, live Kubernetes/gVisor/CNI hostile-workload isolation, outstanding source-body review, independent editorial/licensing/legal review, and administrator content/judge approval remain outstanding. See `docs/RELEASE_ACCEPTANCE_PLAN_V93.md` for the authoritative acceptance ledger. Session 1 feature implementation remains closed; do not add speculative features or publish content to bypass these gates.

## Current foundation

- Java 21 + Spring Boot 4 modular backend.
- React + TypeScript + Vite frontend.
- MySQL 8.4 with additive Flyway migrations.
- Spring Security + JWT and existing USER/ADMIN roles.
- Redis caching and Kafka quiz-completion events.
- Existing question bank, quizzes, bookmarks, revision, progress and analytics remain in place.
- A 15-language curriculum catalogue with 180 language-specific topic entries.
- Three independent content domains: Programming Language Reference, Practical Tutorials and Interview Preparation.
- First-pass DRAFT content coverage for all 180 topic entries in all three domains (540 records), with source records and cross-content relationships.
- Source traceability, exact-source review, editorial-review and code-execution evidence metadata.
- An admin draft queue with source review, editorial review, code-evidence and publication gates.
- Database-backed JWT authorization: current account identity, enabled state and role are checked on every authenticated request.
- Browser security headers, Docker build-context secret exclusions and four-job CI validation.
- Manual code observations are labelled `MANUAL_ATTESTED`; code-bearing content requires passing evidence from a trusted runner before publication.
- A first DSA learning domain is integrated: 8 areas, 36 topic outlines, 36 lesson drafts, 72 exercise drafts, 36 expanded interview guides and 144 implementation candidates (four languages across all 36 topics). Detailed resources remain DRAFT until exact-source and editorial review; code samples additionally require trusted-runner evidence.

**Content integrity rule:** all 540 educational records are DRAFT and none is public. Python, Dart, C++, Kotlin, PHP, Ruby and Swift now have substantive first-draft content for all 12 topics in each track; this is not a claim that all lessons across the library are complete, source-approved or independently reviewed. All 15 tracks have first-draft coverage for 12 topics each; all code-bearing content requires qualifying evidence before publication. See `docs/LEARNING_LIBRARY_STATUS.md` and `docs/SESSION_1_LEARNING_CONTENT_AUDIT.md`.

## Run locally with Docker Compose

Install Docker Desktop and wait until its engine is running. Java, Maven, Node.js, MySQL, Redis and Kafka do not need to be installed separately for the containerized setup.

From the project root, run the helper for your operating system:

- macOS / Linux: `./start-codivara.sh`
- Windows: double-click `start-codivara.bat`

Or start directly:

```bash
docker compose up -d --build
docker compose ps
```

Open the frontend at **http://localhost:3000**. The backend health endpoint is **http://localhost:8085/actuator/health**.

The first build needs internet access to download container images and application dependencies.

## Run the frontend locally (Vite development server)

Use this workflow when you want to run the React frontend directly from your Windows checkout instead of the Docker frontend container.

1. Make sure the Codivara backend and its required services are already running and reachable at **http://localhost:8085**. Check the backend health endpoint at **http://localhost:8085/actuator/health**; it should report `UP`.
2. Open PowerShell in the repository's `frontend` directory:
   ```powershell
   cd D:\\codivar-github\\frontend
   ```
   Adjust the path if your checkout is stored elsewhere.
3. Start Vite on the documented development port:
   ```powershell
   npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
   ```
4. Open **http://localhost:5173** in the browser. Use `localhost` (not `127.0.0.1`) so the browser origin matches the default local backend CORS allowlist.
5. Keep the PowerShell terminal open while developing. Press **Ctrl+C** in that terminal to stop Vite.

The Vite proxy in `frontend/vite.config.ts` forwards `/api/*` requests to **http://localhost:8085**. Port **5173** is the frontend development server; port **8085** is the backend API. Port **8080 is not the Codivara API port** on this workstation and may belong to another local project.

If Vite reports that port 5173 is already in use, identify the listener before stopping anything:
```powershell
Get-NetTCPConnection -LocalPort 5173 -State Listen |
  Select-Object LocalAddress, LocalPort, OwningProcess
Get-CimInstance Win32_Process -Filter "ProcessId = <PID>" |
  Select-Object ProcessId, Name, CommandLine
```
Replace `<PID>` with the reported process ID. Stop it only after confirming that its command line belongs to this Codivara Vite checkout:
```powershell
Stop-Process -Id <PID>
```
Do not terminate unrelated Node.js processes or Docker containers. If the backend is not already running, follow the Docker Compose setup above only after checking the existing Docker projects and volumes; do not start a second Compose stack against an existing data volume.

## Existing administrator account

The local administrator is created only when the configured email does not already exist:

- Default local email: `admin@backendatlas.local`
- Default local password: `ChangeMe#2026`

Change development defaults before using the application with personal or public data. To configure the first administrator before initial startup, set `ADMIN_EMAIL`, `ADMIN_PASSWORD` and a strong `JWT_SECRET` in the shell environment before running Compose. Changing these variables does not reset an existing administrator account. Never share credentials or commit secrets.

## Codivara learning areas

- **Languages:** 15 language curricula organized by Beginner, Intermediate, Advanced and Expert levels.
- **Language Reference:** durable, concept-focused explanations of syntax, semantics, runtime behavior and language-specific rules.
- **Tutorials:** separate practical, step-by-step lessons and exercises.
- **Interview Preparation:** separate topic-wise interview questions, detailed answers and follow-ups.
- **Existing Question Bank and Practice:** the original interview question, quiz, revision and analytics workflows remain available.

The 15 initial language tracks are Python, JavaScript, Java, C, C++, C#, TypeScript, PHP, Go, Rust, Kotlin, Swift, Ruby, Dart and SQL.

## Content sourcing and publication policy

- Use official language documentation or an authoritative standards/reference source as the technical basis.
- Write original explanations; do not reproduce documentation wholesale.
- Identify language versions and database dialects where behavior differs.
- Include source attribution on each content record.
- Verify code examples and expected output using the stated compiler/runtime before marking code VERIFIED.
- Keep reference articles, tutorials and interview questions in separate records and workflows.
- Never publish unverified, copied, placeholder or unrelated content.

For C and C++, distinguish committee drafts from published ISO standards. For SQL, distinguish standard SQL from MySQL, PostgreSQL, SQL Server, SQLite and Oracle dialect behavior. See [`docs/PRIMARY_LANGUAGE_SOURCES.md`](docs/PRIMARY_LANGUAGE_SOURCES.md), [`docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md`](docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md), [`docs/LEARNING_LIBRARY_STATUS.md`](docs/LEARNING_LIBRARY_STATUS.md) and [`docs/RELEASE_NOTES_CODIVARA.md`](docs/RELEASE_NOTES_CODIVARA.md).

## Database and migration safety

The learning-platform schema was introduced with Flyway migrations V5–V9. Stabilization adds V10 for code-evidence provenance. DSA adds V11 for its separate learning domain, V12 for its reviewed external-runner submission adapter, V13–V15 for curriculum/interview drafts, V16–V22 for judge suites and implementation coverage, V23–V25 for lesson-depth updates, V26 for additional visible DRAFT samples, V27–V31 for problem-specific exercise solution expansions, V32 for hidden DRAFT regression cases, and V33 for account-scoped Code Playground rate-limit counters. Migrations remain additive; historical migrations are not edited. The V32 runner update also adds a dedicated Kubernetes stale-Job cleanup CronJob. V34 strengthens the isolated runner deployment preflight without adding a database migration. V35–V36 add account-scoped project and interview-journal storage. Flyway V37 is the first source-specific Python learning-content revision; it is draft-only and requires live MySQL/Flyway verification before use. The Compose project name and existing named volume identifiers are deliberately retained as `backend-atlas` / `atlas-*` so an update does not silently create a second empty database volume. **Do not run `docker compose down -v`** unless you intentionally want to delete persisted local data.

## Ports

| Service | Host port |
|---|---:|
| Frontend | 3000 |
| Backend API | 8085 |
| Redis | 6381 |
| Kafka | 9094 |
| MySQL | Internal Docker network only |

The matching stop helpers are `./stop-codivara.sh` on macOS/Linux and `stop-codivara.bat` on Windows. Both run `docker compose down` and preserve named volumes. Logs: `./logs-codivara.sh` or `view-codivara-logs.bat`.

The app is configured for local development. Do not expose it directly to the public internet without TLS, strong secrets, network restrictions, backups and a reviewed production configuration.

## Important implementation status

This release establishes the brand, 15-language curriculum catalogue, separate content-domain schema, public read APIs and an admin draft/publication workflow. All 540 reference, tutorial and interview records now have topic-oriented first drafts; they remain DRAFT and are not certified as deep, complete or independently reviewed lessons. Detailed content must be reconciled with exact sources, technically reviewed, code-verified on a trusted runner and approved before publication. The learner code-submission workspace and standalone Code Playground both use the same trusted-runner adapter. The external sandbox service is not bundled and remains disabled by default until independently deployed and security-verified. Runner `/readyz` now verifies Restricted Pod Security Admission labels, a `gvisor` RuntimeClass whose handler is `runsc`, the named execution quota and that the dedicated execution namespace contains exactly one default-deny NetworkPolicy (because NetworkPolicies are additive, an extra policy could re-open traffic); the execution path repeats the preflight before admitting work. The Code Playground does not run code inside the Spring API process and does not persist submitted source or stdin. All 36 DSA roadmap topics now have lesson drafts, two exercise drafts and an interview prompt, plus an interactive trace for each expanded lesson. All remain DRAFT pending exact-source, technical and editorial review; 144 DSA code implementation candidates now cover all 36 topics; these remain DRAFT and need human review and trusted-runner evidence before publication. See `docs/DSA_LEARNING_PLATFORM.md`.


## Platform security and CI stabilization

- JWT signatures and `iat` / `exp` claims are validated; access-token lifetime is capped at 24 hours.
- JWT `sub` and `uid` must match the current MySQL account. The role claim is not an authorization source: the current database role is used for each request, and disabled accounts are rejected.
- The frontend Nginx layer sets CSP, clickjacking, MIME-sniffing, referrer, permissions and same-origin resource-policy headers. Inline styles are allowed for the existing React progress/chart components; scripts remain same-origin only.
- Backend and frontend Docker build contexts exclude `.env`, `.env.*`, credential directories and common private-key files.
- GitHub Actions has separate content validation, Java 21 Maven verification, frontend type-check/build and Docker integration jobs. The integration job checks registration, database-backed role changes, disabled accounts, admin content/source review, manual-attestation publication restrictions and DRAFT exclusion from universal search.

See [`docs/PLATFORM_STABILIZATION.md`](docs/PLATFORM_STABILIZATION.md) for implementation details and the exact validation boundaries.

## Data Structures & Algorithms

The DSA roadmap is available at `/dsa`. It adds eight learning areas and 36 topic outlines, with 36 lesson drafts, 72 exercise drafts, 36 expanded interview guides and 144 four-language code examples across all 36 topics. Interactive traces cover common array, string, linked-structure, searching, sorting, graph, tree and algorithm-analysis concepts. All teaching resources start as DRAFT; local execution checks do not replace trusted-runner evidence. Learner progress and self-reported practice attempts are account-scoped. The code-judge integration requires administrator-approved per-exercise testcase contracts and a separately deployed trusted runner; no unsafe in-process runner is included. The separate FastAPI/Kubernetes runner source is supplied as a deployment template and remains disabled until a dedicated cluster, cluster-specific network policies, pinned image digests and independent security verification are complete. See [docs/DSA_LEARNING_PLATFORM.md](docs/DSA_LEARNING_PLATFORM.md) for the full inventory, API surface, publication gates and incomplete work.

## Universal search

Codivara includes a central search across published language overviews, curriculum topics, reference articles, tutorials, interview questions, DSA topic outlines, and the existing question bank. See [docs/SEARCH_SYSTEM.md](docs/SEARCH_SYSTEM.md) for behavior, API details, limitations, and manual acceptance scenarios.

### Trusted runner deployment hardening (V35–V36)

- The runner preflight rejects additive NetworkPolicies in the dedicated execution namespace and accepts only the exact all-execution-pod default-deny policy.
- After each Job finishes, the controller verifies the actual Pod admitted by Kubernetes before reading any logs/results. It rejects runtime downgrades, identity or privilege changes, unexpected sidecars/init/ephemeral containers, injected environment sources, extra volumes/mounts, changed testcase Secret references and resource-bound changes.
- The requested Pod disables Kubernetes Service links and service-account token automount. These remain development-stage safeguards; live cluster/CNI/gVisor and admission-webhook verification are still mandatory.

### Code Playground compile behavior (2026-11-15 source revision; no Flyway migration)

The standalone Playground now distinguishes syntax/compiler failures from runtime exceptions for all supported languages: Python is syntax-compiled without evaluating learner statements and runs in isolated mode without system site initialization; Node.js is checked with `node --check`; Java and C++ retain compile-before-run. Raw compiler diagnostics remain generic to avoid exposing submitted source excerpts or sandbox paths. The runner remains disabled until the separate live Kubernetes/gVisor deployment gates are independently verified.

### V38 — faster DSA verification and release gates

The full 144-program DSA implementation verifier now supports bounded parallel execution. Run `python scripts/verify_dsa_implementations.py --jobs 4` from the project root (valid values: 1–8). The GitHub Actions pipeline uses the same bounded setting. See [`docs/RELEASE_GATE_MATRIX.md`](docs/RELEASE_GATE_MATRIX.md) for the status of the six development workstreams and the external checks still required before production release.

## Personal Study Plan

Learners can set daily practice goals and track quiz activity streaks from the **Study plan & streaks** workspace. See `docs/STUDY_PLAN.md` for API and activity semantics.

## Personalised Learning Recommendations

The **Recommended next** workspace prioritises due revision, topics with repeated low quiz accuracy, active learning and unexplored topics. The dashboard previews the next steps, and recommendations link directly to topic questions, revision or a preselected topic quiz. See `docs/PERSONALISED_RECOMMENDATIONS.md` for the explainable ranking rules and API contract.

## Personal Project Workspace

Track portfolio projects, technology stacks, repository links, target dates, statuses and milestones in an account-private workspace. The backend enforces ownership and project/milestone limits. See `docs/PROJECT_WORKSPACE.md` for the API, database migration and security boundaries.


### Interview Journal

Plan technical, DSA, HR and system-design interview rounds, capture preparation notes, and reflect on completed interviews with confidence ratings and outcomes. Entries are private to the signed-in account. See `docs/INTERVIEW_JOURNAL.md` for API and security details.

### Interview Readiness Overview

The **Interview readiness** workspace brings together concept mastery, quiz performance, tracked DSA completion, interview confidence and personalised next actions. Its readiness pulse is an indicative learning metric—not a hiring prediction—and only includes dimensions with recorded data. See `docs/INTERVIEW_READINESS.md` for its calculation and API inputs.


### Session 1 content checkpoint V68 — Rust

The Rust track now contains 12 topic-specific reference articles, practical labs and interview guides (36 DRAFT / NOT_PUBLISHED records; 23,679 words). The curriculum targets Rust 2024; official Rust source locations are mapped, while claim-level, licensing and independent editorial review remain pending. `rustc` and Cargo were unavailable in the V68 authoring environment, so Rust compile/runtime checks were not run. See `docs/SESSION_1_PROGRESS_V68.md`, `docs/RUST_TRACK_VALIDATION_V68.json` and `docs/SESSION_1_RELEASE_GATE_MATRIX_V68.md`.

### Session 1 content checkpoint V70 — metadata and source traceability
V70 closes the remaining measured Session 1 publication/source-marker gaps: all 540 learning records now explicitly carry DRAFT and NOT_PUBLISHED, and all 540 contain a recognized source section. The 24 Kotlin tutorial/interview records now include topic-specific mapped section labels from the existing source map. The source catalogue remains 180 topics / 439 candidate references; V70 did not perform a URL liveness crawl or independent claim-to-source approval. Licensing, edition/platform, trusted-runner and independent editorial gates remain open; do not publish or begin Sessions 2–6. See `docs/SESSION_1_PROGRESS_V70.md`, `docs/SESSION_1_SOURCE_TRACEABILITY_INDEX_V70.json`, and `docs/SESSION_1_RELEASE_GATE_MATRIX_V70.md`.

### Session 1 checkpoint V71 — preliminary source and licensing review

V71 adds a 15-topic author-side claim-to-source sample (one reference record per language track) and a 15-track primary-source-family license triage register. The sample is not independent editorial approval and does not review tutorials/interview guides or the other 165 topics. The license register is not legal advice or clearance; restrictive/uncertain sources remain link-only pending permission and review. All 540 records remain DRAFT / NOT_PUBLISHED. See `docs/SESSION_1_PROGRESS_V71.md`, `docs/SESSION_1_SOURCE_AND_LICENSE_REVIEW_V71.md`, `docs/SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V71.json`, `docs/SESSION_1_SOURCE_LICENSE_REGISTER_V71.json` and `docs/SESSION_1_RELEASE_GATE_MATRIX_V71.md`.


### Session 1 checkpoint V73 — whole-library QA and interview rubric improvements

V73 adds a structural/traceability audit across 540/540 learning records and 180/180 topic mappings; the 439 source candidates and all 14 dedicated non-Python source maps are checked for structural completeness. PHP and Kotlin interview guides receive 84 topic/question-specific answer criteria in total, and a duplicated Swift explanation is removed. The inherited learning-library audit, DSA structural audit (1,445 checks), V73 content audit and V73 metadata validator pass. Local toolchain checks remain track-specific; Rust compiler/Cargo and .NET SDK are unavailable, one PHP PDO runtime example remains blocked by missing `pdo_sqlite`, and three Kotlin samples remain unrun. Claim accuracy, independent editorial/legal review, trusted-runner security, live MySQL/Flyway, browser and deployment gates remain open. All records stay DRAFT / NOT_PUBLISHED; Sessions 2–6 have not started. See `docs/SESSION_1_V73_WHOLE_LIBRARY_QA_REPORT.md`.

### Latest cumulative development checkpoint — V77 (2026-11-16)

V77 advances backend testing/security and CI coverage without changing the database schema or publishing any learning content. DSA learner progress, exercise attempts, solution unlocks, and judge submission history remain account-scoped. The standalone Code Playground now fails closed on invalid runner metrics/results, treats non-zero process exit codes as runtime errors, enforces API-side time/memory/output limits even when the runner reports `COMPLETED`, and truncates UTF-8 output without splitting a code point. Added focused JUnit source tests and a 20-check dependency-free backend security contract validator, which now runs in GitHub Actions. The validator passed 20/20 and Java 21 parsed 106 backend source/test files with zero syntax errors; these are not substitutes for Maven/JUnit execution. Frontend dependency-free tests passed 11/11. Maven, Docker, MySQL and frontend dependencies are unavailable in this authoring environment, so backend JUnit, semantic TypeScript/Vite production build, MySQL/Flyway, Docker and browser E2E remain open. All 540 learning records and judge candidate suites remain DRAFT / NOT_PUBLISHED; the isolated runner stays disabled until live Kubernetes/gVisor security verification is complete. See `docs/SESSION_PROGRESS_V77.md`, `docs/SESSION_HANDOFF_2026-11-16_V77.md` and `docs/RELEASE_GATE_MATRIX.md`.

## Session 1 implementation closure (V91)

The planned Session 1 implementation scope is closed. This is not a production-readiness certification: dependency-aware backend/frontend builds, MySQL/Flyway, Docker deployment, browser acceptance, deployed TLS, live Kubernetes/gVisor/CNI isolation and independent human approvals remain required release gates. All 540 learning records remain DRAFT / NOT_PUBLISHED and the public runner/judge remain disabled. See [`docs/SESSION_1_FINAL_STATUS_V91.md`](docs/SESSION_1_FINAL_STATUS_V91.md) for the consolidated verification record and exact release boundary.
