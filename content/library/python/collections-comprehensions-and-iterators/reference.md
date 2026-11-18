# Collections, comprehensions and iterators in Python

## Core concept
Choose a collection based on the operations and invariants the program needs. Lists are ordered mutable sequences and allow duplicates. Tuples are immutable sequences. Dictionaries map hashable keys to values and preserve insertion order. Sets represent distinct elements and provide efficient membership operations on average. These are different abstractions, not merely interchangeable containers.

An iterable can produce an iterator; an iterator maintains iteration state and is normally consumed as values are requested. A `for` loop asks for the next item until `StopIteration` signals exhaustion. List, set and dictionary comprehensions build concrete collections. A generator expression creates a lazy iterator, so it can avoid materializing an intermediate collection but can only be consumed once. Laziness changes when work happens and when errors are raised; it is not automatically faster.

A comprehension should express a clear transformation or filter. For large data streams, consider iterators and generators, but document one-shot consumption and avoid retaining unnecessary references. Dictionary/set membership depends on hashing and equality contracts: objects used as keys must remain hash-stable while stored.

## Example
```python
values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))
```

The list comprehension creates a new list of even values. The generator expression feeds values to `sum` without building a second list. The iterator is consumed one item at a time; the default passed to `next` handles normal exhaustion without raising `StopIteration` to the caller.

## Observed output
```text
[2, 4]
20
2 4 done
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- An iterator is usually exhausted after one complete traversal; requesting another item raises `StopIteration`.
- A generator expression is lazy, so exceptions and side effects in its expression may occur during iteration rather than at construction.
- A dictionary key must obey the hash/equality contract; mutating hash-relevant state while an object is a key can break lookup expectations.

## Common misconceptions
- Assuming a generator can be traversed repeatedly like a list.
- Building a full list when a streaming reduction is sufficient.
- Using a set when order or duplicate values are meaningful.
- Using mutable objects as dictionary keys or assuming list membership is constant-time.

## Engineering guidance
- Choose the narrowest collection that expresses the domain invariant.
- Use a generator for one-pass pipelines and a list when repeated access or indexing is required.
- Avoid deeply nested comprehensions; extract a named function when the transformation becomes difficult to read.
- Measure memory and runtime on representative data rather than assuming laziness is always faster.

## Sources reviewed
- [Python Tutorial — Data Structures](https://docs.python.org/3.15/tutorial/datastructures.html) — §5.1 More on Lists; §5.4 Sets; §5.5 Dictionaries; §5.6 Looping Techniques.
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — List displays; comprehensions; generator expressions.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/builtins/stdtypes.html) — Sequence Types; Set Types; Mapping Types.

The cited Python 3.15.2 documentation page bodies and the exact topic sections were re-opened and checked on 2026-11-19. The Data Structures headings were corrected to the current edition: §5.4 Sets, §5.5 Dictionaries and §5.6 Looping Techniques. The Built-in Types URL now uses its canonical /builtins/ destination. This records author-side source-body verification, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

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
