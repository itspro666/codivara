# Practical lab: Objects, prototypes and classes

## Measurable outcome
Model encapsulated state with a class and explain the inherited property lookup path.

## Prerequisites
Objects, property access, functions and constructors.

## Starting code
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

## Guided investigation
1. Run the base and derived classes and inspect their prototype relationship.
2. Compare `Object.hasOwn` with the `in` operator for an inherited property.
3. Attempt an invalid deposit and verify that the domain invariant is enforced.
4. Add an own property and compare it with a prototype method.
5. Explain why arbitrary user-controlled property names should not be written into an ordinary object without a key-safety policy.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Design a small class hierarchy for a fixed set of payment instruments, enforce private state invariants and write tests for inherited behavior and invalid state transitions.

## Evidence required before publication
- Exact sample SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) — Object properties, object creation and property access.
- [Using classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes) — Class declarations, constructors, fields, methods and inheritance.
- [Inheritance and the prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain) — Prototype lookup and property inheritance.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
