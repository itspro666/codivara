# Arrays, maps, sets and built-in collections — JavaScript reference

## Core contract
Arrays are ordered indexed collections and may contain sparse slots; `map`, `filter` and `reduce` express transformations but do not automatically validate input. `Map` stores key/value pairs and supports arbitrary key types; `Set` stores unique values. Typed arrays provide fixed element-type views over binary buffers and are not interchangeable with ordinary arrays.

## Worked example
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

## Why the example works
The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order. The reduction then operates on the distinct values.

## Boundary and failure analysis
`map` and `filter` skip sparse holes, and object equality in Map/Set uses object identity rather than deep structural comparison. Mutating an array while iterating can change which elements are visited. Choose data structures based on ordering, lookup and equality requirements.

## Common misconceptions
- Assuming Map compares object keys by their contents.
- Treating a sparse array slot as identical to an explicit `undefined` element.
- Using a typed array as if it supported every normal Array operation.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections) — Arrays, array methods, sparse arrays and typed arrays overview.
- [Keyed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections) — Map, Set, insertion order and SameValueZero key semantics.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and ArrayBuffer-backed binary data.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
