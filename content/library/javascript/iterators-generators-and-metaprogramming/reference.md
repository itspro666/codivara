# Iterators, generators and metaprogramming — JavaScript reference

## Core contract
An iterable supplies an iterator through `Symbol.iterator`; an iterator returns objects containing `value` and `done`. Generator functions (`function*`) produce iterators and suspend at `yield`, preserving their execution state between requests. This supports lazy processing, but a generator is usually a one-shot iterator rather than a reusable array.

## Worked example
```javascript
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
```

## Why the example works
Calling the generator returns an iterator without running the full body. Each `next()` advances until the next `yield`; spreading consumes the remaining iterator. Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.

## Boundary and failure analysis
An iterator can be stateful and exhausted. Reusing the same generator does not restart it; call the generator function again to get a new iterator. Lazy iteration can reduce intermediate arrays but may retain captured data and still requires memory bounds for untrusted streams.

## Common misconceptions
- Assuming generator functions execute fully when called.
- Attempting to iterate the same generator repeatedly as if it were an array.
- Building an unbounded lazy pipeline without cancellation or backpressure.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Iterators and generators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators) — Iterator protocol, iterables, generator functions and yield.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and iteration support.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
