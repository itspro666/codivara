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
