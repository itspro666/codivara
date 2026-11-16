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
