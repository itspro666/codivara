# Classes, data model and object protocols in Python

## Core concept
A class statement executes a class body in a new namespace and creates a class object. Calling the class normally creates an instance, after which attribute lookup, method binding and special-method protocols define how the object behaves. Python's object model is intentionally extensible: iteration, length, context management, arithmetic, comparison and representation are expressed through documented protocols.

Special methods such as `__len__` and `__iter__` are looked up according to type-level rules; assigning an arbitrary instance attribute with the same name is not generally equivalent to implementing the protocol. A method found on a class can become a bound method that carries the instance as its first argument. Inheritance and method resolution order determine which implementation is selected.

Use protocols to make an object work naturally with built-in operations, but implement only the behavior the abstraction can guarantee. Avoid exposing mutable internal collections directly when callers should not mutate them. Define equality and hashing consistently if instances will be used as dictionary keys or set members.

## Example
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

`__len__` makes `len(queue)` meaningful, and `__iter__` returns an iterator over the queue's contents. The constructor copies the input list so the caller cannot mutate the queue indirectly through the original list.

## Observed output
```text
2
['Reference', 'Tutorial']
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A custom `__len__` should return a non-negative integer; invalid results cause built-in operations to fail.
- If `__iter__` returns the internal mutable list itself, callers can bypass the abstraction's invariants.
- Defining equality without a compatible hash policy can make objects unsuitable as mapping keys.

## Common misconceptions
- Implementing special methods only on an instance and expecting all implicit special-method lookup to use them.
- Returning a mutable internal container when the class promises encapsulation.
- Overriding `__eq__` without considering `__hash__` and mutability.
- Using inheritance when composition would keep the contract simpler.

## Engineering guidance
- Implement the smallest protocol that communicates the object's behavior.
- Keep invariants inside the class and expose read-only iteration where appropriate.
- Document equality, ordering and hash semantics explicitly.
- Test the object through the built-in operation that the protocol is intended to support.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3 Special method names; basic customization; attribute access.
- [Python Tutorial — Classes](https://docs.python.org/3.15/tutorial/classes.html) — Class objects; instance objects; inheritance; iterators.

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
