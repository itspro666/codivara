# Exceptions, context managers and resource handling in Python

## Core concept
Exceptions represent abnormal control flow. A raised exception propagates through callers until a compatible handler is found or the program terminates. Catch the narrowest exception that the current layer can handle meaningfully; catching `BaseException` or using a bare `except` can intercept process-control exceptions and hide defects. Use `else` for work that should run only when the `try` suite completed without an exception, and `finally` for cleanup that must run during normal or exceptional exit.

A context manager packages setup and cleanup around a block. On entry, the context manager's `__enter__` method runs and may provide a value to the `as` target. On exit, `__exit__` receives exception information; returning a truthy value suppresses the exception, so suppression should be deliberate. The `with` statement ensures the exit protocol runs after successful entry, including when the body raises.

Resource management applies to file handles, locks, temporary directories, transactions and other objects with lifecycles. Use built-in context managers or `contextlib` rather than relying on garbage collection to close resources. Do not log secrets in exception messages, and preserve the original exception chain when translating errors between application layers.

## Example
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())
```

The temporary directory is created on entry and removed on exit. The `Path` object still exists as a Python object afterward, but the filesystem entry it named no longer exists. Text encoding is explicit so the example does not depend on a platform default.

## Observed output
```text
Codivara
False
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- If `__enter__` raises, the manager's `__exit__` is not called because entry did not complete.
- An `__exit__` implementation that returns true suppresses the body exception; accidental suppression can hide data loss.
- Cleanup code can itself raise and may replace or chain an exception from the body.

## Common misconceptions
- Using broad exception handlers that conceal programming errors.
- Assuming `finally` or `__exit__` automatically makes a multi-step operation transactional.
- Relying on object destruction or garbage collection to release files and locks promptly.
- Swallowing an exception without recording or handling the failed operation.

## Engineering guidance
- Use `with` for resources with a defined context-manager protocol.
- Catch exceptions at the layer that can add context, retry safely or recover.
- Use explicit encodings for text files.
- Preserve exception causes with `raise NewError(...) from exc` when translating errors.

## Sources reviewed
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.4 The try statement; §8.5 The with statement.
- [Python Library Reference — Built-in Exceptions](https://docs.python.org/3.15/library/exceptions.html) — Exception hierarchy and built-in exception classes.
- [Python Library Reference — contextlib](https://docs.python.org/3.15/library/contextlib.html) — Context manager utilities and contextmanager.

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
