# Bindings, scope and control flow — JavaScript reference

## Core contract
`let` and `const` create block-scoped lexical bindings; `var` is function- or globally scoped and has different hoisting behavior. A lexical binding exists in its scope before initialization but cannot be accessed in the temporal dead zone. `const` prevents rebinding, not mutation of an object stored in the binding. Control-flow statements determine which paths and loop iterations execute.

## Worked example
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

## Why the example works
The loop's `let` binding creates the expected per-iteration lexical value captured by each function. The `const` binding cannot be reassigned, but its referenced object may still be mutated. The example makes both rules observable.

## Boundary and failure analysis
Using `var` in the loop would make all closures observe the same function-scoped binding after the loop. Accessing a `let` or `const` before its declaration initializes it throws a ReferenceError; this is not equivalent to reading an initialized `undefined` value.

## Common misconceptions
- Assuming `const` makes an object deeply immutable.
- Using `var` without accounting for function scope and hoisting.
- Confusing temporal-dead-zone access with a variable whose value is undefined.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Declarations, variable scope and temporal dead zone.
- [Statements and declarations](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements) — Block control flow, `let`, `const`, `var`, loops and declaration placement.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
