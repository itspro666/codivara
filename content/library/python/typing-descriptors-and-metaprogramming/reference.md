# Typing, descriptors and metaprogramming in Python

## Core concept
Python's type annotations describe intended types and relationships for static-analysis tools, IDEs and documentation. The runtime does not generally enforce function or variable annotations. Runtime validation must be implemented explicitly or delegated to a library with a documented validation contract. `Any` intentionally disables many static checks; use it at well-defined boundaries rather than allowing it to spread through a codebase.

A descriptor is an object stored on a class that defines attribute access behavior through methods such as `__get__`, `__set__` or `__delete__`. A descriptor with `__set__` or `__delete__` is a data descriptor and participates in attribute lookup with precedence rules distinct from ordinary instance attributes. `__set_name__` lets a descriptor learn the name assigned to it during class creation. Properties, methods and many framework fields use descriptor behavior.

Metaprogramming includes decorators, class decorators, descriptors, metaclasses and class-creation hooks. These mechanisms are powerful but can make control flow and types harder to inspect. Prefer ordinary functions and classes until a repeated cross-cutting behavior genuinely benefits from a protocol-level abstraction. When runtime validation is required, make its error behavior explicit and test it independently of type checking.

## Example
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

The descriptor learns its attribute name through `__set_name__`, stores values under a private instance attribute and validates each assignment. It deliberately rejects booleans because `bool` is a subclass of `int`.

## Observed output
```text
12
rejected
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A descriptor stored on a class is shared by instances; per-instance values belong on each instance, not in mutable descriptor state.
- The `__get__` return type differs when accessed on the class versus an instance.
- Type annotations alone do not reject invalid assignments; the descriptor's runtime check is what enforces the example's rule.

## Common misconceptions
- Assuming a type hint performs runtime validation.
- Storing per-instance state in a descriptor attribute shared by every instance.
- Ignoring data-descriptor versus non-data-descriptor lookup precedence.
- Introducing a metaclass for behavior that a decorator or ordinary helper could express more simply.

## Engineering guidance
- Keep type-checker assumptions and runtime validation responsibilities separate.
- Use descriptors only when repeated attribute behavior is part of a reusable abstraction.
- Test class-level and instance-level attribute access as separate cases.
- Document how the abstraction behaves with inheritance and invalid assignments.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3.2.2 Implementing Descriptors; class creation and attribute access.
- [Python Library Reference — typing](https://docs.python.org/3.15/library/typing.html) — Support for type hints; generic types; protocols and runtime distinctions.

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
