# Errors, debugging and memory behavior — JavaScript interview

## Interview question
How should application errors preserve low-level causes, and what guarantees does WeakMap provide for memory behavior?

## Short answer
Wrap an underlying exception with an Error that includes a `cause` so diagnostic context is preserved. WeakMap holds keys weakly and is not enumerable, but applications cannot use it to observe or force garbage-collection timing.

## Detailed answer
A boundary layer can translate a low-level exception into domain context while chaining the cause for logs and diagnostics. It should catch only errors it can handle and avoid exposing sensitive details to callers. Garbage collection reclaims unreachable objects at runtime-controlled times. WeakMap keys are weakly held and cannot be enumerated, which is useful for metadata without a strong ownership list; it does not guarantee when collection happens. Resource cleanup must use explicit lifecycle APIs rather than waiting for GC.

## Follow-up questions
1. Why use Error cause?
2. When should an exception be translated?
3. Can WeakMap keys be enumerated?
4. Why is garbage-collection timing not a business-logic contract?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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

## Source sections checked
- [Control flow and error handling](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling) — throw, try/catch/finally and Error objects.
- [Memory management](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management) — Reachability, garbage collection and memory leaks.
- [WeakMap](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap) — Weakly held object keys and non-enumerable keyed metadata.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `36bad493bb4a159e06d80438daa0d994bba1fca91721d43939039d9b44636b35`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
