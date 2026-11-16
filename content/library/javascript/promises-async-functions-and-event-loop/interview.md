# Promises, async functions and event loop — JavaScript interview

## Interview question
What does `await` do, and why does it not make CPU-bound JavaScript parallel?

## Short answer
`await` suspends the current async function until its promise settles and resumes it through asynchronous scheduling. Synchronous CPU work still runs on the current agent and can block the event loop; parallel CPU execution requires workers or another execution agent.

## Detailed answer
Promises model eventual completion and support composition through chaining, `Promise.all`, `Promise.race` and related methods. Promise reactions run asynchronously after the current synchronous work. `await` is syntax over promise-based continuation; it does not itself create a thread. A rejected promise propagates as an exception at the await point unless handled. Systems must define cancellation, timeout, concurrency limits and cleanup separately from the promise's settlement.

## Follow-up questions
1. What is the difference between a promise job and a timer callback?
2. Does Promise.all cancel its remaining inputs?
3. How do you propagate AbortSignal?
4. When should CPU-intensive work use a worker?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
