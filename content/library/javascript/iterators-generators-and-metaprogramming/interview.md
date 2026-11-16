# Iterators, generators and metaprogramming — JavaScript interview

## Interview question
How does a generator implement the iterable/iterator contract, and what is its lifecycle?

## Short answer
Calling a generator function creates a generator object that implements the iterator protocol. Its body runs incrementally as `next()` is called, pauses at `yield`, and continues from that point. Once done, that generator is exhausted; call the generator function again for a fresh iterator.

## Detailed answer
The iterable protocol exposes `Symbol.iterator`, while the iterator protocol provides `next()` results with `value` and `done`. Generator functions provide a concise stateful implementation: local variables persist across yields and execution resumes on the next request. This enables lazy transformations and early termination, but does not guarantee bounded memory or backpressure by itself. The consumer and source must define lifecycle, failure and cancellation behavior.

## Follow-up questions
1. What is the difference between an iterable and an iterator?
2. When does generator code begin executing?
3. What happens after done becomes true?
4. How can a lazy pipeline still consume excessive memory?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
