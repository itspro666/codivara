# Codivara production-readiness acceptance criteria

Use this as a release gate, not as a wish list. A criterion is accepted only when its evidence is recorded and tied to the exact candidate commit/environment.

## A. Core application

- [ ] Clean local start from documented instructions succeeds without manual database repair.
- [ ] Registration, login, logout, token expiry/invalid token and protected-route redirect work.
- [ ] USER cannot access ADMIN endpoints or UI by changing the browser route or calling APIs directly.
- [ ] Disabled accounts are rejected; account-scoped progress/bookmarks/history cannot cross users.
- [ ] Core learner workflows (catalogue, learning content, quizzes/practice, progress, bookmarks/revision and relevant analytics) work end-to-end.
- [ ] Admin workflows enforce server-side role checks and do not bypass review/publication policy.
- [ ] Critical API validation and error responses are stable and do not leak stack traces, secrets or internal details.
- [ ] Frontend handles loading, empty, error, expired-session and unauthorized states.
- [ ] No critical/high severity defect remains unresolved without explicit documented risk acceptance.

## B. Database and data safety

- [ ] A clean MySQL 8.4 database can be migrated from zero to the candidate schema.
- [ ] An upgrade rehearsal from a representative pre-release schema completes without editing historical migrations.
- [ ] Migration failure is visible and does not leave the app falsely healthy.
- [ ] Important learner/account records have appropriate indexes, constraints and account ownership.
- [ ] Automated backup procedure is documented, encrypted where supported, access controlled and stored independently of the primary database host.
- [ ] A backup has been restored to an isolated disposable database and schema plus representative records verified.
- [ ] No destructive command or volume cleanup was run against user data.

## C. Security and configuration

- [ ] Production startup fails closed when required secrets/settings are absent or weak.
- [ ] No secrets, tokens, OTPs, private user data, source submissions or hidden tests are emitted in logs.
- [ ] JWT signing configuration, CORS allow-list, trusted proxy and security headers are reviewed.
- [ ] Authentication endpoints and expensive endpoints have appropriate rate/abuse controls.
- [ ] Authorization is enforced server-side at every protected operation.
- [ ] Dependency and container image findings are scanned and triaged; critical exploitable issues are fixed or explicitly blocked.
- [ ] The production Compose model publishes only the intended loopback frontend endpoint; backend, MySQL, Redis and Kafka are not host-public.
- [ ] Public judge remains disabled until the separate runner criteria pass.

## D. CI and release

- [ ] Candidate branch has all required CI jobs green on its exact head commit.
- [ ] Backend tests, frontend typecheck/build, migration/schema checks, security checks and Docker/browser integration are included where applicable.
- [ ] At least one real-browser critical journey passes against the running application, not mocked API responses.
- [ ] Browser accessibility findings are reviewed; automated axe incomplete results are not silently treated as passes.
- [ ] Release artifact/image is traceable to source commit and immutable digest.
- [ ] Deployment and rollback steps are documented and rehearsed in a non-production environment.
- [ ] `main` is protected with required reviews/checks before a normal production release; if unavailable, record the explicit risk.
- [ ] No merge, deployment, content publication or judge activation occurs without user approval.

## E. Operations

- [ ] Health/readiness endpoints distinguish application health from required dependency health.
- [ ] Logs are structured enough to diagnose failures and redact credentials, tokens, OTPs, user source code and hidden test data.
- [ ] Critical service/dependency failures produce actionable diagnostics or alerts.
- [ ] Runbooks cover startup, shutdown, migrations, backup, restore, rollback, common failures and incident response.
- [ ] A realistic baseline load/smoke test is recorded with hardware/environment and limits.
- [ ] Recovery assumptions and acceptable data-loss window are documented for this project.

## F. Learning content

- [ ] All unreviewed educational content remains DRAFT / NOT_PUBLISHED.
- [ ] Source claims are checked against the exact source section and version.
- [ ] Tutorial and interview records receive their own review; reference review is not reused as blanket approval.
- [ ] Code examples have actual pinned-toolchain execution evidence before code-bearing content can be published.
- [ ] Copyright/licensing and attribution checks are complete before publication.
- [ ] Publication is performed only by the authorized admin after all gates pass.

## G. Public judge (separate high-risk release)

- [ ] Dedicated cluster/worker pool and real gVisor `runsc` runtime are verified.
- [ ] Restricted RBAC/PSA, namespace isolation, quotas, default-deny egress and CNI enforcement are tested.
- [ ] Runner credentials are held outside execution pods and are rotatable.
- [ ] Hostile tests cover privilege escalation, host/filesystem access, metadata, service-account access, network/DNS, cross-tenant access and resource exhaustion.
- [ ] Per-testcase isolation, hidden-test confidentiality, cancellation, timeout, cleanup and failure recovery are demonstrated.
- [ ] Readiness checks fail closed; load/soak testing and independent security review pass.
- [ ] Explicit approval is recorded before changing `JUDGE_ENABLED` from false.

## Release decision

- **Core Learning Platform:** all applicable A–F gates pass, with external items either satisfied or explicitly excluded from the stated portfolio/demo deployment scope.
- **Full Coding Platform:** Core gates plus every G gate pass and the user/admin explicitly approves activation.
- **Production deployment:** additionally requires approved host, DNS/TLS, firewall, secrets, backups, monitoring and a go/no-go decision.

A green CI workflow alone is not a production-readiness decision.
