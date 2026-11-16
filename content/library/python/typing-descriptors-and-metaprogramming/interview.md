# Interview preparation: Typing, descriptors and metaprogramming in Python

## Interview question
How does Python's descriptor protocol work, and why are type annotations not sufficient for runtime validation?

## Interview-ready short answer
Descriptors customize attribute access through `__get__`, `__set__` and `__delete__`. Type annotations are metadata for tools and are not generally enforced by Python; runtime constraints need explicit validation.

## Detailed technical answer
A descriptor is an object placed on a class that implements one or more attribute-access methods. Data descriptors define `__set__` or `__delete__` and have precedence rules that differ from ordinary instance attributes. `__set_name__` is called during class creation and lets a descriptor identify its owning attribute name. The descriptor object is usually shared across instances, so values should be stored on each instance rather than on the descriptor itself. Type annotations serve static analysis and documentation; Python does not automatically enforce them at function calls or assignments. A robust design separates static contracts from runtime input validation. Descriptors are justified when the same validation, storage or access behavior must be reused consistently; ordinary properties or explicit methods are often easier to debug for simpler cases.

## Misconceptions and probing points
- Assuming a type hint performs runtime validation.
- Storing per-instance state in a descriptor attribute shared by every instance.
- Ignoring data-descriptor versus non-data-descriptor lookup precedence.
- Introducing a metaclass for behavior that a decorator or ordinary helper could express more simply.

## Follow-up questions
1. What is the difference between a data descriptor and a non-data descriptor?
2. Why must descriptor instance data not be stored in the descriptor object itself?
3. How does `__set_name__` support reusable descriptors?
4. When is a property preferable to a custom descriptor or metaclass?

## Interviewer intent
Evaluates expert-level understanding of attribute resolution, reusable runtime protocols and the boundary between static typing and runtime correctness.

## Source basis
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3.2.2 Implementing Descriptors; class creation and attribute access.
- [Python Library Reference — typing](https://docs.python.org/3.15/library/typing.html) — Support for type hints; generic types; protocols and runtime distinctions.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
