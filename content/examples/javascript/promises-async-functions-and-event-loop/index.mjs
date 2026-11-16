import assert from 'node:assert/strict';

const order = ['synchronous'];
const ready = Promise.resolve('ready').then((value) => {
  order.push('promise-job');
  return value.toUpperCase();
});
order.push('after-scheduling');
const result = await ready;
assert.deepEqual(order, ['synchronous', 'after-scheduling', 'promise-job']);
assert.equal(result, 'READY');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log('order=synchronous,after-scheduling,promise-job; all=5');
