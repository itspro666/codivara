# Practical lab: Functions, scope and closures in Python

## Measurable learning outcome
Build a stateful callable with a closure and verify that separate factory calls do not share state.

## Prerequisites
Function calls, local variables, parameters, return values and nested functions.

## Build the example
```python
def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(2)
print(counter())
print(counter(3))
```

## Walkthrough
1. Read `make_counter` and identify the outer and inner function scopes.
2. Call the factory twice and store the returned functions separately.
3. Increment each counter and prove that the captured `count` cells are independent.
4. Try a negative step and decide whether the API should allow it or validate it.
5. Add a test showing the returned function remains usable after the factory frame has returned.

## Observed output
```text
3
6
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A closure keeps the captured binding alive after the outer function returns.
- A loop that creates callbacks can capture the same changing loop variable; bind the intended value or use a helper scope.
- A mutable default argument is shared across calls because it is created once when the function is defined.

## Project exercise
Implement `make_rate_limiter(limit)` as a closure that counts accepted calls. Define whether a rejected call changes the count and test that separate limiters have independent state.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.7 Function definitions.
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.2 Naming and binding; §4.2.2 Resolution of names.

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
