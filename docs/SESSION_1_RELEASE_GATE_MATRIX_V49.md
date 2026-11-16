# Session 1 release-gate matrix — V49

**Baseline:** V46  
**Current checkpoint:** V49-PROGRESS  
**Decision:** Session 1 OPEN; Session 2 BLOCKED

| Gate | Evidence | Status | Remaining requirement |
|---|---|---|---|
| Library inventory and stable topic structure | Static audit: 15 tracks, 180 topics, 540 Markdown records | PASS — static | Keep stable identifiers and preserve all records |
| Draft-only publication protection | 540/540 Markdown records remain DRAFT; V38 static SQL validator checks guarded UPDATEs and no promotion assignments | PASS — static only | Confirm live DB state and migration behavior with MySQL/Flyway |
| Exact source sections | Python 12/12; Go 12/12; TypeScript 11/12 plus 1 partial; 144 other topics pending | OPEN | Map exact sections for 144 topics; finish TypeScript runtime-validation source |
| Topic-specific reference authoring | 12 Go references now have complete runnable source; 156 non-Python references retain authoring scaffolds | OPEN | Author and review the remaining references; Go examples need Go 1.27/trusted execution |
| Topic-specific tutorials | 168 non-Python tutorial records retain shared authoring scaffolds | OPEN | Write genuinely topic-specific guided labs, tests, expected evidence and extensions |
| Topic-specific interview answers | 168 non-Python interview records retain shared answer/follow-up scaffolds | OPEN | Write precise answers, counterexamples, trade-offs and interviewer rubrics per topic |
| Python local example execution | 12/12 local CPython 3.13.5 samples passed; provenance is local-only | PASS — local only | Matching trusted-runner execution and editorial review |
| Go local example execution | 12/12 local Go 1.23.2 linux/amd64 examples passed; hashes and output recorded | PASS — local only | Go 1.27 compatibility and trusted-runner support; current runner does not support Go |
| Trusted-runner coverage for learning content | Existing runner unit tests: 55/55; runner supports Python, Java, C++ and Node.js | OPEN | Cover all code-bearing language tracks and SQL/MySQL; verify deployed gVisor/Kubernetes runtime |
| Independent editorial review | No independent approval recorded for any of the 540 records | OPEN | Complete documented reviewer approvals and corrections |
| V37/V38 MySQL/Flyway execution | Static SQL lexical/shape validation passed; 127 V37 statements and 1,009 V38 statements | OPEN | Execute against clean and representative existing MySQL 8.4 schemas; inspect schema history and data invariants |
| Full project build and integration | No Maven, Docker or MySQL client/server available in this environment | NOT RUN | Run full build and integration on the supported release environment |

## Non-negotiable release rule

A static pass, local sample run, source URL, generated lesson, or green unit-test suite is not interchangeable with the corresponding release gate. A gate remains open until the required evidence exists for the exact source, version, environment and execution boundary.

Do not publish any learning record or begin Session 2 until every Session 1 release gate has passed or a formally approved, risk-accepted exclusion exists. No such exclusion is recorded here.
