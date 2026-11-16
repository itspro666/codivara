# Practical lab: Bindings, scope and control flow

## Measurable outcome
Choose an appropriate binding form and predict closure behavior in loops and blocks.

## Prerequisites
Variables, functions, arrays and basic loops.

## Starting code
```javascript
import assert from 'node:assert/strict';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: 'draft' };
settings.mode = 'review'; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, 'review');
console.log('loop-bindings=0,1,2; const-object=mutable');
```

## Guided investigation
1. Run the closure loop with `let` and inspect the captured values.
2. Replace `let` with `var` and explain why the observed values change.
3. Attempt a read before a lexical declaration and identify the ReferenceError.
4. Mutate an object held by `const`, then attempt to reassign the binding.
5. Use `if`, `switch`, `for...of` and `break` to implement a small decision process.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build a rate-limited retry loop with a maximum number of attempts, block-scoped loop state and explicit termination on success or permanent failure.

## Evidence required before publication
- Exact sample SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Declarations, variable scope and temporal dead zone.
- [Statements and declarations](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements) — Block control flow, `let`, `const`, `var`, loops and declaration placement.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
