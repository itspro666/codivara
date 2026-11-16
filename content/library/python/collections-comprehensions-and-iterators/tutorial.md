# Practical lab: Collections, comprehensions and iterators in Python

## Measurable learning outcome
Transform a sequence, aggregate it lazily and explain which data structures are materialized and which are consumed on demand.

## Prerequisites
Lists, sets, dictionaries, `for` loops and function calls.

## Build the example
```python
values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))
```

## Walkthrough
1. Create a list of integer values and filter it with a list comprehension.
2. Use a generator expression to compute an aggregate without creating a second list.
3. Create an iterator with `iter` and request items with `next`.
4. Observe exhaustion and use the default parameter of `next` for a deliberate end marker.
5. Compare the memory/retention implications of a list and an iterator for a much larger input.

## Observed output
```text
[2, 4]
20
2 4 done
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- An iterator is usually exhausted after one complete traversal; requesting another item raises `StopIteration`.
- A generator expression is lazy, so exceptions and side effects in its expression may occur during iteration rather than at construction.
- A dictionary key must obey the hash/equality contract; mutating hash-relevant state while an object is a key can break lookup expectations.

## Project exercise
Read a large text stream line by line, yield only non-empty normalized records, and count them without retaining the entire file in memory. Add a test for an empty file and a final line without a newline.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Tutorial — Data Structures](https://docs.python.org/3.15/tutorial/datastructures.html) — §5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques.
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — List displays; comprehensions; generator expressions.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Sequence Types; Set Types; Mapping Types.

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
