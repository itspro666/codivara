# Next-agent handoff — Codivara production readiness

**Updated:** 2026-11-26  
**Project:** `itspro666/codivara`  
**Current working branch:** `production/readiness-hardening`  
**Branch was created from:** `release/browser-acceptance-gate` at `e85cb5611b5a34906355326b247e6471b7f6c92b`  
**Do not assume this is GitLab-authoritative.** GitLab is the project's authoritative repository; GitHub is currently the accessible staging/source workspace. No GitLab connector was available during this session.

## Start here every session

1. Confirm repository and branch:
   ```bash
   git status --short --branch
   git branch --show-current
   git rev-parse HEAD
   ```
2. Read this folder:
   - `docs/production-readiness/README.md`
   - `docs/production-readiness/IMPLEMENTATION_STATUS.md`
   - `docs/production-readiness/MASTER_PLAN.md`
   - `docs/production-readiness/ACCEPTANCE_CRITERIA.md`
   - `docs/production-readiness/CHANGELOG.md`
3. Confirm current PRs, branch heads and latest workflow results before relying on this handoff's dated evidence.
4. Work only on `production/readiness-hardening` or a clearly named child branch. Do not push to `main`.
5. Choose the highest-priority independent task that can be completed and verified in this session. Do not spend a whole session on one low-impact polish item; make bounded progress across the highest-value blockers.

## First engineering task

**Inspect and diagnose the current CI failures before broad refactoring.**

- Re-fetch current `main` and candidate branch workflow status.
- Inspect workflow YAML and exact failed step logs.
- Compare the current candidate head with the commit associated with each previous green run.
- Identify whether the failure is code, workflow configuration, flaky integration, environment or missing external service.
- Fix the common root cause once, add/adjust a regression check, and run only the affected checks plus the required final candidate CI.
- Record exact commands, commit SHA, run ID, job names and result. Never guess a failure cause from a red badge.

Then continue with a practical source-to-test audit of the critical user journeys: registration/login → learner dashboard → language catalogue/content → practice/quiz → progress/bookmarks/revision → admin review and authorization. Map each route/API to controller/service/repository/migration/tests and fix broken integrations in priority order.

## Project status at handoff

- Production readiness is NOT COMPLETE.
- Production overlay and network/TLS documentation already exist.
- Browser/axe automation already exists; prior five-job run #86 passed on commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c`, but this does not prove the current candidate head is green. Human review of axe incomplete items remains open.
- Earlier `main` run #138 (ID `44602987782`) was reported failed on commit `de7da43d51219d5f337024708b81e3234edda464`. Recheck it and inspect logs before action.
- Earlier successful five-job evidence exists for `ci/fix-first-run-failures` run #56 (ID `44068135113`) and `feature/futuristic-learning-workspace` run #175 (ID `44614679181`); these are branch-specific historical results.
- All 540 initial learning-library records remain DRAFT / NOT_PUBLISHED; source/editorial/licensing and code execution review is incomplete.
- The public coding judge must remain disabled. Real Kubernetes/gVisor/CNI hostile-workload certification is not established.
- Backup restore, actual production DNS/TLS/firewall verification and operational alerting evidence remain outstanding.
- DSA question authoring is PAUSED. Do not create or validate new DSA problem content until the user explicitly resumes it.
- PRs #1, #2 and #3 were open/draft/unmerged in the repository snapshot. Recheck current state; do not merge without approval.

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
./mvnw test
# or the repository's documented Maven wrapper/command

# Docker Compose static validation (no .env inspection)
docker compose config --quiet
```

Do not blindly run every command if its working directory, scripts or dependencies differ. Do not print environment variables or .env contents. Do not use real user data for destructive or migration experiments. Use isolated disposable test databases/volumes only.

## End-of-session requirements

- Update `IMPLEMENTATION_STATUS.md` with honest states and evidence.
- Append meaningful changes and verification to `CHANGELOG.md`.
- Update this handoff with exact branch, commit, latest CI and the single best next starting point.
- Keep unfinished items and external blockers visible.
- No intermediate ZIPs. The final ZIP is created only after the agreed readiness gates, from the latest accepted GitHub source revision, excluding secrets, certificates and runtime data.
