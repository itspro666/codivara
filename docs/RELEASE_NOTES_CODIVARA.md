# Codivara learning platform — batch release notes

## Included
- Codivara branding and the existing React + Spring Boot application foundation.
- 15 programming-language catalogue tracks.
- 180 language-specific curriculum topic entries across Beginner, Intermediate, Advanced and Expert levels.
- Independent Programming Language Reference, Practical Tutorials and Interview Preparation content domains.
- First-pass draft coverage for all 180 topics in all three domains: 540 total DRAFT records.
- 576 source attribution records and 360 cross-content links.
- Markdown source files for each content record under `content/library/`.
- Source traceability, content review, code-hash and execution-evidence schema.
- Source review endpoint requiring an exact source page, heading/section/clause and edition/version before source approval.
- Publishing checks that require source review, editorial review, and passing evidence tied to the current code hash when code is present.
- Admin content draft queue and source-review step.
- Documentation covering official/primary sources, writing rules, version boundaries and verification.

## Content qualification — read before use

The 540 records are first-pass DRAFTs created to cover all curriculum topic slots. They provide language-specific starting explanations, examples to inspect, topic-linked learning structures, source links and editorial tasks. They are **not** represented as 540 complete, fully researched, deeply reviewed or code-verified lessons.

Exact source sections must be checked. Some illustrative snippets may be too small or not sufficiently focused for the exact topic, and examples need to be executed on the declared toolchain before an expected output can be entered. No initial batch content is published. The interview prompts are original draft prompts and are not claimed to be verified questions from specific employers.

## Migrations

- V7: source/version/licence metadata, review audit fields, code hashes and execution evidence.
- V8: 540 first-pass DRAFT learning records, source rows and cross-content links.
- V9: exact-source review status and audit fields.

Migrations V1–V6 are unchanged. V7–V9 were statically inspected but not executed against a live MySQL 8.4 database in this environment.

## Verification performed

See `docs/VERIFICATION.md`. Static checks, content inventory checks and SQL lexical checks are reported separately from runtime checks that could not be performed.

## Deferred

- Full author-reviewed deep content across each topic.
- Compiler-backed execution of all examples and automatic sandboxed evaluation.
- Rich edit/archive/version-history UI for existing content records.
- Live MySQL/Flyway, Docker Compose, full Maven, frontend production and end-to-end regression testing.
- Judge0 online coding judge integration.


## DSA learning platform — first integrated milestone

- Added a separate DSA domain with 8 learning areas and 36 published roadmap outlines.
- Added 12 detailed DRAFT concept lessons with best/average/worst time complexity, auxiliary-space notes and visual-trace configuration.
- Added 24 DRAFT practical exercises, 12 DRAFT interview prompts and 12 pending primary-source review candidates.
- Added 24 version-labelled implementation candidates: Python 3.13, Java 21, C++20 and Node.js 22 examples across six core topics.
- Local isolated execution matched expected output for all 24 examples; database verification labels remain `LOCAL_TEST_PASSED` / `ISOLATED_BUILD_ENV`, and all implementation records remain DRAFT.
- Added interactive visual traces plus an administrator-side draft visual preview, learner-scoped topic progress with consistent completion/reset state, published-exercise-only attempt history, self-reported attempt tracking, and guided-solution access after an attempt. No online judge or automatic grading is claimed.
- Added administrator-only source and editorial review, publication gates and DSA search integration.
- Added additive Flyway migration V11. Existing V1–V10 and Compose project/volume identities are preserved.
- Added DSA-specific static and Docker integration checks to the existing four-job CI pipeline.

The 12 lessons, 24 exercises and 12 interview prompts are draft content and still require exact-source review and editorial review. Code samples need trusted-runner integration before publication. Full Maven, frontend build/type-check, MySQL migration, Docker integration and browser tests have not been run in the reconstruction environment. See `docs/DSA_LEARNING_PLATFORM.md` and `docs/VERIFICATION.md`.


## V33 — Standalone Code Playground

- Added an authenticated `/playground` workspace separate from the DSA problem judge.
- Supports Python 3.12, Java 21, C++20 and Node.js 22, with language-specific starter programs, custom stdin, stdout/stderr panels, exit code, execution time and memory usage.
- Added reset and browser-local source download actions. Code drafts remain in the page's client-side state; no source, stdin or output is written to the application database.
- Added `/api/playground/run`, which validates the language, UTF-8 byte limits and NUL characters, then invokes the separately deployed runner with one custom-input testcase. It never executes code in the Spring API process.
- Reuses the isolated runner's no-network sandbox, process-group cleanup and per-execution time, memory and output bounds. Playground defaults are 2 executions/minute, 20/day, 3 seconds, 128 MB, 16 KB output and a 10-second compile budget. These are server-enforced caps, not browser-only controls.
- Added transactional account-scoped quota counters in Flyway V33. The table stores counters only; it deliberately has no source-code or input/output columns.
- Added service tests and CI static contract validation.

**Deployment note:** the Playground remains unavailable until `JUDGE_ENABLED`, `JUDGE_RUNNER_URL` (HTTPS) and `JUDGE_RUNNER_TOKEN` point to a separately deployed and independently hardened runner. This is intentional fail-closed behavior. Live MySQL migration execution, Maven/JUnit, frontend production build, Docker integration and live gVisor execution could not be performed in this workspace and remain release checks.


## V34 — Isolated runner deployment-readiness preflight

- Hardened runner readiness: `/readyz` no longer treats a running HTTP process plus a sufficiently long service token as sufficient. The backend uses a separate `/internal/readyz` endpoint protected by the runner service bearer token, while `/readyz` remains a generic route for Kubernetes/container probes. When Kubernetes execution is enabled, readiness verifies the execution namespace's `enforce` / `audit` / `warn` Pod Security Admission labels are all `restricted`, the `gvisor` RuntimeClass is present and uses handler `runsc`, the named ResourceQuota meets the minimum eight-Pod/eight-Job/ten-Secret capacity baseline, and the named execution NetworkPolicy selects runner Pods while denying both ingress and egress.
- The execution orchestrator repeats the same preflight immediately before accepting untrusted execution work. A configuration or policy change therefore fails closed even if a request races the next Kubernetes readiness-probe interval. `DsaRunnerClient` now probes the protected readiness route with a five-second timeout, 1 KiB response cap and two-second per-process cache, and the Code Playground status endpoint enables Run only when that actual preflight reports ready.
- Added least-privilege RBAC: exact-name `get` on the execution Namespace and `gvisor` RuntimeClass via a resourceNames-scoped ClusterRole, plus exact-name `get` on the required ResourceQuota and namespace-scoped read-only `list` of NetworkPolicies. The preflight now rejects any second policy in the dedicated execution namespace, as Kubernetes policies are additive and a second allow policy could re-open traffic. No Secret read/list/watch permissions were added; readiness never reads Secret resources or contents.
- Added six Kubernetes preflight unit tests and three fail-closed readiness/execution admission tests. Runner tests: **39/39 passed**. Kubernetes/infrastructure static validator: **93 checks passed**. Code Playground static validator: **19 checks passed**; backend Java test source now covers authenticated readiness, bounded response handling and the short-lived cache (Maven/JUnit not run locally).
- No Flyway migration was needed. Existing runner defaults, gVisor Job template, code judge and Code Playground request protocol remain unchanged.

**Limitations:** these checks verify declared Kubernetes objects and policy configuration only. They do not prove that the cluster's CNI enforces NetworkPolicy, gVisor is installed and functioning on all eligible nodes, actual runtime isolation resists hostile workloads, or the image supply chain is trustworthy. Live cluster, network-isolation, tenant-isolation, load and penetration testing remain release gates.


## 2026-11-15 continuation — additive NetworkPolicy guard (V35)

- Tightened the runner preflight after identifying an important Kubernetes NetworkPolicy semantic: policies are additive, so the presence of one deny-all policy alone does not prove that no other policy allows traffic to sandbox Pods.
- The dedicated execution namespace must now contain exactly one NetworkPolicy named `deny-all-sandbox-network`. Its selector must include all execution Pods without selector expressions, and it must have both ingress and egress policy types with empty allow-rule lists. Any second policy or selector expression makes readiness unavailable.
- RBAC now permits only read-only `list` of NetworkPolicies through a RoleBinding in `codivara-runner-jobs`; this does not grant visibility in other namespaces. No Secret read/list/watch permissions were added.
- Runner unit suite: **41/41 passed**. Runner infrastructure validation: **95 checks passed**. The two new regression tests verify readiness fails closed for an additional NetworkPolicy and for a selector expression that could exclude some execution Pods.
- This is a static/mock-backed protection check, not proof of live CNI enforcement. Live Kubernetes policy evaluation and gVisor hostile-workload tests remain deployment gates.

## 2026-11-15 continuation — verify the admitted sandbox Pod (V36)

- Added a post-admission security contract check. The runner now inspects the actual Pod created from each suspended Job before reading its logs or accepting its result; it no longer assumes the submitted Job template necessarily matches the Pod after API defaults or admission webhooks.
- The check fails closed unless the Pod belongs to the submitted Job and namespace, uses the `gvisor` RuntimeClass, disables service-account token automount and Kubernetes Service links, has no host namespaces, has the expected restricted identity and RuntimeDefault seccomp, and contains exactly one expected digest-pinned agent container.
- It also rejects injected sidecars/init/ephemeral containers, extra ports, environment sources, volume devices, unexpected mounts/volumes, changed testcase Secret references, altered command/image pull policy, weaker Linux capabilities or privilege controls, writable root filesystem, and resource bounds that differ from the requested execution limits.
- The runner reads output only after the admitted Pod passes this contract. The normal `finally` cleanup still deletes the Job and per-case Secret on both success and validation failure.
- The execution Pod also sets `enableServiceLinks: false` to avoid injecting Kubernetes Service environment variables into untrusted code.
- Runner unit tests: **51/51 passed**, including mutated runtime, privilege, token, sidecar, hostPath, wrong owner, changed Secret reference, duplicate/injected environment and end-to-end fail-closed cleanup cases. Runner infrastructure validation: **105 checks passed**.
- These are local unit/static checks against mocked Kubernetes objects. Real admission webhooks, API-server defaults, CNI behavior, gVisor enforcement and hostile workload isolation still require a live cluster test before deployment.

## 2026-11-15 continuation — Code Playground compile/runtime verdicts (V37)

- Added a non-executing Python syntax-compile phase using the built-in `compile()` function and run learner Python programs with `-I -S` to avoid user environment and global site-package initialization.
- Added `node --check` for JavaScript before normal execution. Java and C++ retain their native compile-first flow.
- Syntax/compiler errors are now reported as `COMPILE_ERROR` for Python and Node.js instead of being mislabeled as runtime errors. Valid source that throws after launch remains `RUNTIME_ERROR`.
- Compiler details remain intentionally generic in the API/browser because raw diagnostics may contain submitted source excerpts and internal sandbox paths.
- Verification: runner tests **55/55**, runner infrastructure validation **108**, Code Playground static validation **23**, frontend dependency-free tests **11/11**, all four local toolchain smoke tests and Python compileall passed.
- Live deployment gates are unchanged: full Maven/JUnit and MySQL/Flyway verification, frontend production build, Docker integration, browser E2E, and live Kubernetes/gVisor/CNI/tenant-isolation/hostile-workload testing remain outstanding.

## V39 — Personal Study Plan

- Added per-account daily question and practice-time goals.
- Recorded quiz/interview practice activity atomically by date.
- Added current and longest streaks, active-day totals and a 30-day activity heatmap.
- Added authenticated API routes, learner navigation and responsive Study Plan page.
- Added Flyway V34, backend streak tests and CI static contract validation.


## V40 — Personalised Learning Recommendations

- Added an authenticated API that derives each learner's next steps from mastery marks, due revision and topic-specific quiz performance.
- Added explainable focus categories for due revision, persistent weak areas, confidence building, continued learning and new topics.
- Added a full Recommended next page, dashboard preview and direct links to filtered questions, revision and topic-preselected practice.
- Added seven deterministic recommendation-policy tests and a 34-check static contract validator wired into CI.
- No new migration was required; the feature derives recommendations from existing account-scoped learning data. Full Maven/JUnit and MySQL integration remain release gates.

## V41 — Personal Project Workspace

- Added private project tracking with title, technology, description, target date, status and optional repository link.
- Added milestone creation, completion/reopening, deletion and computed progress.
- Enforced account ownership, 30-project and 100-milestone limits, HTTP(S)-only repository URLs and cascade cleanup.
- Added V35 migration, responsive frontend page, dashboard/navigation entry, API documentation and 26 CI static contract checks.
- Live MySQL/Flyway, Maven/JUnit and browser release gates remain outstanding.


## V42 — Interview Journal

- Added private interview planning and reflection records for technical, DSA, HR, system-design and mixed rounds.
- Added lifecycle status, scheduled local date/time, confidence rating, outcome, topics covered, preparation notes and post-interview reflection.
- Added authenticated account-scoped CRUD and summary APIs, a 100-entry account limit, database constraints/indexes and cascade cleanup.
- Added Flyway V36, responsive learner page, dashboard shortcut, navigation, API documentation and CI contract validation.
- Maven/JUnit, MySQL/Flyway integration and browser E2E remain outstanding release gates.

## V43 — Interview Readiness Overview

- Added a unified learner dashboard combining account-scoped concept mastery, quiz performance, DSA completion, interview confidence and upcoming interview information.
- Added transparent per-dimension explanations, a readiness pulse that omits missing baselines, and contextual next actions.
- Added partial-failure handling so one unavailable source does not hide other readiness signals.
- Added responsive and dark-mode presentation, authenticated route, navigation and dashboard shortcut.
- Reused existing APIs and data; no database migration or new backend endpoint was needed.
- Added a 27-check CI static contract validator. Full frontend production build and authenticated browser E2E remain release gates.


## V44 — Interview Readiness Accuracy Enhancement

- Enhanced the existing readiness dashboard rather than adding a duplicate career roadmap or tracker.
- Clarified DSA follow-through as completion among topics the learner has started.
- Aligned the frontend DSA progress model with the actual backend payload.
- Added a 28-check CI contract validator cross-checking API URLs, controller mappings, score semantics, partial-failure handling and UI integration.
- No database migration or new backend API was introduced.


## V45 — DSA Practice Feedback Enhancements

- Improved the existing DSA exercise flow with progressive, one-at-a-time hints and a visible reveal counter.
- Exercise cards now show the recorded attempt count.
- Added explicit feedback distinguishing self-reported IDE practice from automated judge verdicts.
- Preserved attempt-before-solution gating and the existing separate secure judge panel.
- Added a 25-check CI validator. No new DSA endpoint, database migration or duplicate tracking feature was introduced.

## V46 — Judge-Based DSA Mastery Feedback

- Extended the existing account-scoped DSA exercise-history API with judge submission counts, accepted counts and latest completed verdict metadata.
- Added topic-level accepted/submitted exercise summaries and per-exercise revision guidance.
- Kept self-reported IDE practice, manual topic completion and automated judge outcomes as separate signals; failed submissions are not treated as mastery.
- Excluded runner infrastructure failures from performance feedback.
- Reused existing schema and endpoint; no migration, duplicate tracker or new scoring subsystem.
- Expanded the DSA feedback CI validator to 37 static checks.


## 2026-11-15 — Session 1: Learning Content Completion (in progress)

- Started from the V46 checkpoint; retained all existing content IDs and separate Reference, Tutorial and Interview records.
- Re-authored the 12-topic Python curriculum track as 36 topic-specific DRAFT records, with 30 exact-section references across 20 official Python documentation pages.
- Added Flyway V37 as a draft-only, additive migration. It updates only matching Python content rows and their original V8 source rows when both content and editorial status remain DRAFT, then adds 54 supporting source-attribution rows idempotently. It does not alter earlier migrations or promote content.
- Executed the 12 unique Python examples in isolated local CPython 3.13.5 subprocesses. All returned exit code 0; exact code/output hashes and local-only provenance are retained. These checks are not trusted-runner verification.
- Added `scripts/audit_session1_learning_content.py` and `docs/SESSION_1_LEARNING_CONTENT_AUDIT.md`. The wider audit found 168 non-Python interview templates and 168 generic tutorial walkthroughs, plus 61 repeated reference-example assignments in the 14 remaining tracks.
- All 540 language-learning content records remain DRAFT. No independent editorial approval, trusted-runner execution or publication is claimed. MySQL 8.4/Flyway V37 execution is still outstanding. Session 1 is not complete.
