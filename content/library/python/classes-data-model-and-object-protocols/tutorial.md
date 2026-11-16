# Practical lab: Classes, data model and object protocols in Python

## Measurable learning outcome
Implement a small iterable domain object and validate it through Python's `len` and iteration protocols.

## Prerequisites
Classes, constructors, lists, methods and `for` loops.

## Build the example
```python
class ReadingQueue:
    def __init__(self, titles: list[str]) -> None:
        self._titles = list(titles)

    def __len__(self) -> int:
        return len(self._titles)

    def __iter__(self):
        return iter(self._titles)


queue = ReadingQueue(["Reference", "Tutorial"])
print(len(queue))
print(list(queue))
```

## Walkthrough
1. Create a class that owns a copy of its input data.
2. Implement `__len__` and `__iter__` with their documented contracts.
3. Use `len`, `list` and a `for` loop against the object without accessing its private attribute.
4. Test an empty instance and prove the original input list cannot mutate the queue after construction.
5. Decide whether callers need mutation methods or a read-only abstraction.

## Observed output
```text
2
['Reference', 'Tutorial']
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A custom `__len__` should return a non-negative integer; invalid results cause built-in operations to fail.
- If `__iter__` returns the internal mutable list itself, callers can bypass the abstraction's invariants.
- Defining equality without a compatible hash policy can make objects unsuitable as mapping keys.

## Project exercise
Create a `TemperatureSeries` object that supports iteration and length, validates numeric values, and exposes a mean method. Test empty input, invalid values and whether equality should compare series contents.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3 Special method names; basic customization; attribute access.
- [Python Tutorial — Classes](https://docs.python.org/3.15/tutorial/classes.html) — Class objects; instance objects; inheritance; iterators.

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
