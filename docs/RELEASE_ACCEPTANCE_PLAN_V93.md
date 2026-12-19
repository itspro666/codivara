# Codivara — Release acceptance plan (V93–V98)

**Working baseline:** `ci/fix-first-run-failures` at `24e0bf0445823d9b100177ae2dd94bb8df7ed84c`  
**Hosted baseline:** GitHub Actions run #56, completed successfully on 2026-11-17  
**Scope:** Close the remaining external acceptance gates. Session 1 implementation remains closed; this plan does not authorize feature expansion, publishing content, enabling the judge, or deploying production.

## 1. Verified implementation evidence

Run #56 completed all five CI jobs successfully:

| CI job | Evidence |
|---|---|
| Frontend TypeScript and production build | TypeScript project typecheck and Vite production build passed |
| Backend Java 21 Maven verification | 111 tests passed; zero failures or errors; Maven build succeeded |
| Isolated runner protocol, toolchain and infrastructure validation | Runner unit suite and 108 static/infrastructure checks passed |
| Content structure and publication policy | V75 claim/source validator ran; content, migration, implementation and policy checks passed |
| Docker integration and security smoke tests | Fresh Docker Compose stack became healthy; integration assertions passed |

The Docker integration run verified browser-facing frontend health and security headers, registration, JWT tampering rejection, database-backed role changes, disabled-account rejection, DRAFT exclusion, source/editorial publication gates, DSA hidden-test privacy, submission-history isolation and account-scoped learner progress.

The 144 seeded DSA implementation programs passed their CI execution verifier. These results do not certify a public hostile-workload runner or approve educational content for publication.

## 2. Browser and accessibility acceptance

**V93–V98 hosted CI findings:** early attempts exposed a strict accessible-name mismatch, inline axe injection blocked by the product's intentional `script-src 'self'` CSP, and a CI-only CORS origin mismatch. The password locator was made exact, axe-core now loads as a same-origin asset, and CI allows only its actual frontend origin `http://127.0.0.1:3000`; the production HTTPS-origin guard and CSP were not weakened. Run #80 (2026-11-18) found one critical global-search ARIA issue and 57 serious dashboard contrast nodes. V95 corrected the search input to an ARIA combobox with a persistently mounted controlled listbox and darkened affected light-theme text/badge colors without changing the dark palette. V96 aligned the slash-key test with the accessible combobox. Run #84 passed all five CI jobs and the learner journeys but its trace exposed four browser-console CSP errors because the inline persisted-theme bootstrap was blocked by `script-src 'self'`. V97 moved theme initialization to `/theme-init.js` as a same-origin external asset and added an explicit persisted-dark-theme check plus a browser-console error guard. Run #86 on commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c` passed all five CI jobs. The artifact report recorded zero axe violations on all four scanned routes (anonymous login, registration, authenticated dashboard and DSA catalogue), with one `incomplete` axe item per route. The theme bootstrap returned HTTP 200 under the unchanged strict CSP; the persisted dark-theme assertion passed with zero console errors. The full browser journey passed protected-route redirect, registration, DSA navigation and slash shortcut, USER/admin boundary, logout/login with deep-link return, mobile menu open/close, zero browser-console errors and zero uncaught JavaScript errors. The dashboard screenshot and Playwright trace were retained and reviewed. The run #86 report recorded incomplete-item counts only, which was not enough detail to independently evaluate those checks. V98 adds each incomplete rule's id/impact/help, node targets and summary, and individual axe sub-check ids/messages/data to the JSON artifact. Hosted V98 verification is pending; human review of the incomplete items and all manual/external release gates remain open.

V93/V94 adds a real Chromium-based CI check against the running Docker Compose application. It uses Playwright Python 1.65.2 and axe-core 4.14.1, pinned to explicit versions. Browser traffic goes through the user-facing frontend origin; API calls are not mocked.

Automated browser journeys cover:

1. Anonymous navigation to a protected route redirects to login.
2. Login and registration controls expose accessible labels.
3. A new CI-only learner account can register and reach the dashboard.
4. Learner navigation reaches the DSA catalogue.
5. The slash-key shortcut focuses the global search control.
6. A USER account is redirected away from the admin UI.
7. Logout, login and return to a protected deep link work.
8. The labelled mobile navigation menu opens and closes.

axe-core scans the login, registration, authenticated dashboard and DSA catalogue pages for WCAG 2.0/2.1/2.2 Level A and AA rules. Critical and serious violations fail the job. Minor/moderate findings and axe incomplete checks are recorded in the report for review. CI uploads the accessibility JSON, a dashboard screenshot and Playwright trace as a run artifact.

**Acceptance boundary:** this is an automated Chromium smoke suite, not a complete cross-browser matrix or human accessibility certification. Manual keyboard-only journeys, screen-reader checks, zoom/reflow, reduced-motion review, visual inspection and assistive-technology testing remain required. axe incomplete items require human evaluation.

**Automated browser gate: PASSED on run #86** for commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c`; all five jobs succeeded, all four axe scans had zero violations, the full browser journeys completed, and the theme-bootstrap/console-error checks passed. The four axe incomplete items are not cleared: V98 is adding the underlying rule/node/check details to the report to enable a proper human review. This is an automated Chromium smoke gate, not human accessibility certification or production acceptance.

## 3. Production deployment and TLS acceptance

### Frontend dependency reproducibility — OPEN

The current release branch has no `frontend/package-lock.json` (and no `npm-shrinkwrap.json`). Both `frontend/Dockerfile` and the frontend CI job currently run `npm install`, so exact direct dependency versions are declared in `package.json`, but the complete transitive dependency graph is not committed or reproducibly fixed. A successful build or dependency audit does not close this gap.

Before release:
- Generate the lockfile from the reviewed `frontend/package.json` using the supported Node/npm toolchain and a clean dependency install; do not hand-author or infer transitive versions.
- Review the complete lockfile diff and confirm it corresponds to the exact package manifest and override policy.
- Change the Docker build to copy both package manifests before dependency installation and use `npm ci`.
- Change the frontend CI install step to `npm ci`, then retain the dependency audit, tests, typecheck and production build.
- Verify a clean Docker build and CI install use the same lockfile without modifying it.

Until these steps are completed, frontend dependency installation remains non-reproducible and this release gate stays OPEN. Do not claim deterministic frontend builds based only on exact direct dependency pins.


Production has not been deployed. Use a separately provisioned staging/production host and operator-controlled DNS, TLS certificates, firewall and secret manager.

Required evidence:

- Record the exact release commit and immutable container image digests.
- Validate the merged production Compose model in the deployment environment.
- Confirm only the frontend is bound to `127.0.0.1:3000`; MySQL, Redis, Kafka and backend ports are not publicly published.
- Start the stack and capture service health, application startup and Flyway migration results.
- Validate the host Nginx configuration and certificate chain; verify HTTP-to-HTTPS redirects and renewal configuration.
- Verify external reachability from outside the host. Only intended ports 80/443 should be exposed.
- Confirm CSP and other security headers, canonical Host/forwarded-header behavior, login, authenticated API use and logout over HTTPS.
- Prove database backups and restore, monitoring/alert delivery, log retention, recovery procedures and operator access controls.

Do not put certificate material, credentials or runtime secrets into Git. Use the deployment secret manager. Do not inspect or include local environment-secret files in a checkpoint or support bundle.

A local Compose success or a CI Compose success is not evidence that a public production host, DNS, firewall, TLS endpoint or backup process is correctly configured.

## 4. Live trusted-runner and judge acceptance

The runner and judge must remain disabled until a dedicated cluster has been independently tested. Unit tests, mock Kubernetes API tests and static manifest checks cannot prove runtime isolation.

Required evidence on the actual target cluster:

- Pin all runtime images by digest and record provenance/signature verification.
- Verify Kubernetes version, admission configuration, RBAC, namespace boundaries and Restricted Pod Security Admission.
- Verify the configured RuntimeClass handler is actually `runsc`/gVisor and that workload Pods are admitted with the intended security context.
- Verify the execution namespace has the exact default-deny egress NetworkPolicy and no additive policy, selector, service route or CNI behavior that reopens network access.
- Attempt prohibited syscalls, process and filesystem escapes, metadata access, cross-tenant access, service-account/token access, DNS/network egress and container privilege escalation using a reviewed hostile-workload suite.
- Exercise CPU, memory, process-count, output-size, wall-clock, queue and concurrency limits under load.
- Verify each testcase receives a distinct disposable sandbox, hidden testcase data is not exposed to learners, and teardown cleans Jobs, Pods, Secrets and stale resources after success, timeout, cancellation and controller restart.
- Verify readiness fails closed when any required control is absent or mutated.
- Capture cluster configuration, admitted Pod specs, network-policy test outputs, workload traces, resource metrics, cleanup evidence and independent security sign-off.

No real user submissions may reach the runner before these gates are approved. Keep `JUDGE_ENABLED=false` until the cluster evidence and administrator approval are recorded.

## 5. Content/source/editorial acceptance

V75 completes author-side claim-to-source mapping for the 180 language-reference topics. It maps 867 factual claims to 524 topic-specific source entries and 434 unique URLs. This is not an independent fact-check or content approval.

The V75 evidence-status breakdown is:

| Evidence status | Entries |
|---|---:|
| Prior batch page body opened | 59 |
| Exact URL body opened | 39 |
| Official Swift source repository body opened | 4 |
| Search-result content verified | 1 |
| Mapped, page body not verified | 417 |
| Partial body read / access warning | 3 |
| Cached page version mismatch | 1 |
| **Total source entries** | **524** |

Remaining review:

- Open and inspect the actual source bodies for the 417 mapped-but-not-body-verified entries; verify that each specific claim is supported by the cited section, not merely that the URL or section label exists.
- Resolve the three partial-access warnings and the cached-version mismatch. Confirm version, platform, edition and implementation scope for all affected tracks.
- Check current URL availability and redirect destinations. Retain an authoritative replacement source where a URL is dead, stale or no longer supports the claim.
- Review each of the 180 reference records against the completed mappings and record reviewer, date, exact source section, claim disposition and unresolved disagreement.
- Separately review the 180 tutorials and 180 interview records. V75 does not claim claim-level review for those records.
- Complete independent technical/editorial review and source-specific copyright/licensing/legal review. The V71 source-family register is preliminary triage, not legal clearance.
- Review and approve code examples using the actual supported toolchains and the trusted runner. Local or GitHub-hosted fixture execution does not make an example publication-ready by itself.
- Record accountable administrator approval for content publication and judge testcase promotion.

**Publication restriction:** all 540 learning records remain `DRAFT` / `NOT_PUBLISHED`. No bulk or automatic publication is authorized by V75, V93, or a green CI run.

## 6. GitHub release governance

The repository was observed with `main` unprotected and without required status checks. Configure this in repository Settings; it is a GitHub repository setting, not a source-code change.

Recommended `main` rules:

- Require pull requests; disallow direct pushes and force pushes.
- Require the five named CI jobs below to pass before merge.
- Require the branch to be up to date before merge.
- Require conversation resolution.
- Apply the rules to administrators as well.
- Do not require an artificial second reviewer where the repository has only one maintainer; obtain independent human approval for editorial, legal, infrastructure and production decisions through their separate review records.

Required status checks:

- `Content structure and publication policy`
- `Backend Java 21 Maven verification`
- `Frontend TypeScript and production build`
- `Isolated runner protocol, toolchain and infrastructure validation`
- `Docker integration and security smoke tests` (includes the new browser/accessibility acceptance step)

Before enabling these checks, verify their exact names in the branch-protection UI after the V93 workflow has completed successfully. Keep the current cumulative branch separate from `main`; do not merge the 54-commit implementation history as part of this acceptance change.

## 7. Completion ledger and release decision

| Gate | Current state | Closure evidence |
|---|---|---|
| Hosted CI baseline (run #56) | PASS | Five successful jobs on baseline commit |
| Browser E2E and automated WCAG scan | ADDED; hosted result pending | Successful V93 workflow and reviewed reports/traces |
| Frontend dependency reproducibility | OPEN — no committed npm lockfile | Reviewed package-lock.json; Docker and CI use npm ci |
| Manual accessibility review | OPEN | Keyboard, screen-reader, zoom/reflow and visual review record |
| Production Compose deployment | OPEN | Deployment record, health, migration and image-digest evidence |
| Public TLS and network boundary | OPEN | External TLS, redirect, header and port-scan evidence |
| Kubernetes/gVisor/CNI isolation | OPEN | Live hostile-workload, policy, runtime and cleanup evidence |
| V75 source-body follow-up | OPEN | 417 body verifications plus flagged access/version cases resolved |
| Tutorials/interviews claim review | OPEN | Separate evidence for all 360 records |
| Independent editorial/legal approval | OPEN | Named reviewer decisions and licensing/legal clearance |
| Admin content/judge approval | OPEN | Accountable approval audit; judge remains disabled until then |
| `main` branch protection | OPEN | Required checks and PR rules verified in repository settings |

**Release decision: NOT READY.** No production deployment, content publication, judge activation or merge to `main` is authorized by this plan. Session 1 feature implementation remains closed; follow-up code changes are limited to defects found by acceptance testing.
