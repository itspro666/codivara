# Arrays, maps, sets and built-in collections — JavaScript interview

## Interview question
When would you choose Map or Set instead of an Array or plain object?

## Short answer
Use Array for ordered indexed sequences and transformation pipelines, Map for key/value lookup with arbitrary keys, and Set when uniqueness is the primary requirement. The collections use defined equality and iteration-order rules that affect results.

## Detailed answer
Arrays suit sequences and indexed access. Map supports any key value and iterates entries in insertion order. Set stores unique values and uses SameValueZero equality, including treating NaN as equal to itself. Object keys in Map/Set are compared by identity, not by recursively comparing contents. Typed arrays represent numeric binary data views with fixed element types. The data structure should follow the application's required lookup, ordering, equality and memory semantics.

## Follow-up questions
1. How does Map handle two objects with identical properties?
2. What does Set use for equality?
3. What is a sparse array?
4. How does a typed array differ from Array?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

```javascript
import assert from 'node:assert/strict';

const orders = [{ id: 'a', total: 12 }, { id: 'b', total: 5 }, { id: 'c', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get('b').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log('orders=3; qualifying=2; unique-total=12');
```

## Source sections checked
- [Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections) — Arrays, array methods, sparse arrays and typed arrays overview.
- [Keyed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections) — Map, Set, insertion order and SameValueZero key semantics.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and ArrayBuffer-backed binary data.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
