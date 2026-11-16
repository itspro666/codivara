# Functions, closures and lexical this — JavaScript reference

## Core contract
Functions are first-class values that can be passed, returned and stored. A closure retains access to the lexical environment in which its function was created. For ordinary functions, `this` is determined by the call form (or explicit binding); arrow functions do not create their own `this` and capture it lexically from the surrounding context.

## Worked example
```javascript
import assert from 'node:assert/strict';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log('closure=8; lexical-this=3');
```

## Why the example works
`multiplyBy` returns a function that retains `factor`. The arrow property `reader` captures the instance's `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.

## Boundary and failure analysis
An ordinary method detached from its object may receive an unexpected `this` when called. Arrow functions cannot be rebound with `call`, `apply` or `bind` to replace their lexical `this`; use them when lexical capture is intended, not as a universal method replacement.

## Common misconceptions
- Assuming `this` is selected by where a function is written rather than how it is called.
- Using arrow functions for methods that need a dynamic receiver.
- Creating long-lived closures that retain large object graphs unintentionally.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions) — Function declarations, parameters, return values and function scope.
- [Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures) — Lexical environments, closure lifetime and loop capture.
- [this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) — Call-site binding and lexical behavior of arrow functions.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
