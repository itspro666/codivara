# Codivara Data Structures & Algorithms learning platform

## Scope of this release

This is the first integrated DSA release in the existing Codivara modular monolith. It adds a separate DSA learning domain without merging it into Programming Language Reference, Practical Tutorials, Interview Preparation, the existing Question Bank, or the quiz model.

The current DSA seed inventory is:

| Resource | Count | Initial state |
|---|---:|---|
| Learning areas | 8 | Published catalogue metadata |
| Topic outlines | 36 | Published catalogue metadata |
| Detailed concept lessons | 36 | DRAFT |
| Practical exercises | 72 | DRAFT |
| Executable machine-I/O exercise candidates | 70 | DRAFT contracts and sample cases; two algorithm-analysis exercises are explanation-only |
| DSA interview prompts | 36 | DRAFT |
| Language implementation examples | 144 | DRAFT |
| Source attribution candidates | 36 | PENDING review |

All 36 DSA topics now have four topic-specific implementation candidates (Python, Java, C++ and JavaScript), for 144 source fixtures in total. These are DRAFT learning examples, not public trusted-runner submissions. Local verification currently executes all 144 exact-output examples with the available Python, JDK 21, C++20 and Node.js 22 toolchains; the CI workflow repeats the run on its pinned Python 3.12 / Java 21 / C++20 / Node.js 22 environment. The six original Python examples retain their historical Python 3.13 metadata; do not reinterpret that metadata as proof of Python 3.12 execution. All examples still require review, and local execution does not satisfy the separate trusted-runner publication gate.

All 36 lessons, 72 exercises, 36 interview prompts and 144 implementation records are DRAFT. All 36 interview guides now include a detailed discussion, limitations or common pitfalls, and follow-up prompts; 12 previously short guides were expanded; all 36 lessons have since received topic-specific advanced reasoning workshops across V23–V25. All 36 source candidates remain PENDING. No DSA lesson, exercise, interview prompt or implementation is initially published. The 36 topic outlines and 8 categories are visible so learners can see the roadmap while unpublished teaching content remains private.

## Curriculum areas

1. Foundations: algorithm analysis, recursion, and problem-solving patterns.
2. Arrays & Strings: arrays, strings, two pointers, sliding window, and prefix sums.
3. Linear Data Structures: linked lists, stacks, queues/deques, and monotonic structures.
4. Hashing & Lookup: hash tables and frequency counting.
5. Searching & Sorting: linear/binary search, sorting fundamentals, merge sort, quicksort, counting/radix sort.
6. Trees & Heaps: binary trees, traversals, binary search trees, and priority queues.
7. Graphs: representations, BFS, DFS, topological sorting, union-find, shortest paths, and minimum spanning trees.
8. Algorithmic Paradigms: greedy algorithms, backtracking, dynamic programming, bit manipulation, and tries.

Topics carry a level, estimated study time, prerequisites and an original summary. Detailed lessons are a separate resource and are not implied by a topic outline.

## Learner experience

- DSA roadmap with category grouping, level filters, topic search, estimated time and publication status.
- Topic pages with separate concept, complexity, visualization, implementation, exercise, interview and source sections.
- Interactive visual traces for array traversal, string scans, two pointers, sliding windows, linked lists, stacks, queues, hash-table buckets, binary search, bubble sort, complexity growth and recursion. The expanded topic lessons also carry data-driven `STEP_TRACE` frame sequences for backtracking, BST insertion, tree properties, bit operations, BFS/DFS, sorting, dynamic programming, heaps, greedy selection, prefix sums, shortest paths, MST, topological ordering, tries and union-find.
- Best-, average- and worst-case time complexity, auxiliary-space notes and assumptions on the lesson record.
- The administrator review workspace includes a preview of the lesson visual trace; four-language learner example cards remain hidden until a trusted-runner result and publication status exist.
- Learners can save per-topic progress and mark an exercise as attempted in their own IDE. Returning a topic to IN_PROGRESS clears its completion marker; exercise-attempt history only includes exercises that remain published.
- A guided solution is returned only after the same authenticated learner has recorded an attempt for that published exercise.
- Published exercises can optionally expose a code-submission workspace. It supports Python 3.12, Java 21, C++20 and Node.js 22 when the exercise has a separately reviewed I/O contract, approved public and hidden tests, and the deployment has configured a trusted external runner.
- Submission history is private to the authenticated account. Source is sent to the runner, identified in Codivara only by a SHA-256 digest, and is not persisted in Codivara history. Compiler diagnostics are replaced with a generic message so diagnostics cannot accidentally retain code excerpts.
- Public results show only public test details. Hidden testcase inputs, expected outputs, individual results and pass counts are never returned; hidden failures affect the aggregate verdict only.

Self-reported attempts remain explicitly `SELF_REPORTED_ATTEMPTED`; they are not compiled or represented as passing results. A code submission is separately recorded as `CODE_SUBMITTED`. Both actions satisfy the existing attempted-before-solution gate, but neither implies that the exercise was solved.

## Publication and content-integrity gates

Content publication is separate from code publication.

For a lesson, exercise and interview prompt to become public, an administrator must:

1. Open the cited primary-source candidate and manually inspect the relevant source material.
2. Record the exact source section and a review note. The application records reviewer identity and time.
3. Approve each lesson, exercise and interview resource through the separate editorial review action, with a review note and audit identity/time.
4. Publish the topic only after every source and every teaching resource for that topic has passed its gate.

The source review API stores a human attestation. It does not itself crawl the source, prove that a link is still live, compare source passages automatically, or establish technical correctness. Administrators must actually perform the source review. The exact primary-source candidates and draft section descriptions are starting points, not verified citations.

Code examples have an additional and deliberately separate requirement. The 144 snippets are compiled/executed by the deterministic local verifier in isolated temporary folders and their standard output is checked against expected output. The database records that evidence as `LOCAL_TEST_PASSED` from `ISOLATED_BUILD_ENV`. This evidence is not `TRUSTED_RUNNER_PASSED`, and there is no admin bypass to publish the examples. The learner submission adapter does not yet issue the code-hash-bound evidence required by the example-publication workflow; that integration and its independent review remain a separate follow-up.

Public DSA APIs explicitly select PUBLISHED rows. Public implementation queries additionally require `TRUSTED_RUNNER_PASSED`. Draft source notes and draft editorial content are available only through the `/api/admin/dsa/**` routes, which use the existing ADMIN authorization.

## Storage and migration

Migration `V11__add_dsa_learning_platform.sql` is additive. It creates:

- `dsa_categories` and `dsa_topics` for the roadmap.
- `dsa_lessons` for concept text, complexity and visualization configuration.
- `dsa_implementations` for version-labelled, hash-tracked language examples and execution provenance.
- `dsa_exercises` and `dsa_interview_questions` for practice and interview preparation.
- `dsa_sources` for exact-source review and reviewer audit data.
- `dsa_user_topic_progress` and `dsa_user_exercise_attempts` for account-scoped learner state.

Migration `V12__add_dsa_online_judge.sql` is additive. It creates reviewed per-exercise judge contracts, testcases, account-scoped submission metadata and public/hidden result rows. It does not store submitted source code. Result rows snapshot the reviewed testcase title so later testcase edits do not rewrite the learner's historical result display. V12 does not change V1–V11.

Migration `V13__expand_dsa_curriculum.sql` adds 24 lesson drafts, 48 exercise drafts, 24 interview-question drafts and 24 source-review candidates for the 24 roadmap topics that previously had only topic outlines. The insert rows are DRAFT and source-review state is PENDING. V13 does not change V1–V12 and does not seed judge testcase rows.

Migration `V14__seed_dsa_judge_draft_candidates.sql` creates draft-only judge configuration scaffolds and copies one sample testcase for each of the 70 explicitly machine-I/O exercise candidates when the exercise has not already received that sample and remains below the 50-case cap. The two algorithm-analysis exercises are explanation-only and intentionally excluded. These copied contracts and samples are editorial starting points, not verified judge suites: they remain DRAFT, no hidden tests are seeded, no config is READY, and no exercise is published by V14. Each candidate still needs an administrator to verify the exact parser/output contract and author independent edge and hidden cases. The administrator judge panel also supports bounded JSON bulk import (up to 50 cases, 256 KB aggregate) for faster authoring; every imported row is inserted as DRAFT in one transaction and invalidates judge-config approval.

Migration `V15__expand_dsa_interview_guides.sql` updates the detailed answers and follow-up text for the 12 interview guides that previously had only a short answer. It updates only matching DRAFT rows and does not approve or publish any resource. The expanded Markdown remains the authoring source.


Migration `V16__add_dsa_judge_boundary_cases.sql` adds one independently checked boundary-case candidate for each of the 70 executable exercises. Every new case is hidden and DRAFT. Migration `V17__expand_dsa_language_implementations.sql` and `V18__expand_dsa_language_implementations_batch_2.sql` add 24 implementation rows each (six topics per migration × four languages). `V19__clarify_binary_tree_input_contracts.sql` clarifies draft tree parser contracts; `V20__add_dsa_judge_stress_cases.sql` adds one hidden DRAFT stress/regression case per executable exercise; `V21__add_dsa_judge_edge_cases.sql` adds one distinct hidden DRAFT edge case per executable exercise and applies guarded DRAFT-only contract corrections. `V22__expand_dsa_language_implementations_batch_3.sql` adds 72 more implementation rows across the remaining 18 topics. These migrations are additive/idempotent by natural key and do not approve or publish resources.

Migration `V23__deepen_dsa_foundation_lessons.sql` mirrors expanded worked-reasoning sections into the first 12 foundational lesson records. `V24__deepen_dsa_intermediate_lessons.sql` adds topic-specific workshops to the next 12 lessons, and `V25__deepen_dsa_advanced_lessons.sql` adds workshops to the final 12 lessons. Each migration updates only rows that remain DRAFT with editorial status DRAFT and source-review status PENDING; the companion Markdown and hash manifest are the authoring source. None changes review/publication state or the roadmap metadata. Together, all 36 lessons now contain an additional reasoning workshop covering invariants, assumptions, proof ideas, complexity qualifications and targeted edge cases. This is greater depth, not source verification or editorial approval.

Migrations V27–V31 deepen exercise guidance in five additive batches of 14 exercises each. V27 covers foundational arrays, searching, lists, stacks, prefix sums and related patterns; V28 covers backtracking, tree/BST, bit-manipulation, BFS and counting/radix sort; V29 covers directed DFS, dynamic programming, graph construction, greedy sweeps, hashing, heaps, merging, MST and monotonic-stack reasoning; V30 covers linked-list cycles, sliding-window/deque patterns, prefix-sum counting, queues, quicksort, shortest paths and related patterns; V31 covers stable sorting, next-greater elements, string handling, topological ordering, tree traversals, tries, two pointers and union-find. Each migration updates only matching exercise rows that remain DRAFT with editorial status DRAFT and source-review status PENDING. The Markdown exercises and matching `exercise-quality-expansion-v27.json` through `...v31.json` manifests are the authoring source; each manifest includes hashes for source Markdown and database solution text. Together these batches add problem-specific invariants, proof arguments, complexity qualifications and boundary guidance to all 70 executable exercise candidates. Two algorithm-analysis exercises remain explanation-only. This is a detailed editorial draft pass, not source verification or editorial approval; all records remain DRAFT/PENDING and require human review.

The current judge authoring inventory has 70 executable candidates and two explanation-only algorithm-analysis exercises. Each executable candidate has two distinct visible DRAFT sample candidates, a DRAFT boundary case, a DRAFT stress/regression case and a DRAFT edge case in source manifests; the three hidden suites each contain 70 independent-oracle cases. The V26 visible candidates also remain DRAFT until administrator review. These are authoring candidates, not administrator-approved production tests. Candidate contracts, expected outputs and all hidden cases remain subject to manual review. No judge config is promoted to READY by these migrations.

The migrations add no destructive operation, do not alter V1–V14 and do not alter existing user, question, quiz or learning-content records. User progress and attempts reference `app_users` and are scoped to the authenticated account. The existing Docker Compose project, services, ports and named volumes are unchanged.

The migration must be applied through normal Flyway startup after a backup of any existing database. Do not reset or delete volumes to apply it; never use `docker compose down -v` as an update step.

## API surface

Public outline/detail reads (the application UI itself remains inside the authenticated app shell):

- `GET /api/dsa/categories`
- `GET /api/dsa/topics?category=&level=&q=`
- `GET /api/dsa/topics/{slug}`

Authenticated learner state and exercise actions:

- `GET /api/dsa/progress`
- `PUT /api/dsa/topics/{slug}/progress`
- `GET /api/dsa/topics/{slug}/exercise-attempts`
- `POST /api/dsa/exercises/{exerciseId}/attempt`
- `GET /api/dsa/exercises/{exerciseId}/solution`
- `GET /api/dsa/exercises/{exerciseId}/judge-config` (returns public contract and visible samples only)
- `POST /api/dsa/exercises/{exerciseId}/submissions` (authenticated; external trusted runner required)
- `GET /api/dsa/exercises/{exerciseId}/submissions` (own history only)
- `GET /api/dsa/submissions/{submissionId}` (own submission detail only)

Administrator review:

- `GET /api/admin/dsa/topics/{slug}/review`
- `GET /api/admin/dsa/topics/{slug}/implementations`
- `POST /api/admin/dsa/topics/{slug}/sources/{sourceId}/review`
- `POST /api/admin/dsa/topics/{slug}/resources/{resourceType}/{resourceId}/editorial-review`
- `POST /api/admin/dsa/topics/{slug}/publish`
- `GET /api/admin/dsa/exercises/{exerciseId}/judge`
- `PUT /api/admin/dsa/exercises/{exerciseId}/judge/config`
- `POST /api/admin/dsa/exercises/{exerciseId}/judge/test-cases`
- `POST /api/admin/dsa/exercises/{exerciseId}/judge/test-cases/import` (atomic JSON batch; maximum 50 cases and 256 KB aggregate; all imported rows are DRAFT)
- `PUT /api/admin/dsa/exercises/{exerciseId}/judge/test-cases/{testCaseId}`
- `POST /api/admin/dsa/exercises/{exerciseId}/judge/test-cases/{testCaseId}/review`
- `POST /api/admin/dsa/exercises/{exerciseId}/judge/review`

Universal search accepts `type=DSA` and returns published DSA topic results as `/dsa/{slug}`.

## Local source checks

From the project root:

```bash
python scripts/validate_dsa_platform.py
python scripts/audit_dsa_content_quality.py
python scripts/build_dsa_lesson_quality_expansion_v23.py
python scripts/build_dsa_lesson_quality_expansion_v24.py
python scripts/build_dsa_lesson_quality_expansion_v25.py
python scripts/verify_dsa_implementations.py
```

The implementation verifier needs Python 3, JDK 21 (`javac` and `java`), a C++20 compiler (`g++`) and Node.js 22. It creates temporary directories and removes them after use. It does not run downloaded or user-submitted code.

The integration test for the four-job GitHub Actions pipeline additionally checks DSA draft privacy, admin-only review, blocked premature publication, publication after recorded review, progress-state reset consistency, progress/attempt isolation across user accounts, judge testcase review, public/hidden testcase separation and fail-closed runner availability. That Docker integration test still needs to run in CI or on a machine with Docker.

## Known incomplete work

- All 36 roadmap topics now have a lesson draft, two exercise drafts and an interview-question draft. These are structured first-pass resources, not final lessons: the 36 source candidates require exact-section checks, and all teaching materials need technical review, depth improvements and editorial approval. DRAFT does not mean complete.
- All 36 topics now have four source implementations (144 total). All 36 lessons have topic-specific V23–V25 reasoning workshops; these deepen the draft but do not replace exact-source and editorial review. All are DRAFT and need human code/content review. Local exact-output runs are not trusted-runner evidence and do not make examples publishable.
- The 70 machine-I/O candidates now have DRAFT judge contracts and six testcase candidates per exercise: the initial sample, one boundary case, one stress case, one edge case, a second visible sample and one additional hidden regression case. That is 420 candidate rows across the six suites. Four added suites remain hidden DRAFT; both sample candidates remain visible DRAFT. The two algorithm-analysis exercises remain explanation-only. Contract clarifications and all expected outputs still require administrator review; no draft case may be treated as approved or visible to learners.
- The learner submission editor, account-scoped submission history, administrative I/O/testcase review workflow and separate FastAPI/Kubernetes runner source are integrated. The runner is not deployed, defaults to disabled, and must be independently security-reviewed, load-tested and penetration-tested before any production judge traffic. Its Kubernetes templates now include a restricted ingress source allow-list and a control-plane egress template limited to DNS and the Kubernetes API; the operator must replace cluster-specific CIDR placeholders and verify cluster DNS/API settings before applying them. Runner configuration is fail-closed unless the feature is enabled with an HTTPS endpoint and a sufficiently long server-side token; automated regression source covers the default-disabled state, HTTPS/token requirements, URL credential/query/fragment rejection and configuration normalization.
- Progress currently tracks topic status and self-reported exercise attempts; this is not a mastery score.
- Maven verification, frontend dependency-aware type-check/build, live MySQL migration execution, Docker Compose startup and browser end-to-end testing remain runtime checks. See `docs/VERIFICATION.md` for the current run record.

Migration `V26__add_dsa_public_sample_cases.sql` adds one additional visible sample candidate for each of the 70 executable exercises. Each input is distinct from that exercise's original sample and all three existing hidden DRAFT suites. Expected output is computed by the Python reference oracle and stored with a SHA-256 digest for integrity checks. Inserts are idempotent, apply only to DRAFT exercises with DRAFT judge configurations, and respect the 50-case per-exercise cap. These cases are visible only after an administrator separately reviews and approves them; V26 does not approve testcases, mark configurations READY or publish exercises. `scripts/verify_dsa_judge_public_cases.py` checks all 70 oracle outputs, unique inputs, manifest metadata, migration payloads and draft-only guardrails.

Migration `V32__add_dsa_judge_regression_cases.sql` adds one more distinct hidden regression candidate for each of the same 70 executable exercises. Inputs are checked against the original sample plus the boundary, stress, edge and V26 public suites; outputs are derived from the independent Python reference oracles and stored in the DRAFT authoring manifest. The migration is idempotent, DRAFT-exercise/DRAFT-config guarded and capped at 50 cases per exercise. `scripts/verify_dsa_judge_regression_cases_v32.py` verifies all 70 cases; none is approved or exposed to learners.
