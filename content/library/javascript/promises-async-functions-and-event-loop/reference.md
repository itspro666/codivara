# Promises, async functions and event loop — JavaScript reference

## Core contract
A Promise represents the eventual fulfillment or rejection of an asynchronous operation. `.then` callbacks and `await` continuations are scheduled as promise jobs; `await` pauses the surrounding async function, not the entire JavaScript agent. `Promise.all` aggregates completion and rejects when an input promise rejects, but it does not automatically cancel the remaining operations.

## Worked example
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

## Why the example works
The synchronous statements run before the promise reaction. Awaiting `ready` observes the completed reaction and returns its transformed value. `Promise.all` preserves input order in the fulfillment array even when operations complete at different times.

## Boundary and failure analysis
An async function can still block the event loop if it runs CPU-heavy synchronous work before yielding. A rejected promise must be handled or propagated. `Promise.all` fail-fast behavior does not stop other input operations, so cancellation needs an explicit cooperative mechanism such as AbortController where supported.

## Common misconceptions
- Assuming `async` moves CPU-heavy work to another thread.
- Forgetting to return or await a promise inside a chain.
- Assuming Promise.all cancels every remaining operation after one rejection.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) — Promise chaining, composition, error handling and timing.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Asynchronous programming and event-loop overview.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
