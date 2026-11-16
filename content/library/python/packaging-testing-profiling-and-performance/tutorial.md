# Practical lab: Packaging, testing, profiling and performance in Python

## Measurable learning outcome
Write focused unit tests for a small transformation and explain how to package and measure a real project reproducibly.

## Prerequisites
Functions, lists, exceptions, imports and basic terminal usage.

## Build the example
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

## Walkthrough
1. Define a small deterministic function with an explicit input/output contract.
2. Write one normal test and one boundary test using `unittest.TestCase`.
3. Run the test suite and fail the process when any test fails.
4. Inspect the project's `pyproject.toml` build-system and project metadata, then build a wheel in a clean environment.
5. Profile a representative workload using a profiler supported by the exact Python version; record the command and runtime details.

## Observed output
```text
tests_passed=2; successful=True
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A source checkout can pass tests while the built wheel omits required package data or dependencies.
- Tests that share mutable global state can pass alone and fail in a suite due to order dependence.
- Timing results vary with interpreter build, operating system, CPU load, warm-up and input distribution.
- Python 3.15's profiler module names differ from older versions: `profile` is deprecated there, while `profiling.tracing` and `profiling.sampling` are the new documented modules.

## Project exercise
Package a small reusable library with `pyproject.toml`, add unit and integration tests, build a wheel and install it into a clean virtual environment. Capture dependency versions and compare a baseline/profiled run before and after one justified optimization.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Packaging User Guide](https://packaging.python.org/en/latest/) — Overview and Flow; Tutorials; Specifications.
- [Python Library Reference — unittest](https://docs.python.org/3.15/library/unittest.html) — Test fixture; test case; test suite; test runner.
- [Python Library Reference — profiling.tracing](https://docs.python.org/3.15/library/profiling.tracing.html) — Deterministic profiling.
- [Python Library Reference — profiling.sampling](https://docs.python.org/3.15/library/profiling.sampling.html) — Statistical profiling.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record's DRAFT status.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
