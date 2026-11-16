# Interview preparation: Exceptions, context managers and resource handling in Python

## Interview question
What guarantees does a Python context manager provide, and how does exception handling interact with `__exit__`?

## Interview-ready short answer
After `__enter__` succeeds, `with` guarantees that `__exit__` is invoked when the suite exits. `__exit__` can inspect an exception and suppress it by returning true, so suppression must be intentional.

## Detailed technical answer
A context manager separates resource acquisition from deterministic cleanup. The `with` statement evaluates the manager, resolves its entry and exit methods, calls `__enter__`, executes the body and then calls `__exit__` with exception details if the body failed. If `__exit__` returns true, the exception is suppressed; otherwise it propagates. Use context managers for files, locks, temporary directories and transaction-like resources. Exception handlers should catch errors the current layer can meaningfully recover from. A handler that catches everything can hide bugs or intercept cancellation and process-control signals. When translating an exception, preserve the cause and avoid leaking secrets through logs or messages. A context manager guarantees protocol invocation, not that every application-level operation is atomic or that cleanup itself cannot fail.

## Misconceptions and probing points
- Using broad exception handlers that conceal programming errors.
- Assuming `finally` or `__exit__` automatically makes a multi-step operation transactional.
- Relying on object destruction or garbage collection to release files and locks promptly.
- Swallowing an exception without recording or handling the failed operation.

## Follow-up questions
1. What happens if `__enter__` raises?
2. When should `__exit__` suppress an exception?
3. How do `else` and `finally` differ in a `try` statement?
4. Why is a context manager not automatically a database transaction?

## Interviewer intent
Evaluates resource-lifecycle reasoning, exception boundaries and whether the candidate understands the guarantees and limitations of context managers.

## Source basis
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.4 The try statement; §8.5 The with statement.
- [Python Library Reference — Built-in Exceptions](https://docs.python.org/3.15/library/exceptions.html) — Exception hierarchy and built-in exception classes.
- [Python Library Reference — contextlib](https://docs.python.org/3.15/library/contextlib.html) — Context manager utilities and contextmanager.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
