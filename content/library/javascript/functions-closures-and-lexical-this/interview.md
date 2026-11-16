# Functions, closures and lexical this — JavaScript interview

## Interview question
What does a closure retain, and how is `this` different in an arrow function?

## Short answer
A closure retains access to the lexical environment where its function was created. An ordinary function's `this` depends on the call form, whereas an arrow function captures `this` from its surrounding lexical context.

## Detailed answer
Functions are objects and can be returned by factories or passed as callbacks. The returned function continues to resolve identifiers from the lexical environment created with it, which supports encapsulated state. `this` is not another lexical identifier for ordinary functions: method calls, plain calls, `call`/`apply`/`bind` and strict mode affect its value. Arrow functions intentionally have no own `this`, `arguments` or `super` binding. Correct design chooses the function form that matches the callback's receiver contract.

## Follow-up questions
1. What is a closure's lexical environment?
2. How does a detached method lose its receiver?
3. Can `bind` replace an arrow function's `this`?
4. When can closures retain memory longer than expected?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
