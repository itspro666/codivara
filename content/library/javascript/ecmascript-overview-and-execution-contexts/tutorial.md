# Practical lab: ECMAScript overview and execution contexts

## Measurable outcome
Explain which behavior belongs to ECMAScript, which behavior belongs to a host, and how a function call resolves lexical bindings.

## Prerequisites
Basic JavaScript expressions, functions and module files.

## Starting code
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

## Guided investigation
1. Run the example as an ECMAScript module, not as an assumed browser script.
2. Identify the module-level binding and the function-local binding.
3. Trace how the function resolves `moduleLabel` from its lexical environment.
4. Add a nested call and draw the conceptual call sequence without claiming the engine exposes it.
5. List one DOM API and one Node API and explain why neither is defined by the ECMAScript language specification.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Create a short call tree with two nested functions and one asynchronous continuation. Annotate which facts are specified by ECMAScript and which depend on the host's scheduling model.

## Evidence required before publication
- Exact sample SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [ECMAScript 2026 Language Specification — Execution Contexts](https://tc39.es/ecma262/2026/#sec-execution-contexts) — Section 9.4 Execution Contexts; running execution context and execution-context stack.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Language overview; execution model and JavaScript's first-class functions.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
