# Packaging, testing, profiling and performance in Python

## Core concept
Packaging defines how a project is described, built, installed and distributed. Modern Python projects should declare build-system and project metadata in `pyproject.toml`, specify supported Python versions and runtime dependencies, and keep development/test dependencies distinct from runtime requirements. A source tree, a built distribution and an installed environment are different artifacts; test the wheel or source distribution that users will actually install. Reproducibility also requires controlled dependency resolution and a documented build toolchain.

Testing turns behavioral expectations into repeatable checks. Unit tests should isolate a behavior and cover normal, boundary and failure cases. Fixtures create and clean up resources, and test suites organize cases. A passing unit suite does not replace integration, compatibility, security or deployment tests. Avoid tests coupled to private implementation details when a stable public contract is available.

Performance work should begin with a representative workload and a measurement hypothesis. Use profiling to identify where time or memory is spent, then change one factor and repeat the measurement. The Python 3.15 documentation introduces `profiling.tracing` for deterministic profiling and `profiling.sampling` for statistical sampling; the legacy `profile` module is documented as deprecated since 3.15 and scheduled for removal in 3.17. This is version-sensitive: do not recommend a profiler based on an older tutorial without checking the target runtime's current documentation. Avoid micro-optimizing without repeatable evidence.

## Example
```python
import io
import unittest


def active_names(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value.strip()]


class ActiveNamesTests(unittest.TestCase):
    def test_trims_and_filters_blank_values(self) -> None:
        self.assertEqual(active_names([" Ada ", "", "Grace"]), ["Ada", "Grace"])

    def test_empty_input(self) -> None:
        self.assertEqual(active_names([]), [])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"tests_passed={result.testsRun}; successful={result.wasSuccessful()}")
if not result.wasSuccessful():
    raise SystemExit(1)
```

The sample defines an observable contract and checks both a normal transformation and empty input. The test runner writes to an in-memory stream so the summary is stable; real projects should also preserve full test diagnostics and use CI exit codes.

## Observed output
```text
tests_passed=2; successful=True
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A source checkout can pass tests while the built wheel omits required package data or dependencies.
- Tests that share mutable global state can pass alone and fail in a suite due to order dependence.
- Timing results vary with interpreter build, operating system, CPU load, warm-up and input distribution.
- Python 3.15's profiler module names differ from older versions: `profile` is deprecated there, while `profiling.tracing` and `profiling.sampling` are the new documented modules.

## Common misconceptions
- Treating `pip install -e .` as proof that a built wheel is correct.
- Testing only the happy path and ignoring validation or cleanup failures.
- Using benchmarks with tiny synthetic inputs and no repeatability controls.
- Recommending `profile` as the current profiler for Python 3.15 without noting its deprecation.

## Engineering guidance
- Declare build and project metadata in `pyproject.toml` and pin toolchain/dependency constraints intentionally.
- Build and test distribution artifacts in a clean environment.
- Keep unit, integration, compatibility and security tests distinct.
- Profile representative workloads, record environment and use the profiler supported by the target Python version.

## Sources reviewed
- [Python Packaging User Guide](https://packaging.python.org/en/latest/) — Overview and Flow; Tutorials; Specifications.
- [Python Library Reference — unittest](https://docs.python.org/3.15/library/unittest.html) — Test fixture; test case; test suite; test runner.
- [Python Library Reference — profiling.tracing](https://docs.python.org/3.15/library/profiling.tracing.html) — Deterministic profiling.
- [Python Library Reference — profiling.sampling](https://docs.python.org/3.15/library/profiling.sampling.html) — Statistical profiling.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
