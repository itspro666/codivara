# Practical lab: Arrays, maps, sets and built-in collections

## Measurable outcome
Select an appropriate collection and build an explicit transformation pipeline.

## Prerequisites
Arrays, objects, callback functions and basic iteration.

## Starting code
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

## Guided investigation
1. Create an array of records with stable IDs and numeric values.
2. Build a Map for keyed access and verify a missing-key result.
3. Filter and map the values needed by a report.
4. Use Set to deduplicate and explain the equality rule it applies.
5. Compare an ordinary Array with a Uint8Array and document the different element/storage contract.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build an in-memory order summary that supports lookup by ID, distinct customer IDs, stable insertion order and a computed total; test duplicate records and missing keys.

## Evidence required before publication
- Exact sample SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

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
