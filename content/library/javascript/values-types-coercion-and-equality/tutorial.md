# Practical lab: Values, types, coercion and equality

## Measurable outcome
Predict coercion and comparison outcomes, then write explicit conversion and validation logic.

## Prerequisites
Primitive values, operators and boolean expressions.

## Starting code
```javascript
import assert from 'node:assert/strict';

assert.equal('5' + 1, '51');
assert.equal('5' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log('coercion=51/4; NaN-same=true; signed-zero-distinct=true');
```

## Guided investigation
1. Run each assertion and explain the operator-specific conversion.
2. Change the text operand to an empty string, whitespace and an invalid numeric string.
3. Compare `===`, `==` and `Object.is` for `NaN`, `0` and `-0`.
4. Write a parser that rejects blank and non-finite numbers.
5. Add tests for valid, blank, malformed and boundary inputs.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a `parsePositiveQuantity` function that accepts only trimmed decimal integer text, rejects zero, negatives, exponent notation and unsafe integers, and reports typed errors for each failure class.

## Evidence required before publication
- Exact sample SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Data structures and types; primitive values, objects and conversion behavior.
- [Equality comparisons and sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness) — Strict equality, loose equality and Object.is comparison algorithms.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
