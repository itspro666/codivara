# Codivara — mandatory AI/developer instructions

**Before doing any Codivara work, read `docs/PRODUCTION_READINESS_MASTER_CHECKLIST.md`. Do this automatically at the start of every task/session; do not wait for the user to remind you.** The checklist is the single source of truth for release requirements, completed work, evidence, blockers and the next task.

## Required workflow

1. Read `docs/PRODUCTION_READINESS_MASTER_CHECKLIST.md` before planning, editing, reviewing or running commands.
2. Fetch the latest commit on the active working branch and inspect the latest relevant GitHub Actions run. Do not rely on stale conversation notes.
3. Select the next open task whose dependencies are satisfied. Check current code, history and CI evidence first so completed work is not repeated.
4. Implement only that task (or a tightly related finite batch). Do not invent unrelated features or restart closed workstreams.
5. Verify the change with the narrowest meaningful tests. Never claim a check passed without actual output/evidence.
6. **Before finishing any task, update the master checklist yourself whenever a requirement was completed, partially completed, newly blocked, or materially changed.** Mark `[x]` only when its acceptance criteria are met and include dated evidence (commit, CI run, test/report, approval or deployment reference). Use `[BLOCKED]` for external dependencies and state exactly who/what is needed. Leave incomplete items `[ ]`. Do not wait for the user to ask.
7. Commit checklist updates with the implementation/documentation change when possible. If no repository write is possible, explicitly report that the checklist could not be updated and why.
8. Finish by reporting the exact completed item, evidence, remaining blockers and next open task.

## Non-negotiable safeguards

- Never open, read, print, inspect, upload, copy, modify or disclose any `.env` file. Treat all `.env*` files as strictly off-limits.
- Never merge/push to `main`, create/approve/merge a PR, or change branch protections without explicit owner authorization.
- Keep `JUDGE_ENABLED=false`; do not enable public code execution/judge until every live Kubernetes/gVisor/CNI hostile-workload certification gate is evidenced and an accountable administrator explicitly approves activation.
- Keep unapproved learning content and testcase candidates unpublished. Never bulk-publish drafts.
- Preserve authentication, account isolation, hidden-test privacy, source-code privacy, quotas and fail-closed runner behavior.
- Preserve user data and historical migrations. Do not run destructive database/volume commands without explicit authorization.
- Do not claim deployment, tests, reviews, approvals or security certification that have not actually happened.
- Do not create competing roadmaps/checklists. Update the master checklist.

## Scope and precedence

These instructions apply to every AI agent and developer working in this repository. The master checklist supplies task status and release criteria; detailed technical references are linked from it. If instructions conflict, preserve security and data-safety constraints and ask the owner before taking an irreversible or approval-sensitive action.
