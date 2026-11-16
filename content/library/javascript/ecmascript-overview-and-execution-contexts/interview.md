# ECMAScript overview and execution contexts — JavaScript interview

## Interview question
What is an execution context in ECMAScript, and why is it not the same thing as a JavaScript object an application can inspect?

## Short answer
An execution context is a specification model for tracking evaluation state. The running context is the top of an agent's execution-context stack, but this internal specification machinery is not exposed as a normal application object.

## Detailed answer
When control transfers to executable code that is not part of the currently running context, ECMAScript models a new execution context and pushes it on the agent's stack. That context carries implementation-specific state needed for evaluation. Lexical environments determine how identifiers resolve, while the host supplies APIs such as DOM or Node modules. A strong answer separates normative language semantics from host APIs and from implementation diagnostics.

## Follow-up questions
1. What does an execution context stack model?
2. How is lexical scope different from the call stack?
3. Which APIs are defined by browsers rather than ECMAScript?
4. Why should code avoid depending on engine-private execution state?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
