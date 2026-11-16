# Interview preparation: Expressions, operators and control flow in Python

## Interview question
How do Python's `and` and `or` operators evaluate, and how would you test a threshold-based control-flow rule?

## Interview-ready short answer
`and` and `or` short-circuit and return one of their operands. A reliable threshold rule validates inputs first, makes boundary operators explicit and tests values below, at and above the boundary.

## Detailed technical answer
Python conditions use truth-value testing, not just literal `True` or `False`. `and` evaluates its right operand only when the left operand is truthy; `or` evaluates its right operand only when the left operand is false-like. The result is an operand, so an expression such as `value or fallback` may return a non-Boolean object. `if`, `for` and `while` control execution using expressions and suites. Chained comparisons evaluate the shared operand once and express range checks clearly. For business rules, reject invalid inputs before evaluating a decision, make inclusive/exclusive boundaries deliberate, and test values immediately below, exactly at and immediately above thresholds. Avoid floats for exact financial amounts unless a decimal and rounding policy is defined.

## Misconceptions and probing points
- Forgetting operator precedence or relying on an opaque compound condition.
- Using `or` as if it always returned `True` or `False`.
- Using floating-point values for exact currency arithmetic without a rounding policy.
- Writing loops without a termination condition or progress invariant.

## Follow-up questions
1. Why does `value or default` replace a valid zero?
2. How does a chained comparison differ from an `and` expression?
3. What is the difference between iterating a list and iterating `range(len(list))`?
4. How do you detect an off-by-one threshold defect?

## Interviewer intent
Assesses operator semantics, readable control-flow design and the candidate's method for finding boundary defects in business logic.

## Source basis
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.1 if; §8.2 while; §8.3 for.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
