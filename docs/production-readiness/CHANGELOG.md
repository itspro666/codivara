# Production-readiness changelog

## 2026-11-26 — Workstream initialized

- Created working branch `production/readiness-hardening` from the open browser-acceptance release branch head `e85cb5611b5a34906355326b247e6471b7f6c92b`.
- Added a dedicated production-readiness workspace with a bounded master plan, status ledger, acceptance criteria and next-agent handoff.
- Captured existing production Compose/Nginx assets and their unverified live-environment boundaries.
- Recorded historical CI evidence without treating it as proof for the current candidate head.
- Confirmed DSA question authoring remains paused and public judge remains disabled.
- No application source, database, migrations, secrets, production infrastructure, content publication or branch protection settings were changed.
- No application tests or production checks were run in this documentation-only initialization increment.

## 2026-11-26 — First source and CI audit

- Inspected the production Compose overlay, Nginx example, production security guard, application configuration, Spring Security, auth service/controller, React route guards, auth context and shared API client.
- Recorded source-level observations and targeted next checks in `IMPLEMENTATION_STATUS.md` and `NEXT_AGENT_HANDOFF.md`; no code defect was asserted without runtime or test evidence.
- Confirmed the working branch's latest recorded Codivara CI run #1153 and supply-chain run #957 were failed. All four CI jobs returned empty step lists; log download attempts returned BlobNotFound. The cause was initially unknown.

## 2026-11-26 — Authentication boundary hardening

- Fixed a concrete BCrypt input-boundary inconsistency: registration rejected passwords over 72 UTF-8 bytes, but login did not. Login now applies the same limit before database lookup.
- Added regression tests for over-limit multibyte login rejection and acceptance at exactly 72 UTF-8 bytes.
- Hosted Codivara CI run #1158 and supply-chain run #962 on the test commit both failed before any steps: runner names were blank, step arrays empty and jobs completed in about two seconds. The focused and full test suites therefore remain unverified; this is not evidence that the new code failed.
- Inspected public learning-content queries: the reviewed list/detail SQL paths include `status='PUBLISHED'` filters. Keep this filter covered by tests.
- No production deployment, database operation, migration, judge activation, content publication, secret access, merge or main-branch change occurred.


## 2026-11-26 — Latest candidate CI recheck

- Rechecked final documentation checkpoint head `2ead9c8db422f6c5bf8869843203d857506f2c9b`.
- Codivara CI run #1161 (ID `45684344218`) and supply-chain run #965 (ID `45684344242`) again failed before executing any steps: runner name blank, zero steps, completion within about one second. No source/test or Trivy scan result was produced.
- The next session must investigate GitHub Actions runner availability/account restrictions and then execute the auth regression tests; do not weaken workflow gates.


## 2026-11-28 — Repository scan and request correlation IDs

- Confirmed GitHub repository `itspro666/codivara` and working branch `production/readiness-hardening`; branch head before this increment was `7be2073fe5b26bd36d425910d0f4d05cff6631f0`.
- Scanned the complete recursive Git tree (1,881 tracked paths; tree response was not truncated) and reviewed the architecture, project README, production-readiness plan/status/handoff/acceptance criteria, deployment/operations documentation, CI and supply-chain workflows, Compose/Nginx configuration, and key backend/frontend authentication/security modules.
- Added a server-generated UUID request correlation filter. The filter returns `X-Request-Id`, places the same ID in SLF4J MDC during request processing, ignores client-supplied IDs, and restores/removes MDC state in `finally`.
- Added focused regression tests for response/MDC consistency, client-header spoofing resistance and MDC cleanup/restoration. Added the request ID to the configured logging level pattern.
- Commit: `76c0463be56da18c1919f1000f661d46b9736bc4`.
- Tests, builds, migrations, Docker/runtime checks and hosted CI were not run. The code and tests remain IMPLEMENTED_UNVERIFIED. No database, .env, GitLab, main branch, publication, deployment or judge setting was touched.

- Rechecked hosted workflows after the implementation commit: Codivara CI #1194 (ID `46056472348`) on `a7cf29dd3584ee5ebe00d16dea33d47a85866869` and supply-chain #997 (ID `46056388849`) on `76c0463be56da18c1919f1000f661d46b9736bc4` both failed without step data; Docker integration was skipped and job-log retrieval returned BlobNotFound. No test or security scan result is available; root cause remains undetermined.


## 2026-11-28 — Server-authoritative quiz duration

- Learner-flow audit found that `POST /api/quizzes/submit` trusted the browser-provided `durationSeconds` when persisting quiz attempts, recording study-plan practice minutes and returning results. A modified client could inflate reported practice time and distort learning analytics.
- Changed quiz submission to measure elapsed seconds from the persisted server-created quiz-session timestamp to the server-side submission timestamp. Negative deltas clamp to zero and durations cap at 7,200 seconds. The client field remains accepted and validated for API compatibility but is no longer authoritative.
- Added deterministic session timestamp construction for unit tests and `QuizSessionDurationTest` cases for normal elapsed time, negative elapsed time and the 2-hour cap.
- Commit: `4c4146097097c61cda9dee6ebff44daae042d533`.
- Tests/builds were not run. The change remains IMPLEMENTED_UNVERIFIED.


## 2026-11-28 — Enforce active catalogue hierarchy in learner APIs

- Found a visibility inconsistency: catalogue endpoints filtered active rows, but published-question queries, mixed/topic quiz pools, dashboard totals, progress/revision, bookmarks and recommendations filtered only on `published` or the leaf row's `active` flag. A deactivated parent language or technology could therefore leave child learning content discoverable through other API paths.
- Added explicit JPQL repository queries requiring the language, technology and topic to all be active for public question visibility. Applied the same hierarchy to question search/detail, quiz question pools, dashboard question totals, progress summaries/counts, due-review and bookmark lists, recommendations, and catalogue technology/topic lists.
- Preserved historical progress, bookmarks and quiz records; deactivation only removes the affected content from public learner surfaces. Updated service call sites and publication-visibility unit tests for the new repository methods.
- Commit: `bc0c2d18f2ab5d83a4edd78c6af41af42937f281`.
- Static call-site review completed. No tests, builds or runtime query validation were run; changes remain IMPLEMENTED_UNVERIFIED.

- Latest automatic push workflows for the active-hierarchy change and its documentation checkpoint were rechecked. Codivara CI #1200 (ID `46057467991`) and supply-chain #1004 (ID `46057468026`) on head `fa0f0efe9a7ed54bb9ee9222c81d643654865214` failed without step data; Docker integration was skipped. This does not establish a source-level test failure; no test or scan result was produced.


## 2026-11-28 — Quiz lifecycle and learner dashboard query efficiency

- Reviewed quiz start/submit DTOs and lifecycle service. Found that quiz start legitimately returns fewer questions than requested when the eligible published MCQ pool is smaller, while submit DTO validation previously required at least three answers. This made one- or two-question rounds impossible to submit.
- Relaxed only the request map minimum from 3 to 1. Server-side exact key-set matching against persisted session question IDs remains mandatory; null option values still represent unanswered questions. Commit: `14ee4d586cffd6fe91905f6c9e4d0af28b86a981`.
- Reviewed dashboard and progress summary aggregation. They previously loaded every due progress entity and every visible bookmark entity solely to obtain collection sizes. Added JPQL aggregate count queries scoped to published questions in the full active catalogue hierarchy, and switched dashboard/progress summary to use counts instead of materializing collections.
- Updated publication-visibility service tests to assert aggregate count repository calls.
- Added `docs/production-readiness/QUIZ_LIFECYCLE_AUDIT.md` documenting existing session ownership, expiry, replay, answer-option validation and remaining integration checks.
- Commit: `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131`.
- Static review only. Tests, builds, database query validation and concurrency tests were not run; all new/changed code remains IMPLEMENTED_UNVERIFIED.


- Automatic workflow recheck after the code commit: Codivara CI run #1203 (ID `46063549486`) and supply-chain run #1007 (ID `46063549321`) both failed on head `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131`. The five CI jobs returned no step data (`steps: null`); Docker integration was skipped. No tests or scans are evidenced as executed. Root cause remains unresolved.


## 2026-11-28 — Concurrency-safe bookmark creation

- Replaced `existsByUser_IdAndQuestion_Id` followed by `save` in `LearningService.addBookmark` with one native MySQL `INSERT IGNORE` operation. The existing unique `(user_id, question_id)` constraint now atomically handles duplicate and simultaneous save requests; the published-question authorization/visibility lookup remains in place.
- Commit: `5850a660a7cac0fc6978ac24afd9ba3cfa916cea`.
- No tests, builds, MySQL execution or concurrent-request verification were run. The native statement remains IMPLEMENTED_UNVERIFIED pending disposable-MySQL validation.


- Hosted recheck after bookmark implementation commit: Codivara CI #1206 (ID `46063825253`) and supply-chain #1010 (ID `46063825595`) failed with empty step data; Docker integration and dependency review were skipped. No source tests/builds/security scans are evidenced as executed; runner/startup cause remains unconfirmed.


## 2026-11-28 — Serialize learner progress updates

- Found a first-write concurrency race in `LearningService.updateProgress`: two concurrent updates for one account/question could both see no row and race on the unique `(user_id, question_id)` constraint.
- Added a pessimistic write-lock query on the authenticated account row, using its primary key, and made progress updates acquire that lock before reading or inserting the progress row. This serializes all progress writes for one account and covers the missing-child-row case. The service now reads existing progress once and calculates the next review time from a single captured timestamp.
- Added regression coverage for the locked account path and single progress lookup.
- Commit: `e0aa704b5055b270605e91d9463ab2c6364c06d9`.
- No tests/builds/MySQL or concurrent-request checks were run. Source change remains IMPLEMENTED_UNVERIFIED pending disposable-MySQL verification.

- Hosted recheck on parent code head `a26b55d7e9f7e7bf41673d5e6e72ee3485b0d7c4`: Codivara CI #1208 (ID `46063905638`) and supply-chain #1012 (ID `46063905666`) again returned empty step data; Docker integration and dependency review were skipped. No test/build/scan execution is evidenced.

- Hosted recheck for progress implementation commit `e0aa704b5055b270605e91d9463ab2c6364c06d9`: Codivara CI #1209 (ID `46064267180`) and supply-chain #1013 (ID `46064267178`) failed without step data; Docker integration and dependency review were skipped. No source test/build/scan execution is evidenced.
