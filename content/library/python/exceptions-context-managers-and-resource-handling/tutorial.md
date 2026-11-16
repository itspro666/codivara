# Practical lab: Exceptions, context managers and resource handling in Python

## Measurable learning outcome
Use a temporary resource safely and prove that cleanup occurs after leaving the context.

## Prerequisites
Exceptions, `try`/`except`, file paths and function calls.

## Build the example
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())
```

## Walkthrough
1. Create a temporary directory through `TemporaryDirectory`.
2. Write and read a UTF-8 text file while inside the `with` block.
3. Leave the context and check that the path no longer exists.
4. Raise a controlled exception inside a second context and confirm cleanup still occurs.
5. Add a failure path for a missing file and catch only `FileNotFoundError` where recovery is appropriate.

## Observed output
```text
Codivara
False
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- If `__enter__` raises, the manager's `__exit__` is not called because entry did not complete.
- An `__exit__` implementation that returns true suppresses the body exception; accidental suppression can hide data loss.
- Cleanup code can itself raise and may replace or chain an exception from the body.

## Project exercise
Implement a context manager for a small in-memory transaction that commits on normal exit and rolls back on an exception. Define whether cleanup errors can mask the original failure and test both paths.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.4 The try statement; §8.5 The with statement.
- [Python Library Reference — Built-in Exceptions](https://docs.python.org/3.15/library/exceptions.html) — Exception hierarchy and built-in exception classes.
- [Python Library Reference — contextlib](https://docs.python.org/3.15/library/contextlib.html) — Context manager utilities and contextmanager.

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
