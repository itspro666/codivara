# Practical lab: Functions, closures and lexical this

## Measurable outcome
Use a closure to encapsulate state and predict `this` for ordinary functions and arrow functions.

## Prerequisites
Function parameters, return values, classes and object methods.

## Starting code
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

## Guided investigation
1. Run the multiplier factory and create two multipliers with different captured values.
2. Pass the arrow reader as a callback and inspect the retained instance value.
3. Detach an ordinary method and observe how its receiver differs.
4. Use `bind` where a fixed ordinary-function receiver is required.
5. Review captured values and release references when a long-lived closure is no longer needed.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a callback-based event adapter that uses a closure for private configuration and does not accidentally depend on a changing caller `this` value.

## Evidence required before publication
- Exact sample SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions) — Function declarations, parameters, return values and function scope.
- [Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures) — Lexical environments, closure lifetime and loop capture.
- [this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) — Call-site binding and lexical behavior of arrow functions.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
