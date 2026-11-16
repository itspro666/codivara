import assert from 'node:assert/strict';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: 'draft' };
settings.mode = 'review'; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, 'review');
console.log('loop-bindings=0,1,2; const-object=mutable');
