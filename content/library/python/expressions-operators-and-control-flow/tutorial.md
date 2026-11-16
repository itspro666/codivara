# Practical lab: Expressions, operators and control flow in Python

## Measurable learning outcome
Encode a business rule with an explicit validation path and prove its threshold behavior using boundary tests.

## Prerequisites
Integer values, Boolean expressions, function definitions and `for` loops.

## Build the example
```python
def discount_cents(subtotal_cents: int, member: bool) -> int:
    if subtotal_cents < 0:
        raise ValueError("subtotal cannot be negative")
    if member or subtotal_cents >= 10_000:
        return subtotal_cents * 9 // 10
    return subtotal_cents


for subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):
    print(discount_cents(subtotal, member))
```

## Walkthrough
1. Read the function contract: the input is a non-negative integer number of cents.
2. Trace each input through validation and the short-circuiting membership/threshold condition.
3. Run the three included examples and compare their results to the rule.
4. Add tests for -1, 9,999, 10,000 and 10,001 cents.
5. Refactor the condition into a named predicate only if it improves readability without changing behavior.

## Observed output
```text
8000
7200
9000
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A total of exactly 10,000 cents qualifies because the condition is `>=`, not `>`.
- Negative values are rejected before the discount rule is evaluated.
- Truth-value testing treats zero and empty containers as false; use explicit `is None` or length checks when those values are meaningful.

## Project exercise
Add a maximum discount cap and a separate rule for an empty cart. Specify how the new rules interact, then add tests for every boundary and for both Boolean branches.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.1 if; §8.2 while; §8.3 for.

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
