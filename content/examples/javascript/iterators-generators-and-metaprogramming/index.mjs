import assert from 'node:assert/strict';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError('size must be a positive integer');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log('first=1,2; remaining=3,4|5; invalid-size=RangeError');
