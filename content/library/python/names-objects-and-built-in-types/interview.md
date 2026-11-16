# Interview preparation: Names, objects and built-in types in Python

## Interview question
Explain the difference between assignment, equality, identity and copying for a mutable Python object.

## Interview-ready short answer
Assignment binds another name to an object; `==` compares values, `is` compares identity, and copying creates another object at some level. A shallow copy does not recursively copy nested objects.

## Detailed technical answer
Python's data model represents program data as objects. Names are bindings, not boxes that own independent values. When two names reference one list, an in-place mutation through either name is visible through both. Equality is delegated to the operands' comparison behavior and can be customized; identity is an object-identity test. Use `is None` for the singleton sentinel, but use `==` for ordinary value comparison. Copying needs an explicit depth decision: a shallow list copy creates a new outer list but preserves references to nested values. Deep copying can be expensive or inappropriate for objects representing files, sockets, caches or other external resources. API design should state mutation and ownership expectations.

## Misconceptions and probing points
- Assuming `b = a` creates an independent copy.
- Using `is` to compare strings, numbers or container values.
- Calling a tuple containing a list deeply immutable.
- Assuming all objects are truthy or that a false-like value is necessarily `None`.

## Follow-up questions
1. Why is `is` appropriate for `None` but not string equality?
2. What does a shallow copy do to a list of lists?
3. How can a function avoid mutating a caller-owned list?
4. Why can `bool` pass an `isinstance(value, int)` check?

## Interviewer intent
Tests precise reasoning about Python's object model and whether the candidate can identify aliasing bugs and choose an appropriate API ownership contract.

## Source basis
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.1 Objects, values and types.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
