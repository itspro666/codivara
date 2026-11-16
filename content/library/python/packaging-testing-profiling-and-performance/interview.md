# Interview preparation: Packaging, testing, profiling and performance in Python

## Interview question
How do you make a Python package reproducible and how do you decide whether a performance optimization is justified?

## Interview-ready short answer
Declare project/build metadata and dependencies, test the built distribution in a clean environment, cover normal/boundary/failure behavior, and profile representative workloads before optimizing. Pin the toolchain and verify the profiler supported by the target Python version.

## Detailed technical answer
A reliable package is more than a directory that imports on a developer's machine. `pyproject.toml` describes build-system requirements and project metadata; the source distribution and wheel should be built and installed in a clean environment to catch missing files and dependencies. Unit tests verify focused contracts, while integration and compatibility tests validate interactions and supported environments. Fixtures must clean up resources, and tests should be independent of execution order. For performance, first measure a representative workload and profile the hot path rather than guessing. Record interpreter implementation/version/build, operating system, workload size, warm-up, repetitions and relevant dependencies. The current Python 3.15 docs describe `profiling.tracing` and `profiling.sampling`; the legacy `profile` module is deprecated since 3.15 and scheduled for removal in 3.17. Verify this against the actual deployment runtime before selecting tooling.

## Misconceptions and probing points
- Treating `pip install -e .` as proof that a built wheel is correct.
- Testing only the happy path and ignoring validation or cleanup failures.
- Using benchmarks with tiny synthetic inputs and no repeatability controls.
- Recommending `profile` as the current profiler for Python 3.15 without noting its deprecation.

## Follow-up questions
1. Why should a wheel be tested separately from a source checkout?
2. What is the difference between unit and integration tests?
3. How can fixture leakage create order-dependent failures?
4. What changed in the Python 3.15 profiling documentation compared with older guidance?

## Interviewer intent
Evaluates professional delivery practices: reproducible packaging, layered testing and evidence-driven performance work that respects version changes.

## Source basis
- [Python Packaging User Guide](https://packaging.python.org/en/latest/) — Overview and Flow; Tutorials; Specifications.
- [Python Library Reference — unittest](https://docs.python.org/3.15/library/unittest.html) — Test fixture; test case; test suite; test runner.
- [Python Library Reference — profiling.tracing](https://docs.python.org/3.15/library/profiling.tracing.html) — Deterministic profiling.
- [Python Library Reference — profiling.sampling](https://docs.python.org/3.15/library/profiling.sampling.html) — Statistical profiling.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
