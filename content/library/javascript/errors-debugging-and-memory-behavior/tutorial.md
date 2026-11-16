# Practical lab: Errors, debugging and memory behavior

## Measurable outcome
Wrap a low-level parsing error with application context and associate non-owning metadata with an object.

## Prerequisites
JSON parsing, try/catch, objects and garbage-collection basics.

## Starting code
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

## Guided investigation
1. Run valid and malformed JSON inputs and inspect the error cause chain.
2. Add a custom error type for one domain-specific validation failure.
3. Attach diagnostics to a live object through WeakMap and retrieve them.
4. Remove all application references to a test object and explain why collection timing cannot be asserted deterministically.
5. Review logs for secrets and define which error details may safely reach a user.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a parser that preserves the original cause, maps known validation errors to safe user messages and stores non-sensitive diagnostics using object-keyed metadata. Include tests for malformed and valid payloads.

## Evidence required before publication
- Exact sample SHA-256: `36bad493bb4a159e06d80438daa0d994bba1fca91721d43939039d9b44636b35`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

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
