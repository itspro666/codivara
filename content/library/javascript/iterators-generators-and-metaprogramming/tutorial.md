# Practical lab: Iterators, generators and metaprogramming

## Measurable outcome
Implement and consume a lazy generator while handling invalid bounds and one-shot iterator state.

## Prerequisites
Arrays, loops, functions and iterable collections.

## Starting code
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

## Guided investigation
1. Run the generator and inspect the first `next()` result.
2. Consume the remainder with `for...of` and with spread syntax.
3. Attempt to consume the exhausted iterator a second time.
4. Test invalid page sizes and an empty input sequence.
5. Design a generator for paginated records and explain where a streaming source needs backpressure.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Write a generator that emits fixed-size pages from a large input source, validates the page size, supports early consumer termination and never materializes the entire source at once.

## Evidence required before publication
- Exact sample SHA-256: `8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Iterators and generators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators) — Iterator protocol, iterables, generator functions and yield.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and iteration support.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
