# Objects, prototypes and classes — JavaScript reference

## Core contract
Objects hold own properties and have an internal prototype link used during property lookup. A class declaration provides constructor and inheritance syntax on top of JavaScript's prototype model; it does not create a separate class-based object system. Private fields (prefixed with `#`) are enforced by the language and are not ordinary string-keyed properties.

## Worked example
```javascript
import assert from 'node:assert/strict';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError('amount must be positive');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, 'balance'), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log('balance=105; prototype=savings-account');
```

## Why the example works
The subclass inherits methods through the prototype chain. The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.

## Boundary and failure analysis
Prototype lookup can find inherited properties that are not own properties. Do not treat an object as a plain dictionary for untrusted keys without considering prototypes; use `Object.hasOwn`, `Object.create(null)` or `Map` for the relevant data model. Private fields cannot be accessed by subclasses unless the declaring class exposes an API.

## Common misconceptions
- Assuming class methods are copied onto each instance.
- Using `in` when the requirement is to check own properties only.
- Mutating built-in prototypes or using object prototypes as an unguarded user-key store.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) — Object properties, object creation and property access.
- [Using classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes) — Class declarations, constructors, fields, methods and inheritance.
- [Inheritance and the prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain) — Prototype lookup and property inheritance.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
