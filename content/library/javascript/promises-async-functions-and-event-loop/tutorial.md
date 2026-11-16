# Practical lab: Promises, async functions and event loop

## Measurable outcome
Trace synchronous work and promise reactions, then compose asynchronous operations with explicit error/cancellation handling.

## Prerequisites
Functions, callbacks, promises and exception handling.

## Starting code
```javascript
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
```

## Guided investigation
1. Run the ordering assertions and distinguish synchronous statements from promise jobs.
2. Replace one fulfilled promise with a rejection and handle it at the appropriate layer.
3. Use Promise.all for independent operations and inspect result ordering.
4. Add a slow operation and a cooperative cancellation token or AbortSignal.
5. Move CPU-heavy work to an appropriate worker or server-side execution boundary rather than assuming await makes it parallel.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a concurrent request coordinator with a concurrency bound, one AbortController per request group, deterministic aggregation and tests for rejection and caller cancellation.

## Evidence required before publication
- Exact sample SHA-256: `a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) — Promise chaining, composition, error handling and timing.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Asynchronous programming and event-loop overview.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
