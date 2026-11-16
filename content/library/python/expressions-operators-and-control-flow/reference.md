# Expressions, operators and control flow in Python

## Core concept
An expression produces a value; a statement performs an action such as binding a name or selecting a control-flow path. Python defines operator precedence, associativity and evaluation behavior. Parentheses should be used when they make business rules easier to read, even when precedence is already known. Comparisons can be chained (`low <= value < high`) and are not simply textual rewrites into independent comparisons.

The Boolean operators `and` and `or` short-circuit: the right operand is evaluated only when needed. They return one of their operands rather than necessarily returning a `bool`, which is useful for fallback expressions but can surprise code that expects a strict Boolean. Conditions use truth-value testing, so empty containers and numeric zero are false-like; a check for presence should be chosen carefully when zero or an empty string is a valid value.

`if`, `for` and `while` compound statements control execution. A `for` loop requests items from an iterator until it is exhausted; it is not limited to numeric ranges. A `while` loop repeats while its condition is truthy and needs a progress condition or explicit exit to avoid an infinite loop. Validate inputs before applying business rules, and test exact boundaries.

## Example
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

The rule has an explicit invalid-input path and a threshold boundary. Integer cents avoid introducing binary floating-point rounding into this illustrative money calculation. The `or` expression short-circuits when `member` is already true.

## Observed output
```text
8000
7200
9000
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A total of exactly 10,000 cents qualifies because the condition is `>=`, not `>`.
- Negative values are rejected before the discount rule is evaluated.
- Truth-value testing treats zero and empty containers as false; use explicit `is None` or length checks when those values are meaningful.

## Common misconceptions
- Forgetting operator precedence or relying on an opaque compound condition.
- Using `or` as if it always returned `True` or `False`.
- Using floating-point values for exact currency arithmetic without a rounding policy.
- Writing loops without a termination condition or progress invariant.

## Engineering guidance
- Name complex conditions and split rules into small functions.
- Test values immediately below, at and above every threshold.
- Use integer minor units or `decimal.Decimal` for monetary calculations.
- Prefer `for` over manually managed index loops when iterating an iterable.

## Sources reviewed
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.1 if; §8.2 while; §8.3 for.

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
