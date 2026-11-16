# Practical lab: Typing, descriptors and metaprogramming in Python

## Measurable learning outcome
Implement a reusable data descriptor and distinguish its runtime enforcement from static type annotations.

## Prerequisites
Classes, attribute access, type annotations and exceptions.

## Build the example
```python
from __future__ import annotations


class NonNegativeInt:
    def __set_name__(self, owner: type, name: str) -> None:
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:
        if instance is None:
            return self
        return getattr(instance, self.storage_name, 0)

    def __set__(self, instance: object, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("value must be a non-negative integer")
        setattr(instance, self.storage_name, value)


class Course:
    enrolled = NonNegativeInt()


course = Course()
course.enrolled = 12
print(course.enrolled)
try:
    course.enrolled = -1
except ValueError:
    print("rejected")
```

## Walkthrough
1. Read the descriptor's `__set_name__`, `__get__` and `__set__` methods.
2. Assign a valid integer and read it back through an instance.
3. Access the descriptor through the class and explain why it returns itself.
4. Try a negative value, a string and `True`; confirm each invalid value is rejected.
5. Create two instances and prove their values are stored independently.

## Observed output
```text
12
rejected
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A descriptor stored on a class is shared by instances; per-instance values belong on each instance, not in mutable descriptor state.
- The `__get__` return type differs when accessed on the class versus an instance.
- Type annotations alone do not reject invalid assignments; the descriptor's runtime check is what enforces the example's rule.

## Project exercise
Create a reusable validated-text descriptor with a configurable minimum length. Add static annotations and runtime checks, then explain which guarantees come from each layer.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3.2.2 Implementing Descriptors; class creation and attribute access.
- [Python Library Reference — typing](https://docs.python.org/3.15/library/typing.html) — Support for type hints; generic types; protocols and runtime distinctions.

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
