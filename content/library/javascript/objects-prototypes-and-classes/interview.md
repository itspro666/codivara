# Objects, prototypes and classes — JavaScript interview

## Interview question
How do JavaScript classes relate to the prototype chain?

## Short answer
Class syntax is an abstraction over JavaScript's prototype-based inheritance. Instance property lookup checks own properties and then walks the prototype chain; class methods are generally stored on the prototype and shared by instances.

## Detailed answer
An object has an internal prototype link. If an own property is not found, lookup continues through the prototype chain until a matching property or the end (`null`) is reached. `class` and `extends` syntax create constructors and prototype relationships, while private fields provide language-enforced private state. A correct design distinguishes own from inherited properties, avoids modifying native prototypes, and uses maps or null-prototype objects for dictionary-like untrusted keys.

## Follow-up questions
1. What does Object.getPrototypeOf return?
2. How does `in` differ from Object.hasOwn?
3. Where are instance methods stored?
4. Can a subclass directly read a base class's private field?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
