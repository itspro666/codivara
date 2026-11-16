import assert from 'node:assert/strict';

assert.equal('5' + 1, '51');
assert.equal('5' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log('coercion=51/4; NaN-same=true; signed-zero-distinct=true');
