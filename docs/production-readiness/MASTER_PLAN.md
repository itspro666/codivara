# Codivara — bounded production-readiness master plan

**Status:** IN PROGRESS — planning baseline created 2026-11-26  
**Working branch:** `production/readiness-hardening`  
**Current branch base:** `release/browser-acceptance-gate` at `e85cb5611b5a34906355326b247e6471b7f6c92b`  
**Default branch:** `main` (not the working branch)  
**Release decision:** NOT READY

## 1. Objective

Make Codivara a genuinely functional, stable and credible production-grade portfolio application using practical engineering standards. Do not pursue perfection, speculative features or enterprise complexity that does not improve the application’s real reliability, security, usability or demonstrability.

The first release target is the **Core Learning Platform**. The coding judge is a separate, higher-risk capability and remains disabled until its live sandbox security gates pass. This prevents the runner from blocking a safe core-platform release while ensuring that unsafe code execution is never exposed.

## 2. Work principles

1. Fix the highest-impact defects and incomplete integrations before adding features.
2. Work in bounded increments across the project: backend, frontend, database, CI, deployment and operations. Avoid spending multiple days polishing one low-impact area.
3. Preserve working features and current architecture unless evidence proves a change is necessary.
4. Prefer small, reviewable, additive changes with targeted tests.
5. Do not rerun already-passed checks without a code change, relevant environment change, or concrete reason.
6. Separate code-complete work from evidence that requires live infrastructure or human approval.
7. Keep a concise blocker ledger and move to the next independent task instead of waiting idle on external dependencies.
8. Keep the application suitable for a portfolio demonstration: predictable local startup, seeded/demo-safe workflows, understandable docs, and no hidden dependency on private infrastructure.

## 3. Priority roadmap

### P0 — Make the core platform dependable

| Workstream | Required outcome | Acceptance evidence |
|---|---|---|
| Repository and CI baseline | One clearly identified integration baseline; diagnose current default-branch and candidate-branch workflow failures; keep required jobs meaningful | Commit/branch and run IDs recorded; relevant hosted CI green on the candidate head |
| Core backend correctness | Authentication, authorization, learner records, admin boundaries, validation, errors and critical APIs behave consistently | Focused backend tests plus integration tests for critical journeys |
| Frontend integration | Main routes and API flows work end-to-end; loading, empty, error and unauthorized states are handled | TypeScript/build and real-browser smoke journeys |
| Database safety | Additive Flyway migrations, clean-install and upgrade-path compatibility, transaction correctness, indexes and account isolation | Isolated MySQL migration/integration tests; no destructive operation on user data |
| Configuration and secrets | Safe production startup, required settings fail closed, no committed secrets, secure CORS/JWT/cookie/header policy | Static config checks and production Compose model validation; no secret values in logs |
| Container/deployment baseline | Repeatable build/start, health checks, internal data network, only intended frontend loopback port exposed | Docker build/integration CI and rendered production Compose policy check |
| Release governance | Candidate branch and evidence are traceable; main remains untouched until approved | Required checks and documented go/no-go state |

### P1 — Complete the minimum operational standard

| Workstream | Required outcome | Acceptance evidence |
|---|---|---|
| Backup and recovery | Document backup/restore commands, retention and recovery assumptions; rehearse restore against an isolated disposable database | Successful restore log/report and schema/data sanity checks |
| Observability | Health, readiness, structured logs, correlation IDs and actionable service/dependency health are available without leaking secrets or user code | Automated health/log redaction tests and a concise operator runbook |
| Security baseline | Review authentication, authorization, input validation, rate limits, CORS, security headers, dependency/container risks and audit events | Targeted security tests and documented residual risks |
| Accessibility and browser acceptance | Automated Chromium journeys plus practical keyboard, zoom/reflow and screen-reader review | CI artifact review and human checklist; axe incomplete items explicitly dispositioned |
| Educational content quality | Keep all unapproved content in DRAFT; prioritize high-value core content and source/technical/editorial verification | Review records with exact evidence; no bulk publication |
| Performance and capacity | Measure critical API/browser paths and test realistic baseline load; fix obvious bottlenecks only | Repeatable smoke/load report with environment and limits recorded |
| Operations and recovery | Deployment, rollback, migration, incident and troubleshooting runbooks | Runbook walkthrough; rollback/recovery evidence where environment permits |

### P2 — Higher-risk or environment-dependent completion

| Workstream | Required outcome | Gate |
|---|---|---|
| Public DSA Judge / Code Playground | Isolated per-run execution, gVisor, egress isolation, quotas, secret separation, cleanup and tenant isolation | Dedicated live cluster, hostile-workload tests, independent security review and explicit administrator/user approval |
| Production hosting | DNS, TLS, firewall, immutable images, deployment, smoke tests and rollback | User-provided/approved hosting environment and human go/no-go |
| Content publication | Complete source, technical, execution, editorial and licensing reviews | Authorized human/admin approval |
| Main branch release | Merge the approved release candidate after required checks and review | Explicit user approval; do not merge autonomously |

## 4. Bounded scope: what “production-grade” means here

For the core platform, target:
- repeatable clean startup and documented local demo;
- all critical learner/admin journeys working end-to-end;
- no known critical/high security defect left unexplained;
- reliable migrations and a demonstrated backup/restore process;
- meaningful CI that tests the actual application and blocks regressions;
- safe production configuration and network exposure;
- actionable health/diagnostics and operational runbooks;
- no unreviewed educational content automatically published;
- accessibility smoke coverage and documented manual review;
- traceable release candidate and rollback plan.

Do not require multi-region failover, 24/7 on-call staffing, autoscaling, complex service meshes, or perfect accessibility certification to call the portfolio project a credible production-grade candidate. Record these as out of scope unless the user later requests them.

## 5. Known project constraints and inherited evidence

- Architecture documented in the repository: Java 21 / Spring Boot 4 modular backend, React + TypeScript + Vite frontend, MySQL 8.4 + Flyway, Redis and Kafka, Docker Compose, Nginx production proxy example, plus a separately controlled coding runner.
- Production Compose overlay exists and pins the frontend to loopback while clearing host ports for backend/data services. It requires production settings and forces `JUDGE_ENABLED=false`.
- Production network/TLS guide exists at `docs/PRODUCTION_DEPLOYMENT_NETWORK.md`.
- Educational content standards exist at `docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md`; current library status documents that all 540 initial learning records remain DRAFT and source/code verification is incomplete.
- Browser/axe acceptance work exists in the release branch. Previous run #86 passed its five jobs on commit `76f828e04fcfe23a18d4fd030c268d3f1bf0113c`; it is not evidence that the current candidate head or `main` is green. Axe incomplete items still require human evaluation.
- A prior report identifies a successful five-job run #175 on `feature/futuristic-learning-workspace` at `6867c4840bfb5e8d942fe5dad4def7c23acca088`; do not assume this proves other branches.
- At the 2026-11-26 repository snapshot, `main` was at `de7da43d51219d5f337024708b81e3234edda464` and its latest known primary CI run #138 failed. Recheck current state before relying on this snapshot.
- PR #1 (browser acceptance), PR #2 (DSA Arena question-bank policy) and PR #3 (DSA authoring) were open/draft/unmerged in the snapshot. Do not merge them as part of this task.

## 6. Execution order

1. Confirm the current branch head and latest hosted workflow results.
2. Inspect workflow definitions and failure logs; fix the first real release-blocking CI defects on this candidate branch.
3. Map core application journeys to backend endpoints, frontend routes, persistence and tests. Fix broken/disconnected flows.
4. Check production configuration, Docker network exposure, health checks and dependency startup behavior.
5. Add/repair critical integration and regression tests.
6. Add operational basics: backup/restore runbook, log redaction, health/diagnostics, deployment/rollback runbook.
7. Review security/accessibility/content gates and classify anything requiring external approval.
8. Produce a final readiness report and handoff. Do not deploy, publish, activate the judge or merge without authorization.

## 7. Completion states

- `NOT_STARTED`: not yet inspected.
- `IN_PROGRESS`: implementation/review underway.
- `IMPLEMENTED_UNVERIFIED`: code/docs exist, but required verification is missing.
- `VERIFIED`: implementation and named acceptance evidence are recorded for the stated scope.
- `EXTERNAL_BLOCKED`: requires host, cluster, credentials, independent reviewer or user/admin decision.
- `DEFERRED`: intentionally excluded from this release scope with rationale.

Never use “completed” for a documentation-only placeholder or a test that was not run.
