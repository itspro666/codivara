# Values, types, coercion and equality — JavaScript reference

## Core contract
JavaScript is dynamically typed: values have types, while bindings do not permanently constrain the types later assigned to them. Operators may trigger implicit coercion, and three comparison families have different semantics: `===`, `==`, and `Object.is`. `NaN` is unequal to itself under `===`, while `Object.is(NaN, NaN)` is true; `Object.is` distinguishes positive and negative zero.

## Worked example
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

## Why the example works
The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion. Loose equality performs specified coercions; strict equality does not. `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.

## Boundary and failure analysis
Implicit conversion is context-sensitive and can make input validation surprising. Parse untrusted text explicitly, check `Number.isFinite`, define empty-string and whitespace behavior, and choose one equality operation deliberately. Do not use loose equality as a substitute for validation.

## Common misconceptions
- Assuming `+` always means numeric addition.
- Using `==` in validation without understanding the coercion table.
- Assuming `NaN === NaN` or that `0` and `-0` are identical under every comparison algorithm.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Data structures and types; primitive values, objects and conversion behavior.
- [Equality comparisons and sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness) — Strict equality, loose equality and Object.is comparison algorithms.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
