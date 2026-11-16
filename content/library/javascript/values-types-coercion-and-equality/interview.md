# Values, types, coercion and equality — JavaScript interview

## Interview question
How do `==`, `===` and `Object.is` differ, and which should be used for input validation?

## Short answer
`==` performs abstract equality with coercion, `===` uses strict equality without that coercion, and `Object.is` uses SameValue semantics that treat `NaN` as equal to itself and distinguish signed zero. Validation should parse and validate input explicitly, not rely on a comparison operator to coerce it.

## Detailed answer
For example, `'5' + 1` produces a string while `'5' - 1` produces a number. Loose equality may convert operands before comparison, which can make values such as `1` and `true` compare equal. Strict equality avoids that coercion but still treats `NaN` as unequal to itself and positive/negative zero as equal. Object.is differs on those edge cases. Production validation should define its accepted textual grammar, parse explicitly, check finiteness and range, and return a clear failure result.

## Follow-up questions
1. Why does `NaN !== NaN`?
2. How does `Number.isNaN` differ from the global `isNaN`?
3. When is Object.is useful?
4. Why is implicit coercion dangerous at an API boundary?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
