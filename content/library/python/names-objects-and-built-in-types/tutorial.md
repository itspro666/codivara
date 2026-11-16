# Practical lab: Names, objects and built-in types in Python

## Measurable learning outcome
Predict aliasing and mutation behavior, then write a defensive function that does not unexpectedly mutate caller-owned data.

## Prerequisites
Basic Python assignment, lists, tuples and function calls.

## Build the example
```python
original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])
```

## Walkthrough
1. Bind two names to one list and inspect identity with `is`.
2. Mutate through the second name and inspect the first name.
3. Create a shallow copy with `list(original)` and show that the outer list is different.
4. Add a nested list to the source and demonstrate that a shallow copy still shares that inner list.
5. Choose an explicit copy or immutable representation for the function's ownership contract.

## Observed output
```text
['red', 'blue']
True
True
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- `is` may appear true for some equal immutable values because implementations can reuse objects; never rely on interning for program logic.
- A tuple is immutable as a container, but an object stored inside it may still be mutable.
- `bool` is a subclass of `int`; validation that requires an integer but forbids booleans should test for `bool` explicitly.

## Project exercise
Implement `normalise_tags(tags)` so it returns a new list of stripped, non-empty tags without mutating the caller's list. Test empty input, whitespace-only values and repeated references to the original list.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.1 Objects, values and types.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types.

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
