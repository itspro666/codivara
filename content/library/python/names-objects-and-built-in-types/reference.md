# Names, objects and built-in types in Python

## Core concept
Python variables are names bound to objects; assignment does not copy an object. Every object has an identity, a type and a value. Identity remains stable during an object's lifetime, while the value of a mutable object can change. A list, for example, can be modified in place; a tuple cannot have its item references replaced, although a tuple may contain a mutable object whose own state changes.

Equality (`==`) asks whether two values compare equal. Identity (`is`) asks whether two expressions refer to the same object. Use identity checks for singletons such as `None`, not as a substitute for value comparison. A type controls supported operations, and built-in types have documented behavior for truth testing, comparison, iteration and mutability.

The key mental model is a graph of names and references pointing to objects. Two names may point to one mutable object, so a mutation through either name is visible through the other. A shallow copy creates a new outer container but still shares nested objects; deep copying has different cost and semantics and should not be automatic.

## Example
```python
original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])
```

The assignment to `alias` binds a second name to the same list. Appending through `alias` mutates that shared object. Identity and equality are both true here, but they answer different questions.

## Observed output
```text
['red', 'blue']
True
True
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- `is` may appear true for some equal immutable values because implementations can reuse objects; never rely on interning for program logic.
- A tuple is immutable as a container, but an object stored inside it may still be mutable.
- `bool` is a subclass of `int`; validation that requires an integer but forbids booleans should test for `bool` explicitly.

## Common misconceptions
- Assuming `b = a` creates an independent copy.
- Using `is` to compare strings, numbers or container values.
- Calling a tuple containing a list deeply immutable.
- Assuming all objects are truthy or that a false-like value is necessarily `None`.

## Engineering guidance
- Document whether a function mutates an input or returns a new value.
- Use immutable value objects where shared mutation would be risky.
- Use `is None` for sentinel checks and `==` for value equality.
- Choose shallow or deep copying based on the nested ownership model.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.1 Objects, values and types.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types.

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
