# Codivara production-readiness implementation status

**Last reconciled:** 2026-11-27  
**Working branch:** `production/readiness-hardening`  
**Latest implementation:** JWT account-wide session revocation and auth-context logout integration  
**Overall:** IN PROGRESS — NOT PRODUCTION READY

This ledger distinguishes repository assets, source-level observations, automated test evidence and live-environment evidence. No tests were run for the JWT/session change batch, at the user's request.

## Summary

| Area | Status | Current evidence / gap |
|---|---|---|
| Production network topology | IMPLEMENTED_UNVERIFIED | Production Compose overlay and Nginx topology guide exist; no real host/firewall/TLS verification |
| Production configuration guard | IMPLEMENTED_UNVERIFIED | Guard rejects weak/known-local production credentials and unsafe origins; local tests passed in the previous verification snapshot |
| CI pipeline | BLOCKED_RUNNER | Prior candidate jobs failed before executing steps; investigate GitHub-hosted runner allocation/account status rather than weakening workflows |
| Supply-chain pipeline | BLOCKED_RUNNER | Prior candidate security job did not reach a scan step; no scan result is available |
| Browser accessibility automation | IMPLEMENTED_UNVERIFIED | Prior run exists on an earlier commit; axe incomplete items need human disposition |
| Backend/core learner flows | IN_PROGRESS_AUDIT | Route-to-service-to-repository integration and real user journeys still need systematic verification |
| Authentication/authorization | IMPLEMENTED_UNVERIFIED | JWT validation and DB-backed roles remain; V48 adds token-version revocation, authenticated account-wide logout, frontend logout integration and regression tests. Tests and migration have not been run |
| Database migrations | IMPLEMENTED_UNVERIFIED | Flyway enabled, Hibernate schema mode is validate and migrations are additive; V48 is pending local upgrade-path verification |
| Backup/restore | NOT_STARTED | No successful isolated restore evidence in this working audit |
| Observability/logging | IN_PROGRESS_AUDIT | Actuator health probes and metrics are configured; log redaction, actionable alerting and operations evidence need review |
| Dependency/container security | IN_PROGRESS_AUDIT | Prior local npm audit reported zero vulnerabilities; hosted Trivy workflow did not reach a scan step in the latest observed run |
| Content publication safety | IMPLEMENTED_UNVERIFIED | Public learning-content queries inspected to filter records to PUBLISHED; editorial/licensing review remains incomplete |
| Public coding judge | EXTERNAL_BLOCKED | Must remain disabled until live gVisor/CNI/cluster hostile-workload certification and approval |
| Production hosting | EXTERNAL_BLOCKED | Requires approved host, DNS, TLS, secret manager, firewall and operator verification |
| Git branch protection | EXTERNAL_BLOCKED | Repository owner must configure/review branch rules; no changes made |
| Final ZIP | DEFERRED | Create only from an accepted release candidate after agreed readiness gates |

## Authentication source audit

- `JwtService` issues HS256 tokens, compares signatures in constant time, requires a 32-byte UTF-8 signing secret, validates algorithm/type, identity, timestamps and a maximum 24-hour lifetime. New tokens include the database-backed session version.
- `JwtAuthenticationFilter` resolves the account from MySQL on every request and rejects missing/disabled accounts, mismatched identity, unsupported roles and stale session versions. Authorization uses the current database role, not the token role.
- `AuthService` normalizes email with `Locale.ROOT`, rejects BCrypt inputs over 72 UTF-8 bytes for both registration and login, and now atomically increments the account token version during logout.
- `POST /api/auth/logout` is authenticated and returns 204. It invalidates all access tokens for the account across devices. There is no refresh-token or per-device session API.
- Frontend logout attempts server revocation, then always removes the current browser's token and cached identity. Access tokens remain in localStorage; this is an acknowledged XSS-sensitive design choice, not a solved risk.
- V48 is additive. Existing tokens without a `ver` claim will be rejected after rollout, so users must sign in again.
- Regression tests were updated for JWT version claims, expired/future tokens, disabled accounts, role changes, identity mismatch, stale session version and logout. **No test cases were run for this change batch.**

## Prior evidence (not evidence for this commit)

- On 2026-11-26, the user reported 113 backend tests passing and 13 frontend tests passing, TypeScript/build passing, and npm audit reporting zero vulnerabilities. These results predate the JWT/session changes in this branch.
- The Nginx static contract validator previously passed 22/22 checks. That validator does not prove Nginx runtime syntax or live 429 behavior.
- Hosted GitHub Actions candidate runs previously failed before steps started; no current CI outcome is asserted here.

## Next local verification

Run the consolidated backend and frontend checks after pulling this branch. Include Flyway upgrade validation against a disposable local database, auth logout integration, and stale-token rejection. Do not use a production database for migration experiments. Do not run destructive Docker volume commands.

## Explicitly not claimed

No tests or builds were run for this change batch. No Flyway migration was executed. No production host, DNS, TLS, WAF, Kubernetes/gVisor, backup restore, content publication, branch protection, merge or deployment is claimed.
