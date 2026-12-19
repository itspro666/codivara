# Next-agent handoff — Codivara production readiness

**Updated:** 2026-11-28  
**Project:** `itspro666/codivara`  
**Current working branch:** `production/readiness-hardening`  
**Latest branch head:** `e0aa704b5055b270605e91d9463ab2c6364c06d9`  
**Latest code change:** account-row locking to serialize concurrent progress updates (not run)
**Branch base:** `release/browser-acceptance-gate` at `e85cb5611b5a34906355326b247e6471b7f6c92b`  
**Authority note:** GitLab is the project's authoritative repository; GitHub is the accessible staging/source workspace. No GitLab connector was available during this session.

## Start here every session

1. Confirm repository and branch:
   ```bash
   git status --short --branch
   git branch --show-current
   git rev-parse HEAD
   ```
2. Read:
   - `docs/production-readiness/README.md`
   - `docs/production-readiness/IMPLEMENTATION_STATUS.md`
   - `docs/production-readiness/MASTER_PLAN.md`
   - `docs/production-readiness/ACCEPTANCE_CRITERIA.md`
   - `docs/production-readiness/CHANGELOG.md`
3. Confirm current PRs, branch heads, branch protection and latest workflow results before relying on this dated handoff.
4. Work only on `production/readiness-hardening` or a clearly named child branch. Never push to `main`.
5. Choose the highest-priority independent task that can be completed and verified in this session. Avoid a narrow multi-day polish loop; make bounded progress across backend, frontend, database, CI and operational gaps where practical.

## Current implementation checkpoint

- A repository-wide GitHub tree scan completed at this branch snapshot: 1,881 tracked paths, including 197 backend, 62 frontend, 31 runner, 1,168 content, 235 documentation and 163 script entries (top-level path counts; directory entries are included).
- Read the architecture, README, production-readiness plan/status/handoff/acceptance criteria, deployment/operations docs, CI/security workflows, Compose files, Nginx examples and key backend/frontend authentication/security modules.
- Added `RequestCorrelationIdFilter` and focused tests. It generates a UUID server-side, ignores any client-provided `X-Request-Id`, returns the generated ID, places it in MDC for logs, and restores thread-local MDC state after the request. `application.yml` now includes the request ID in the log level pattern.
- Commit `14ee4d586cffd6fe91905f6c9e4d0af28b86a981` fixes short-pool quiz submission: the DTO now accepts 1–30 answers, while service exact-set validation remains. Commit `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131` replaces collection materialization in dashboard/progress summary with aggregate JPQL counts for due public progress and visible bookmarks, and updates the publication-visibility service tests. Added `docs/production-readiness/QUIZ_LIFECYCLE_AUDIT.md`. All remain unverified. Commit `4c4146097097c61cda9dee6ebff44daae042d533` hardens quiz duration accounting using server timestamps (0–7,200 seconds) with three unit tests. Commit `bc0c2d18f2ab5d83a4edd78c6af41af42937f281` makes learner catalogue/question/progress/bookmark/recommendation visibility require the full active language → technology → topic hierarchy, while preserving historical rows. The public repository methods were renamed and all identified call sites plus publication-visibility unit tests were updated. No tests, builds, migrations, Docker commands or runtime checks were run.
- Preserve the previously reported local untracked `frontend/package-lock.json`; do not overwrite or discard it.

## Next task: verify learner query correctness and continue learner-flow audit

- Quiz lifecycle static audit now covers session ownership, expiry, replay, answer-set matching, option ownership and server-measured duration. Remaining: database-backed tests for 1–2 question pools and concurrent duplicate submission; confirm JPQL active-hierarchy and aggregate count queries against MySQL.
- Continue mapping dashboard, progress, bookmarks and revision flows through controller/service/repository/migrations. Add focused regression tests for any concrete defect found.
- Recheck GitHub Actions runner allocation and log retrieval; the latest run documented below predates the newest commit.

Latest candidate runs rechecked 2026-11-28:
- Codivara CI run #1200, ID `46057467991`, head `fa0f0efe9a7ed54bb9ee9222c81d643654865214`: four jobs failed with no step data; Docker integration was skipped.
- Supply-chain run #1004, ID `46057468026`, same head: security job failed with no step data.
- The GitHub connector returned `steps: null` and no runner metadata. There is no evidence that tests or scans executed. Exact root cause remains unknown.
- CI run #1158 had four failed jobs and one skipped integration job. All failed jobs had blank runner names, empty step arrays, and completed in about two seconds. Job-log downloads returned BlobNotFound.
- Supply-chain run #962 also had no runner name/steps; no scan actually ran.

This points to a hosted runner allocation/startup or GitHub account/service issue, but the exact cause is not established. Inspect repository Actions settings, account/billing/runner availability and GitHub's current Actions status. Do not change CI security policy or weaken required jobs to hide this. Recheck the current candidate head's workflow runs read-only. Do not change workflow policy or weaken gates. Keep tests/builds paused until the agreed implementation work is complete; when verification is authorized, inspect real step logs.

A small backend hardening change is already on this branch:
- `AuthService.login` now rejects passwords over BCrypt's 72 UTF-8 byte limit before user lookup, matching registration behavior and preventing BCrypt's silent input truncation.
- `AuthServiceTest` adds tests for rejecting over-limit multibyte login input and accepting the exact 72-byte boundary.
- These tests are **not yet verified** because hosted jobs did not start. Run the focused test and then the backend suite once an executable runner is available.

## Next code-audit targets

1. `LearningContentController.java` and `LearningContentService.java`: anonymous content endpoints use server-side `PUBLISHED` filters in inspected queries. Add/retain integration tests proving DRAFT/IN_REVIEW records are never returned through any public list, detail or related-content path.
2. `AuthService.java` and auth DTOs: registration creates a user and issues a JWT immediately. Review validation, abuse/rate limiting and generic error behavior. Do not add email verification or change auth UX without checking the existing product contract.
3. `JwtService.java`, `JwtAuthenticationFilter.java`, `frontend/src/lib/api.ts` and `AuthContext.tsx`: verify token expiry, invalid-token handling, account disable/revocation behavior and localStorage/Bearer threat controls. Do not casually redesign cookies/CSRF.
4. Critical learner journey mapping: `App.tsx` route → frontend API client → controller → service → repository → migration → tests. Prioritize login/dashboard/catalogue/content/practice/quiz/progress/bookmarks/admin.
5. Production Compose, actuator access and logs: verify required settings fail closed, public ports are restricted, health is meaningful, and logs redact credentials/tokens/OTP/source/hidden-test material.

## Project status at handoff

- Production readiness is NOT COMPLETE.
- Production Compose overlay, Nginx topology example and operations/security runbooks already exist; actual live deployment/recovery evidence does not.
- Browser/axe automation exists. Prior five-job run #86 passed on commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c`; it does not prove current candidate head is green. Human review of axe incomplete items remains open.
- Earlier `main` run #138 (ID `44602987782`) failed on commit `de7da43d51219d5f337024708b81e3234edda464`; recheck live status.
- Earlier successful five-job evidence exists for `ci/fix-first-run-failures` run #56 (ID `44068135113`) and `feature/futuristic-learning-workspace` run #175 (ID `44614679181`); these are historical branch-specific results.
- All 540 initial learning-library records remain DRAFT / NOT_PUBLISHED; source/editorial/licensing and code execution review is incomplete.
- Public coding judge must remain disabled. Real Kubernetes/gVisor/CNI hostile-workload certification is not established.
- Backup restore, actual production DNS/TLS/firewall verification and actionable operational alerting evidence remain outstanding.
- GitHub API showed `main` unprotected at this snapshot. Do not change repository settings without explicit authorization.
- DSA question authoring is PAUSED. Do not create or validate new DSA problem content until the user explicitly resumes it.
- PRs #1, #2 and #3 were open/draft/unmerged in the earlier snapshot. Recheck current state; do not merge without approval.

## Hard safety rules

- Never open, read, print, upload, edit, or disclose any `.env` file. Do not use commands that recursively print hidden files or dump environment contents.
- Never run `docker compose down -v`, delete database volumes, reset user data, or alter the user's local database as a shortcut.
- Keep migrations additive. Do not edit historical migrations without a demonstrated, reviewed reason.
- Do not enable `JUDGE_ENABLED`, expose runner endpoints publicly, or treat static runner validation as live sandbox certification.
- Do not publish content or promote DRAFT records.
- Do not merge to `main`, deploy production, approve PRs or change release settings without explicit user authorization.
- Do not invent test outcomes, external approvals, scan reports, backup evidence or production-host facts.
- Avoid broad dependency upgrades/refactors unless an actual issue requires them.

## Commands and verification

Use repository-defined scripts/workflows first. Typical safe local checks, after inspecting their scripts and required services:

```bash
# Backend focused regression and full suite
cd backend
mvn --batch-mode --no-transfer-progress -Dtest=AuthServiceTest test
mvn --batch-mode --no-transfer-progress verify

# Frontend (from frontend directory)
npm ci
npm run typecheck
npm run build

# Production Compose static validation (without inspecting any .env file)
docker compose -f docker-compose.yml -f docker-compose.production.yml config --quiet
```

Check actual scripts and working directories before running commands. Do not blindly run every command. Do not print environment variables or .env contents. Do not use real user data for destructive or migration experiments. Use isolated disposable test databases/volumes only.

## End-of-session requirements

- Update `IMPLEMENTATION_STATUS.md` with honest states and evidence.
- Append meaningful changes and verification to `CHANGELOG.md`.
- Update this handoff with exact branch, commit, latest CI and the single best next starting point.
- Keep unfinished items and external blockers visible.
- No intermediate ZIPs. The final ZIP is created only after the agreed readiness gates, from the latest accepted GitHub source revision, excluding secrets, certificates and runtime data.


## Latest checkpoint — 2026-11-28

- Branch head: `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131`.
- Quiz submit request now accepts one answer for short published pools; exact persisted question-set matching remains enforced.
- Dashboard and progress summary use aggregate counts for due public progress; dashboard uses an aggregate count for public bookmarks. These avoid loading potentially large collections solely to calculate counts.
- `LearningServicePublicationVisibilityTest` updated for aggregate count methods.
- `docs/production-readiness/QUIZ_LIFECYCLE_AUDIT.md` records static lifecycle findings.
- No tests, builds, MySQL query validation, migrations, Docker/runtime checks or hosted CI results are claimed for this checkpoint.
- Best next step: complete learner-flow source audit, then run consolidated backend/frontend verification on the user's Windows clone and add disposable-MySQL integration coverage. Keep all existing safety constraints.


- Hosted recheck for code head `c8c747e2c152489cd4ccb8c7e3bfb55ac8902131`: Codivara CI #1203 (ID `46063549486`) and supply-chain #1007 (ID `46063549321`) failed. The five CI jobs reported `steps: null`; Docker integration was skipped. No test or scan execution is evidenced. Root cause remains unknown.


## Latest checkpoint — 2026-11-28 bookmark concurrency

- Current branch head: `5850a660a7cac0fc6978ac24afd9ba3cfa916cea`.
- `LearningService.addBookmark` now delegates to a single native MySQL `INSERT IGNORE` repository operation after the existing published-question lookup. This closes the check-then-insert race using the existing unique `(user_id, question_id)` constraint and preserves idempotent repeated-save behavior.
- No tests, builds, MySQL execution, migrations, Docker/runtime checks or concurrency tests were run. The native SQL requires verification against the disposable MySQL test database.
- Next audit focus: progress updates have a similar first-write race against `uk_progress_user_question`; assess a transaction-safe approach without changing review scheduling semantics. Also batch-load progress/bookmark state for list rendering if a concrete N+1 impact can be established. Keep timezone semantics unchanged unless product requirements define a timezone.


## Hosted workflow recheck — 2026-11-28

- Bookmark code commit `5850a660a7cac0fc6978ac24afd9ba3cfa916cea` triggered Codivara CI #1206 / ID `46063825253` and supply-chain #1010 / ID `46063825595`.
- All four CI validation jobs had `steps: null`; Docker integration was skipped. The supply-chain security job also had `steps: null`; dependency review was skipped. No tests/builds/scans are evidenced as executed. Do not weaken workflows; continue source audit and plan local disposable-MySQL verification.


## Latest checkpoint — 2026-11-28 progress concurrency

- Current branch head: `e0aa704b5055b270605e91d9463ab2c6364c06d9`.
- `LearningService.updateProgress` now obtains a pessimistic write lock on the account row (by primary key) before reading/inserting `question_progress`. This prevents two concurrent first-time updates for the same account from racing on the unique `(user_id, question_id)` constraint. It also removes the duplicate progress lookup and derives review scheduling from one captured `LocalDateTime`.
- Added a service-level regression test asserting the locked-user path and one progress lookup. No tests/builds/MySQL or concurrent-request checks were run.
- Latest push workflows for the parent code head: Codivara CI #1208 / ID `46063905638`; supply-chain #1012 / ID `46063905666`. Jobs again had no step data; Docker integration and dependency review skipped. No tests/scans are evidenced.
- Next: audit and reduce N+1 state lookups in due-review/bookmark lists with batch repository queries if they can preserve the active hierarchy and ordering. Recheck study-plan date semantics against explicit product requirements; V34 documents server-local activity dates, so do not silently change timezone behavior. Then finish the remaining learner journey mapping before requesting the planned consolidated local verification.


- Rechecked workflows for progress code commit `e0aa704b5055b270605e91d9463ab2c6364c06d9`: Codivara CI #1209 / ID `46064267180` and supply-chain #1013 / ID `46064267178`. Jobs again returned `steps: null`; Docker integration and dependency review were skipped. No tests/builds/scans are evidenced as executed.
