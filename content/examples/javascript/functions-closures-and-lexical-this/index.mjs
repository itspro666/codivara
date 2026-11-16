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
