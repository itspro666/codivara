# Next-agent handoff — Codivara production readiness

**Updated:** 2026-11-26  
**Project:** `itspro666/codivara`  
**Current working branch:** `production/readiness-hardening`  
**Latest recorded head:** `3487ce3eaec40b3efd3586c66fc09586f79bfe1a`  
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
5. Choose the highest-priority independent task that can be completed and verified in this session. Avoid a narrow multi-day polish loop; move across backend, frontend, database, CI and operational gaps where practical.

## First engineering task — diagnose CI evidence gap

Latest recorded candidate CI run:
- Workflow: Codivara CI run #1153, ID `45683905100`
- Head: `3487ce3eaec40b3efd3586c66fc09586f79bfe1a`
- Four jobs failed; Docker integration was skipped.
- Job metadata returned empty step lists; job log downloads returned BlobNotFound.
- Supply-chain run #957, ID `45683905087`, also failed on the same head; its logs have not been diagnosed.

Do not assume source failure, runner outage or workflow bug from these facts alone. Open the exact run in GitHub Actions UI or query it again. If logs are permanently unavailable, produce one fresh run from the candidate after a meaningful change, inspect the run's jobs/steps/logs, and record the exact first failing step. Do not rerun unrelated green jobs.

## First code-audit targets

The static source inspection identified these concrete review targets:

1. `backend/src/main/java/com/backendatlas/content/LearningContentController.java` and `LearningContentService.java`: the security matcher permits `/api/learning-content/**` anonymously. Prove at repository/service level that only approved published records are returned and DRAFT/IN_REVIEW data cannot leak.
2. `backend/src/main/java/com/backendatlas/auth/AuthService.java` and auth DTOs: registration creates a user and issues a JWT immediately; review validation, password policy, abuse/rate limiting and generic error behavior. Do not add email verification or change auth UX without checking existing product contract.
3. `backend/src/main/java/com/backendatlas/security/JwtService.java`, `JwtAuthenticationFilter.java`, `frontend/src/lib/api.ts` and `AuthContext.tsx`: verify token expiry, invalid-token handling, account disable/revocation behavior, and localStorage/Bearer threat controls. Do not casually redesign cookies/CSRF.
4. Critical learner journey mapping: `App.tsx` route → frontend API client → controller → service → repository → migration → tests. Prioritize login/dashboard/catalogue/content/practice/quiz/progress/bookmarks/admin.
5. Production Compose, actuator access and logs: verify required settings fail closed, public ports are restricted, health is meaningful, and logs redact credentials/tokens/OTP/source/hidden-test material.

Then proceed with the bounded priorities in `MASTER_PLAN.md`.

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
- PRs #1, #2 and #3 were open/draft/unmerged in the snapshot. Recheck current state; do not merge without approval.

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
# Frontend
npm ci
npm run typecheck
npm run build

# Backend
mvn --batch-mode --no-transfer-progress verify

# Docker Compose static validation (without inspecting any .env file)
docker compose -f docker-compose.yml -f docker-compose.production.yml config --quiet
```

Check the actual scripts and working directories before running commands. Do not blindly run every command. Do not print environment variables or .env contents. Do not use real user data for destructive or migration experiments. Use isolated disposable test databases/volumes only.

## End-of-session requirements

- Update `IMPLEMENTATION_STATUS.md` with honest states and evidence.
- Append meaningful changes and verification to `CHANGELOG.md`.
- Update this handoff with exact branch, commit, latest CI and the single best next starting point.
- Keep unfinished items and external blockers visible.
- No intermediate ZIPs. The final ZIP is created only after the agreed readiness gates, from the latest accepted GitHub source revision, excluding secrets, certificates and runtime data.
