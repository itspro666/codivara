# ECMAScript overview and execution contexts — JavaScript reference

## Core contract
ECMAScript defines the language semantics; browser DOM APIs and Node.js APIs are host facilities layered around the language. The specification models evaluation with execution contexts and an execution-context stack. A function call creates an execution context with the state needed to evaluate that call; implementations do not expose the specification's internal stack as a general application API. Modules also have their own lexical environment and strict-mode semantics.

## Worked example
```javascript
import assert from 'node:assert/strict';

const moduleLabel = 'codivara';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall('scope'), 'codivara:SCOPE');
console.log(evaluateFunctionCall('scope'));
```

## Why the example works
The module-level binding is resolved from the function's outer lexical environment, while `callLocal` belongs to the function call. This illustrates lexical lookup across a call boundary; it does not reveal the engine's internal execution-context objects, which remain specification machinery.

## Boundary and failure analysis
A call stack is not a heap-object inspector, and recursive calls can exhaust the implementation's call stack. Host callbacks and jobs may run after the current synchronous execution completes; do not assume every asynchronous continuation is another ordinary nested function call.

## Common misconceptions
- Treating the ECMAScript specification as a browser or Node API catalogue.
- Assuming code can inspect the engine's internal execution-context stack directly.
- Confusing lexical scope with the lifetime of a single function call.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [ECMAScript 2026 Language Specification — Execution Contexts](https://tc39.es/ecma262/2026/#sec-execution-contexts) — Section 9.4 Execution Contexts; running execution context and execution-context stack.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Language overview; execution model and JavaScript's first-class functions.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
