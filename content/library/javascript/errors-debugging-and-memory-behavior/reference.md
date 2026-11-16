# Errors, debugging and memory behavior — JavaScript reference

## Core contract
JavaScript errors should normally be represented by Error objects and handled at a layer that can recover or add useful context. The Error `cause` option preserves an underlying failure when wrapping it. Memory management is reachability-based; garbage collection timing is not deterministic. WeakMap can associate metadata with object keys without creating a strong reference to those keys, but it is not enumerable and does not prove that a key has been collected.

## Worked example
```javascript
import assert from 'node:assert/strict';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error('Settings payload is invalid JSON', { cause });
  }
}
assert.throws(() => parseSettings('{'), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: 'connection-7' };
diagnostics.set(connection, { lastEvent: 'connected' });
assert.equal(diagnostics.get(connection).lastEvent, 'connected');
console.log('cause=SyntaxError; weak-metadata=attached');
```

## Why the example works
The parsing function adds domain context while retaining the original SyntaxError as `cause`. The WeakMap attaches diagnostic metadata to the connection object without making the map an enumerable owner of every key. The example deliberately makes no claim about when garbage collection occurs.

## Boundary and failure analysis
A WeakMap key can be collected only when no other strong references keep it reachable; the program cannot enumerate WeakMap keys or force a particular collection time. Catching an error and continuing without a recovery policy hides failure. Avoid logging credentials, tokens or personal data while debugging.

## Common misconceptions
- Throwing strings instead of Error objects for application failures.
- Discarding an underlying exception when adding context.
- Using forced-GC timing or WeakMap non-enumerability as a correctness guarantee.
- Assuming a garbage collector will promptly release external resources.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Control flow and error handling](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling) — throw, try/catch/finally and Error objects.
- [Memory management](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management) — Reachability, garbage collection and memory leaks.
- [WeakMap](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap) — Weakly held object keys and non-enumerable keyed metadata.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `36bad493bb4a159e06d80438daa0d994bba1fca91721d43939039d9b44636b35`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
