# Bindings, scope and control flow — JavaScript interview

## Interview question
What is the practical difference between `var`, `let` and `const`?

## Short answer
`var` is function-scoped and hoisted with `undefined` initialization; `let` and `const` are block-scoped lexical bindings with a temporal dead zone. `const` prevents reassignment but does not deeply freeze referenced objects.

## Detailed answer
Block scope keeps loop and branch variables local to the intended region. Per-iteration `let` bindings allow closures to retain distinct values. `var` is visible throughout its function and can create the classic closure-in-a-loop bug. `const` communicates a stable binding but object properties may still change. Good code selects the narrowest binding lifetime and uses explicit control flow for termination and error paths.

## Follow-up questions
1. What is the temporal dead zone?
2. How does `let` behave in a `for` loop?
3. Does `const` make nested object properties immutable?
4. When is `var` still encountered in production code?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
