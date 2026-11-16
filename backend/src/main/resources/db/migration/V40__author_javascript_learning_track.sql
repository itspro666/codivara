-- Codivara V40: topic-specific JavaScript curriculum authoring and exact official source mapping.

-- UPDATE-only: existing topic/content IDs and relationships are preserved.

-- Every record remains DRAFT; trusted-runner, browser-runner and editorial gates remain pending.

-- Apply only after a verified MySQL 8.4 backup and clean/existing-schema rehearsal.

SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='ECMAScript overview and execution contexts — JavaScript reference',
    x.summary='ECMAScript overview and execution contexts in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# ECMAScript overview and execution contexts — JavaScript reference

## Core contract
ECMAScript defines the language semantics; browser DOM APIs and Node.js APIs are host facilities layered around the language. The specification models evaluation with execution contexts and an execution-context stack. A function call creates an execution context with the state needed to evaluate that call; implementations do not expose the specification''s internal stack as a general application API. Modules also have their own lexical environment and strict-mode semantics.

## Worked example
```javascript
import assert from ''node:assert/strict'';

const moduleLabel = ''codivara'';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall(''scope''), ''codivara:SCOPE'');
console.log(evaluateFunctionCall(''scope''));
```

## Why the example works
The module-level binding is resolved from the function''s outer lexical environment, while `callLocal` belongs to the function call. This illustrates lexical lookup across a call boundary; it does not reveal the engine''s internal execution-context objects, which remain specification machinery.

## Boundary and failure analysis
A call stack is not a heap-object inspector, and recursive calls can exhaust the implementation''s call stack. Host callbacks and jobs may run after the current synchronous execution completes; do not assume every asynchronous continuation is another ordinary nested function call.

## Common misconceptions
- Treating the ECMAScript specification as a browser or Node API catalogue.
- Assuming code can inspect the engine''s internal execution-context stack directly.
- Confusing lexical scope with the lifetime of a single function call.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [ECMAScript 2026 Language Specification — Execution Contexts](https://tc39.es/ecma262/2026/#sec-execution-contexts) — Section 9.4 Execution Contexts; running execution context and execution-context stack.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Language overview; execution model and JavaScript''s first-class functions.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const moduleLabel = ''codivara'';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall(''scope''), ''codivara:SCOPE'');
console.log(evaluateFunctionCall(''scope''));',
    x.expected_output=NULL,
    x.explanation='The module-level binding is resolved from the function''s outer lexical environment, while `callLocal` belongs to the function call. This illustrates lexical lookup across a call boundary; it does not reveal the engine''s internal execution-context objects, which remain specification machinery.',
    x.common_mistakes='- Treating the ECMAScript specification as a browser or Node API catalogue.
- Assuming code can inspect the engine''s internal execution-context stack directly.
- Confusing lexical scope with the lifetime of a single function call.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts',
    x.code_sha256='12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='ecmascript-overview-and-execution-contexts' AND x.slug='ecmascript-overview-and-execution-contexts-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='ECMAScript overview and execution contexts — practical JavaScript lab',
    x.summary='ECMAScript overview and execution contexts in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='45',
    x.prerequisites='Basic JavaScript expressions, functions and module files.',
    x.content_markdown='# Practical lab: ECMAScript overview and execution contexts

## Measurable outcome
Explain which behavior belongs to ECMAScript, which behavior belongs to a host, and how a function call resolves lexical bindings.

## Prerequisites
Basic JavaScript expressions, functions and module files.

## Starting code
```javascript
import assert from ''node:assert/strict'';

const moduleLabel = ''codivara'';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall(''scope''), ''codivara:SCOPE'');
console.log(evaluateFunctionCall(''scope''));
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
Create a short call tree with two nested functions and one asynchronous continuation. Annotate which facts are specified by ECMAScript and which depend on the host''s scheduling model.

## Evidence required before publication
- Exact sample SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [ECMAScript 2026 Language Specification — Execution Contexts](https://tc39.es/ecma262/2026/#sec-execution-contexts) — Section 9.4 Execution Contexts; running execution context and execution-context stack.
- [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview) — Language overview; execution model and JavaScript''s first-class functions.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const moduleLabel = ''codivara'';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall(''scope''), ''codivara:SCOPE'');
console.log(evaluateFunctionCall(''scope''));',
    x.expected_output=NULL,
    x.walkthrough='The module-level binding is resolved from the function''s outer lexical environment, while `callLocal` belongs to the function call. This illustrates lexical lookup across a call boundary; it does not reveal the engine''s internal execution-context objects, which remain specification machinery.',
    x.project_exercise='Create a short call tree with two nested functions and one asynchronous continuation. Annotate which facts are specified by ECMAScript and which depend on the host''s scheduling model.',
    x.official_source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='12c1647be57478e49d0c0bd32747957aed3d85235c7b267dee77a4bbd7144fca'
WHERE l.slug='javascript' AND t.slug='ecmascript-overview-and-execution-contexts' AND x.slug='ecmascript-overview-and-execution-contexts-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='ECMAScript overview and execution contexts — JavaScript interview',
    x.question_text='What is an execution context in ECMAScript, and why is it not the same thing as a JavaScript object an application can inspect?',
    x.short_answer='An execution context is a specification model for tracking evaluation state. The running context is the top of an agent''s execution-context stack, but this internal specification machinery is not exposed as a normal application object.',
    x.detailed_answer='When control transfers to executable code that is not part of the currently running context, ECMAScript models a new execution context and pushes it on the agent''s stack. That context carries implementation-specific state needed for evaluation. Lexical environments determine how identifiers resolve, while the host supplies APIs such as DOM or Node modules. A strong answer separates normative language semantics from host APIs and from implementation diagnostics.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const moduleLabel = ''codivara'';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall(''scope''), ''codivara:SCOPE'');
console.log(evaluateFunctionCall(''scope''));',
    x.expected_output=NULL,
    x.follow_up_questions='1. What does an execution context stack model?
2. How is lexical scope different from the call stack?
3. Which APIs are defined by browsers rather than ECMAScript?
4. Why should code avoid depending on engine-private execution state?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about ECMAScript overview and execution contexts, host boundaries and evidence-based validation.',
    x.official_source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='ecmascript-overview-and-execution-contexts' AND x.slug='ecmascript-overview-and-execution-contexts-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='ECMAScript 2026 Language Specification — Execution Contexts', s.source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts', s.source_section_hint='Section 9.4 Execution Contexts; running execution context and execution-context stack',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='ecmascript-overview-and-execution-contexts-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='ECMAScript 2026 Language Specification — Execution Contexts', s.source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts', s.source_section_hint='Section 9.4 Execution Contexts; running execution context and execution-context stack',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='ecmascript-overview-and-execution-contexts-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='ECMAScript 2026 Language Specification — Execution Contexts', s.source_url='https://tc39.es/ecma262/2026/#sec-execution-contexts', s.source_section_hint='Section 9.4 Execution Contexts; running execution context and execution-context stack',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='ecmascript-overview-and-execution-contexts-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Values, types, coercion and equality — JavaScript reference',
    x.summary='Values, types, coercion and equality in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Values, types, coercion and equality — JavaScript reference

## Core contract
JavaScript is dynamically typed: values have types, while bindings do not permanently constrain the types later assigned to them. Operators may trigger implicit coercion, and three comparison families have different semantics: `===`, `==`, and `Object.is`. `NaN` is unequal to itself under `===`, while `Object.is(NaN, NaN)` is true; `Object.is` distinguishes positive and negative zero.

## Worked example
```javascript
import assert from ''node:assert/strict'';

assert.equal(''5'' + 1, ''51'');
assert.equal(''5'' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log(''coercion=51/4; NaN-same=true; signed-zero-distinct=true'');
```

## Why the example works
The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion. Loose equality performs specified coercions; strict equality does not. `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.

## Boundary and failure analysis
Implicit conversion is context-sensitive and can make input validation surprising. Parse untrusted text explicitly, check `Number.isFinite`, define empty-string and whitespace behavior, and choose one equality operation deliberately. Do not use loose equality as a substitute for validation.

## Common misconceptions
- Assuming `+` always means numeric addition.
- Using `==` in validation without understanding the coercion table.
- Assuming `NaN === NaN` or that `0` and `-0` are identical under every comparison algorithm.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Data structures and types; primitive values, objects and conversion behavior.
- [Equality comparisons and sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness) — Strict equality, loose equality and Object.is comparison algorithms.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

assert.equal(''5'' + 1, ''51'');
assert.equal(''5'' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log(''coercion=51/4; NaN-same=true; signed-zero-distinct=true'');',
    x.expected_output=NULL,
    x.explanation='The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion. Loose equality performs specified coercions; strict equality does not. `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.',
    x.common_mistakes='- Assuming `+` always means numeric addition.
- Using `==` in validation without understanding the coercion table.
- Assuming `NaN === NaN` or that `0` and `-0` are identical under every comparison algorithm.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.code_sha256='79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='values-types-coercion-and-equality' AND x.slug='values-types-coercion-and-equality-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Values, types, coercion and equality — practical JavaScript lab',
    x.summary='Values, types, coercion and equality in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='45',
    x.prerequisites='Primitive values, operators and boolean expressions.',
    x.content_markdown='# Practical lab: Values, types, coercion and equality

## Measurable outcome
Predict coercion and comparison outcomes, then write explicit conversion and validation logic.

## Prerequisites
Primitive values, operators and boolean expressions.

## Starting code
```javascript
import assert from ''node:assert/strict'';

assert.equal(''5'' + 1, ''51'');
assert.equal(''5'' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log(''coercion=51/4; NaN-same=true; signed-zero-distinct=true'');
```

## Guided investigation
1. Run each assertion and explain the operator-specific conversion.
2. Change the text operand to an empty string, whitespace and an invalid numeric string.
3. Compare `===`, `==` and `Object.is` for `NaN`, `0` and `-0`.
4. Write a parser that rejects blank and non-finite numbers.
5. Add tests for valid, blank, malformed and boundary inputs.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a `parsePositiveQuantity` function that accepts only trimmed decimal integer text, rejects zero, negatives, exponent notation and unsafe integers, and reports typed errors for each failure class.

## Evidence required before publication
- Exact sample SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Data structures and types; primitive values, objects and conversion behavior.
- [Equality comparisons and sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness) — Strict equality, loose equality and Object.is comparison algorithms.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

assert.equal(''5'' + 1, ''51'');
assert.equal(''5'' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log(''coercion=51/4; NaN-same=true; signed-zero-distinct=true'');',
    x.expected_output=NULL,
    x.walkthrough='The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion. Loose equality performs specified coercions; strict equality does not. `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.',
    x.project_exercise='Implement a `parsePositiveQuantity` function that accepts only trimmed decimal integer text, rejects zero, negatives, exponent notation and unsafe integers, and reports typed errors for each failure class.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='79ee5e3bd657bea6165641e92c994cd6ce8c1b0d3fff9c7b2508382e60b52706'
WHERE l.slug='javascript' AND t.slug='values-types-coercion-and-equality' AND x.slug='values-types-coercion-and-equality-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Values, types, coercion and equality — JavaScript interview',
    x.question_text='How do `==`, `===` and `Object.is` differ, and which should be used for input validation?',
    x.short_answer='`==` performs abstract equality with coercion, `===` uses strict equality without that coercion, and `Object.is` uses SameValue semantics that treat `NaN` as equal to itself and distinguish signed zero. Validation should parse and validate input explicitly, not rely on a comparison operator to coerce it.',
    x.detailed_answer='For example, `''5'' + 1` produces a string while `''5'' - 1` produces a number. Loose equality may convert operands before comparison, which can make values such as `1` and `true` compare equal. Strict equality avoids that coercion but still treats `NaN` as unequal to itself and positive/negative zero as equal. Object.is differs on those edge cases. Production validation should define its accepted textual grammar, parse explicitly, check finiteness and range, and return a clear failure result.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

assert.equal(''5'' + 1, ''51'');
assert.equal(''5'' - 1, 4);
assert.ok(1 == true); // Intentional loose-equality demonstration.
assert.equal(1 === true, false);
assert.equal(Object.is(Number.NaN, Number.NaN), true);
assert.equal(Object.is(0, -0), false);
console.log(''coercion=51/4; NaN-same=true; signed-zero-distinct=true'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. Why does `NaN !== NaN`?
2. How does `Number.isNaN` differ from the global `isNaN`?
3. When is Object.is useful?
4. Why is implicit coercion dangerous at an API boundary?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Values, types, coercion and equality, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='values-types-coercion-and-equality' AND x.slug='values-types-coercion-and-equality-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Data structures and types; primitive values, objects and conversion behavior',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='values-types-coercion-and-equality-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Data structures and types; primitive values, objects and conversion behavior',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='values-types-coercion-and-equality-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Data structures and types; primitive values, objects and conversion behavior',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='values-types-coercion-and-equality-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Bindings, scope and control flow — JavaScript reference',
    x.summary='Bindings, scope and control flow in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Bindings, scope and control flow — JavaScript reference

## Core contract
`let` and `const` create block-scoped lexical bindings; `var` is function- or globally scoped and has different hoisting behavior. A lexical binding exists in its scope before initialization but cannot be accessed in the temporal dead zone. `const` prevents rebinding, not mutation of an object stored in the binding. Control-flow statements determine which paths and loop iterations execute.

## Worked example
```javascript
import assert from ''node:assert/strict'';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: ''draft'' };
settings.mode = ''review''; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, ''review'');
console.log(''loop-bindings=0,1,2; const-object=mutable'');
```

## Why the example works
The loop''s `let` binding creates the expected per-iteration lexical value captured by each function. The `const` binding cannot be reassigned, but its referenced object may still be mutated. The example makes both rules observable.

## Boundary and failure analysis
Using `var` in the loop would make all closures observe the same function-scoped binding after the loop. Accessing a `let` or `const` before its declaration initializes it throws a ReferenceError; this is not equivalent to reading an initialized `undefined` value.

## Common misconceptions
- Assuming `const` makes an object deeply immutable.
- Using `var` without accounting for function scope and hoisting.
- Confusing temporal-dead-zone access with a variable whose value is undefined.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Declarations, variable scope and temporal dead zone.
- [Statements and declarations](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements) — Block control flow, `let`, `const`, `var`, loops and declaration placement.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: ''draft'' };
settings.mode = ''review''; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, ''review'');
console.log(''loop-bindings=0,1,2; const-object=mutable'');',
    x.expected_output=NULL,
    x.explanation='The loop''s `let` binding creates the expected per-iteration lexical value captured by each function. The `const` binding cannot be reassigned, but its referenced object may still be mutated. The example makes both rules observable.',
    x.common_mistakes='- Assuming `const` makes an object deeply immutable.
- Using `var` without accounting for function scope and hoisting.
- Confusing temporal-dead-zone access with a variable whose value is undefined.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.code_sha256='6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='bindings-scope-and-control-flow' AND x.slug='bindings-scope-and-control-flow-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Bindings, scope and control flow — practical JavaScript lab',
    x.summary='Bindings, scope and control flow in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='45',
    x.prerequisites='Variables, functions, arrays and basic loops.',
    x.content_markdown='# Practical lab: Bindings, scope and control flow

## Measurable outcome
Choose an appropriate binding form and predict closure behavior in loops and blocks.

## Prerequisites
Variables, functions, arrays and basic loops.

## Starting code
```javascript
import assert from ''node:assert/strict'';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: ''draft'' };
settings.mode = ''review''; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, ''review'');
console.log(''loop-bindings=0,1,2; const-object=mutable'');
```

## Guided investigation
1. Run the closure loop with `let` and inspect the captured values.
2. Replace `let` with `var` and explain why the observed values change.
3. Attempt a read before a lexical declaration and identify the ReferenceError.
4. Mutate an object held by `const`, then attempt to reassign the binding.
5. Use `if`, `switch`, `for...of` and `break` to implement a small decision process.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build a rate-limited retry loop with a maximum number of attempts, block-scoped loop state and explicit termination on success or permanent failure.

## Evidence required before publication
- Exact sample SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Grammar and types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types) — Declarations, variable scope and temporal dead zone.
- [Statements and declarations](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements) — Block control flow, `let`, `const`, `var`, loops and declaration placement.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: ''draft'' };
settings.mode = ''review''; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, ''review'');
console.log(''loop-bindings=0,1,2; const-object=mutable'');',
    x.expected_output=NULL,
    x.walkthrough='The loop''s `let` binding creates the expected per-iteration lexical value captured by each function. The `const` binding cannot be reassigned, but its referenced object may still be mutated. The example makes both rules observable.',
    x.project_exercise='Build a rate-limited retry loop with a maximum number of attempts, block-scoped loop state and explicit termination on success or permanent failure.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='6b50cd004e1ca9a59628dd3313acbd6819af47db74fa1516f65418281268366c'
WHERE l.slug='javascript' AND t.slug='bindings-scope-and-control-flow' AND x.slug='bindings-scope-and-control-flow-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Bindings, scope and control flow — JavaScript interview',
    x.question_text='What is the practical difference between `var`, `let` and `const`?',
    x.short_answer='`var` is function-scoped and hoisted with `undefined` initialization; `let` and `const` are block-scoped lexical bindings with a temporal dead zone. `const` prevents reassignment but does not deeply freeze referenced objects.',
    x.detailed_answer='Block scope keeps loop and branch variables local to the intended region. Per-iteration `let` bindings allow closures to retain distinct values. `var` is visible throughout its function and can create the classic closure-in-a-loop bug. `const` communicates a stable binding but object properties may still change. Good code selects the narrowest binding lifetime and uses explicit control flow for termination and error paths.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const readers = [];
for (let index = 0; index < 3; index += 1) {
  readers.push(() => index);
}
assert.deepEqual(readers.map((read) => read()), [0, 1, 2]);

const settings = { mode: ''draft'' };
settings.mode = ''review''; // The binding is constant; the object is still mutable.
assert.equal(settings.mode, ''review'');
console.log(''loop-bindings=0,1,2; const-object=mutable'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the temporal dead zone?
2. How does `let` behave in a `for` loop?
3. Does `const` make nested object properties immutable?
4. When is `var` still encountered in production code?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Bindings, scope and control flow, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='bindings-scope-and-control-flow' AND x.slug='bindings-scope-and-control-flow-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Declarations, variable scope and temporal dead zone',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='bindings-scope-and-control-flow-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Declarations, variable scope and temporal dead zone',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='bindings-scope-and-control-flow-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Grammar and types', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types', s.source_section_hint='Declarations, variable scope and temporal dead zone',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='bindings-scope-and-control-flow-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Functions, closures and lexical this — JavaScript reference',
    x.summary='Functions, closures and lexical this in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Functions, closures and lexical this — JavaScript reference

## Core contract
Functions are first-class values that can be passed, returned and stored. A closure retains access to the lexical environment in which its function was created. For ordinary functions, `this` is determined by the call form (or explicit binding); arrow functions do not create their own `this` and capture it lexically from the surrounding context.

## Worked example
```javascript
import assert from ''node:assert/strict'';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log(''closure=8; lexical-this=3'');
```

## Why the example works
`multiplyBy` returns a function that retains `factor`. The arrow property `reader` captures the instance''s `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.

## Boundary and failure analysis
An ordinary method detached from its object may receive an unexpected `this` when called. Arrow functions cannot be rebound with `call`, `apply` or `bind` to replace their lexical `this`; use them when lexical capture is intended, not as a universal method replacement.

## Common misconceptions
- Assuming `this` is selected by where a function is written rather than how it is called.
- Using arrow functions for methods that need a dynamic receiver.
- Creating long-lived closures that retain large object graphs unintentionally.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions) — Function declarations, parameters, return values and function scope.
- [Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures) — Lexical environments, closure lifetime and loop capture.
- [this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) — Call-site binding and lexical behavior of arrow functions.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log(''closure=8; lexical-this=3'');',
    x.expected_output=NULL,
    x.explanation='`multiplyBy` returns a function that retains `factor`. The arrow property `reader` captures the instance''s `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.',
    x.common_mistakes='- Assuming `this` is selected by where a function is written rather than how it is called.
- Using arrow functions for methods that need a dynamic receiver.
- Creating long-lived closures that retain large object graphs unintentionally.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions',
    x.code_sha256='d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='functions-closures-and-lexical-this' AND x.slug='functions-closures-and-lexical-this-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Functions, closures and lexical this — practical JavaScript lab',
    x.summary='Functions, closures and lexical this in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='45',
    x.prerequisites='Function parameters, return values, classes and object methods.',
    x.content_markdown='# Practical lab: Functions, closures and lexical this

## Measurable outcome
Use a closure to encapsulate state and predict `this` for ordinary functions and arrow functions.

## Prerequisites
Function parameters, return values, classes and object methods.

## Starting code
```javascript
import assert from ''node:assert/strict'';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log(''closure=8; lexical-this=3'');
```

## Guided investigation
1. Run the multiplier factory and create two multipliers with different captured values.
2. Pass the arrow reader as a callback and inspect the retained instance value.
3. Detach an ordinary method and observe how its receiver differs.
4. Use `bind` where a fixed ordinary-function receiver is required.
5. Review captured values and release references when a long-lived closure is no longer needed.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a callback-based event adapter that uses a closure for private configuration and does not accidentally depend on a changing caller `this` value.

## Evidence required before publication
- Exact sample SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions) — Function declarations, parameters, return values and function scope.
- [Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures) — Lexical environments, closure lifetime and loop capture.
- [this](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) — Call-site binding and lexical behavior of arrow functions.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log(''closure=8; lexical-this=3'');',
    x.expected_output=NULL,
    x.walkthrough='`multiplyBy` returns a function that retains `factor`. The arrow property `reader` captures the instance''s `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.',
    x.project_exercise='Implement a callback-based event adapter that uses a closure for private configuration and does not accidentally depend on a changing caller `this` value.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='d81c546b84033386da0bdb1f3fe85ea32286877780028af18cc3dcced603fc34'
WHERE l.slug='javascript' AND t.slug='functions-closures-and-lexical-this' AND x.slug='functions-closures-and-lexical-this-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Functions, closures and lexical this — JavaScript interview',
    x.question_text='What does a closure retain, and how is `this` different in an arrow function?',
    x.short_answer='A closure retains access to the lexical environment where its function was created. An ordinary function''s `this` depends on the call form, whereas an arrow function captures `this` from its surrounding lexical context.',
    x.detailed_answer='Functions are objects and can be returned by factories or passed as callbacks. The returned function continues to resolve identifiers from the lexical environment created with it, which supports encapsulated state. `this` is not another lexical identifier for ordinary functions: method calls, plain calls, `call`/`apply`/`bind` and strict mode affect its value. Arrow functions intentionally have no own `this`, `arguments` or `super` binding. Correct design chooses the function form that matches the callback''s receiver contract.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const multiplyBy = (factor) => (value) => factor * value;
class Counter {
  #value = 0;
  add(amount) { this.#value += amount; }
  reader = () => this.#value;
}
const double = multiplyBy(2);
const counter = new Counter();
counter.add(3);
assert.equal(double(4), 8);
assert.equal(counter.reader(), 3);
console.log(''closure=8; lexical-this=3'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is a closure''s lexical environment?
2. How does a detached method lose its receiver?
3. Can `bind` replace an arrow function''s `this`?
4. When can closures retain memory longer than expected?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Functions, closures and lexical this, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='functions-closures-and-lexical-this' AND x.slug='functions-closures-and-lexical-this-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Functions', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions', s.source_section_hint='Function declarations, parameters, return values and function scope',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='functions-closures-and-lexical-this-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Functions', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions', s.source_section_hint='Function declarations, parameters, return values and function scope',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='functions-closures-and-lexical-this-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Functions', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions', s.source_section_hint='Function declarations, parameters, return values and function scope',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='functions-closures-and-lexical-this-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Objects, prototypes and classes — JavaScript reference',
    x.summary='Objects, prototypes and classes in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Objects, prototypes and classes — JavaScript reference

## Core contract
Objects hold own properties and have an internal prototype link used during property lookup. A class declaration provides constructor and inheritance syntax on top of JavaScript''s prototype model; it does not create a separate class-based object system. Private fields (prefixed with `#`) are enforced by the language and are not ordinary string-keyed properties.

## Worked example
```javascript
import assert from ''node:assert/strict'';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError(''amount must be positive'');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, ''balance''), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log(''balance=105; prototype=savings-account'');
```

## Why the example works
The subclass inherits methods through the prototype chain. The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.

## Boundary and failure analysis
Prototype lookup can find inherited properties that are not own properties. Do not treat an object as a plain dictionary for untrusted keys without considering prototypes; use `Object.hasOwn`, `Object.create(null)` or `Map` for the relevant data model. Private fields cannot be accessed by subclasses unless the declaring class exposes an API.

## Common misconceptions
- Assuming class methods are copied onto each instance.
- Using `in` when the requirement is to check own properties only.
- Mutating built-in prototypes or using object prototypes as an unguarded user-key store.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) — Object properties, object creation and property access.
- [Using classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes) — Class declarations, constructors, fields, methods and inheritance.
- [Inheritance and the prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain) — Prototype lookup and property inheritance.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError(''amount must be positive'');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, ''balance''), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log(''balance=105; prototype=savings-account'');',
    x.expected_output=NULL,
    x.explanation='The subclass inherits methods through the prototype chain. The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.',
    x.common_mistakes='- Assuming class methods are copied onto each instance.
- Using `in` when the requirement is to check own properties only.
- Mutating built-in prototypes or using object prototypes as an unguarded user-key store.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects',
    x.code_sha256='659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='objects-prototypes-and-classes' AND x.slug='objects-prototypes-and-classes-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Objects, prototypes and classes — practical JavaScript lab',
    x.summary='Objects, prototypes and classes in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='45',
    x.prerequisites='Objects, property access, functions and constructors.',
    x.content_markdown='# Practical lab: Objects, prototypes and classes

## Measurable outcome
Model encapsulated state with a class and explain the inherited property lookup path.

## Prerequisites
Objects, property access, functions and constructors.

## Starting code
```javascript
import assert from ''node:assert/strict'';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError(''amount must be positive'');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, ''balance''), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log(''balance=105; prototype=savings-account'');
```

## Guided investigation
1. Run the base and derived classes and inspect their prototype relationship.
2. Compare `Object.hasOwn` with the `in` operator for an inherited property.
3. Attempt an invalid deposit and verify that the domain invariant is enforced.
4. Add an own property and compare it with a prototype method.
5. Explain why arbitrary user-controlled property names should not be written into an ordinary object without a key-safety policy.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Design a small class hierarchy for a fixed set of payment instruments, enforce private state invariants and write tests for inherited behavior and invalid state transitions.

## Evidence required before publication
- Exact sample SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Working with objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) — Object properties, object creation and property access.
- [Using classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes) — Class declarations, constructors, fields, methods and inheritance.
- [Inheritance and the prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain) — Prototype lookup and property inheritance.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError(''amount must be positive'');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, ''balance''), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log(''balance=105; prototype=savings-account'');',
    x.expected_output=NULL,
    x.walkthrough='The subclass inherits methods through the prototype chain. The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.',
    x.project_exercise='Design a small class hierarchy for a fixed set of payment instruments, enforce private state invariants and write tests for inherited behavior and invalid state transitions.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='659cea34b18eedf3e9495a444cfea9b4271bb04b9c0d40f3a3d484607ae4032d'
WHERE l.slug='javascript' AND t.slug='objects-prototypes-and-classes' AND x.slug='objects-prototypes-and-classes-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Objects, prototypes and classes — JavaScript interview',
    x.question_text='How do JavaScript classes relate to the prototype chain?',
    x.short_answer='Class syntax is an abstraction over JavaScript''s prototype-based inheritance. Instance property lookup checks own properties and then walks the prototype chain; class methods are generally stored on the prototype and shared by instances.',
    x.detailed_answer='An object has an internal prototype link. If an own property is not found, lookup continues through the prototype chain until a matching property or the end (`null`) is reached. `class` and `extends` syntax create constructors and prototype relationships, while private fields provide language-enforced private state. A correct design distinguishes own from inherited properties, avoids modifying native prototypes, and uses maps or null-prototype objects for dictionary-like untrusted keys.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

class Account {
  #balance = 0;
  deposit(amount) {
    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError(''amount must be positive'');
    this.#balance += amount;
  }
  get balance() { return this.#balance; }
}
class SavingsAccount extends Account {
  accrue(rate) { this.deposit(this.balance * rate); }
}
const account = new SavingsAccount();
account.deposit(100);
account.accrue(0.05);
assert.equal(account.balance, 105);
assert.equal(Object.hasOwn(account, ''balance''), false);
assert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);
console.log(''balance=105; prototype=savings-account'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What does Object.getPrototypeOf return?
2. How does `in` differ from Object.hasOwn?
3. Where are instance methods stored?
4. Can a subclass directly read a base class''s private field?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Objects, prototypes and classes, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='objects-prototypes-and-classes' AND x.slug='objects-prototypes-and-classes-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Working with objects', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects', s.source_section_hint='Object properties, object creation and property access',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='objects-prototypes-and-classes-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Working with objects', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects', s.source_section_hint='Object properties, object creation and property access',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='objects-prototypes-and-classes-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Working with objects', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects', s.source_section_hint='Object properties, object creation and property access',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='objects-prototypes-and-classes-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Arrays, maps, sets and built-in collections — JavaScript reference',
    x.summary='Arrays, maps, sets and built-in collections in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Arrays, maps, sets and built-in collections — JavaScript reference

## Core contract
Arrays are ordered indexed collections and may contain sparse slots; `map`, `filter` and `reduce` express transformations but do not automatically validate input. `Map` stores key/value pairs and supports arbitrary key types; `Set` stores unique values. Typed arrays provide fixed element-type views over binary buffers and are not interchangeable with ordinary arrays.

## Worked example
```javascript
import assert from ''node:assert/strict'';

const orders = [{ id: ''a'', total: 12 }, { id: ''b'', total: 5 }, { id: ''c'', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get(''b'').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log(''orders=3; qualifying=2; unique-total=12'');
```

## Why the example works
The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order. The reduction then operates on the distinct values.

## Boundary and failure analysis
`map` and `filter` skip sparse holes, and object equality in Map/Set uses object identity rather than deep structural comparison. Mutating an array while iterating can change which elements are visited. Choose data structures based on ordering, lookup and equality requirements.

## Common misconceptions
- Assuming Map compares object keys by their contents.
- Treating a sparse array slot as identical to an explicit `undefined` element.
- Using a typed array as if it supported every normal Array operation.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections) — Arrays, array methods, sparse arrays and typed arrays overview.
- [Keyed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections) — Map, Set, insertion order and SameValueZero key semantics.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and ArrayBuffer-backed binary data.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const orders = [{ id: ''a'', total: 12 }, { id: ''b'', total: 5 }, { id: ''c'', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get(''b'').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log(''orders=3; qualifying=2; unique-total=12'');',
    x.expected_output=NULL,
    x.explanation='The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order. The reduction then operates on the distinct values.',
    x.common_mistakes='- Assuming Map compares object keys by their contents.
- Treating a sparse array slot as identical to an explicit `undefined` element.
- Using a typed array as if it supported every normal Array operation.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections',
    x.code_sha256='7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='arrays-maps-sets-and-built-in-collections' AND x.slug='arrays-maps-sets-and-built-in-collections-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Arrays, maps, sets and built-in collections — practical JavaScript lab',
    x.summary='Arrays, maps, sets and built-in collections in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='45',
    x.prerequisites='Arrays, objects, callback functions and basic iteration.',
    x.content_markdown='# Practical lab: Arrays, maps, sets and built-in collections

## Measurable outcome
Select an appropriate collection and build an explicit transformation pipeline.

## Prerequisites
Arrays, objects, callback functions and basic iteration.

## Starting code
```javascript
import assert from ''node:assert/strict'';

const orders = [{ id: ''a'', total: 12 }, { id: ''b'', total: 5 }, { id: ''c'', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get(''b'').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log(''orders=3; qualifying=2; unique-total=12'');
```

## Guided investigation
1. Create an array of records with stable IDs and numeric values.
2. Build a Map for keyed access and verify a missing-key result.
3. Filter and map the values needed by a report.
4. Use Set to deduplicate and explain the equality rule it applies.
5. Compare an ordinary Array with a Uint8Array and document the different element/storage contract.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build an in-memory order summary that supports lookup by ID, distinct customer IDs, stable insertion order and a computed total; test duplicate records and missing keys.

## Evidence required before publication
- Exact sample SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections) — Arrays, array methods, sparse arrays and typed arrays overview.
- [Keyed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections) — Map, Set, insertion order and SameValueZero key semantics.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and ArrayBuffer-backed binary data.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const orders = [{ id: ''a'', total: 12 }, { id: ''b'', total: 5 }, { id: ''c'', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get(''b'').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log(''orders=3; qualifying=2; unique-total=12'');',
    x.expected_output=NULL,
    x.walkthrough='The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order. The reduction then operates on the distinct values.',
    x.project_exercise='Build an in-memory order summary that supports lookup by ID, distinct customer IDs, stable insertion order and a computed total; test duplicate records and missing keys.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='7bd07bc7c1b7b15cc1ce6ead5037e2b7742f20901e47d2ea37c1d019f095abe3'
WHERE l.slug='javascript' AND t.slug='arrays-maps-sets-and-built-in-collections' AND x.slug='arrays-maps-sets-and-built-in-collections-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Arrays, maps, sets and built-in collections — JavaScript interview',
    x.question_text='When would you choose Map or Set instead of an Array or plain object?',
    x.short_answer='Use Array for ordered indexed sequences and transformation pipelines, Map for key/value lookup with arbitrary keys, and Set when uniqueness is the primary requirement. The collections use defined equality and iteration-order rules that affect results.',
    x.detailed_answer='Arrays suit sequences and indexed access. Map supports any key value and iterates entries in insertion order. Set stores unique values and uses SameValueZero equality, including treating NaN as equal to itself. Object keys in Map/Set are compared by identity, not by recursively comparing contents. Typed arrays represent numeric binary data views with fixed element types. The data structure should follow the application''s required lookup, ordering, equality and memory semantics.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const orders = [{ id: ''a'', total: 12 }, { id: ''b'', total: 5 }, { id: ''c'', total: 12 }];
const byId = new Map(orders.map((order) => [order.id, order]));
const totals = orders.filter((order) => order.total >= 10).map((order) => order.total);
const uniqueTotals = new Set(totals);
const sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);
assert.equal(byId.get(''b'').total, 5);
assert.deepEqual(totals, [12, 12]);
assert.deepEqual([...uniqueTotals], [12]);
assert.equal(sum, 12);
console.log(''orders=3; qualifying=2; unique-total=12'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. How does Map handle two objects with identical properties?
2. What does Set use for equality?
3. What is a sparse array?
4. How does a typed array differ from Array?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Arrays, maps, sets and built-in collections, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='arrays-maps-sets-and-built-in-collections' AND x.slug='arrays-maps-sets-and-built-in-collections-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Indexed collections', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections', s.source_section_hint='Arrays, array methods, sparse arrays and typed arrays overview',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='arrays-maps-sets-and-built-in-collections-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Indexed collections', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections', s.source_section_hint='Arrays, array methods, sparse arrays and typed arrays overview',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='arrays-maps-sets-and-built-in-collections-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Indexed collections', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections', s.source_section_hint='Arrays, array methods, sparse arrays and typed arrays overview',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='arrays-maps-sets-and-built-in-collections-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Modules and module resolution — JavaScript reference',
    x.summary='Modules and module resolution in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Modules and module resolution — JavaScript reference

## Core contract
ECMAScript modules define explicit imports and exports, module-scoped bindings and a dependency graph. In Node.js, module interpretation and resolution also depend on file extensions, package metadata and specifier rules. A relative import is not the same as a bare package specifier, and CommonJS interoperability has defined limits.

## Worked example
```javascript
import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { pathToFileURL } from ''node:url'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-module-''));
try {
  const modulePath = join(directory, ''pricing.mjs'');
  await writeFile(modulePath, ''export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n'', { flag: ''wx'' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log(''module-resolution=file-url; total-cents=11000'');
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Why the example works
The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export. The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation. The `finally` block removes the temporary module directory even if import or assertion fails.

## Boundary and failure analysis
Node''s ESM resolution requires explicit relative file extensions and follows Node''s documented package rules. Browser module loading additionally depends on HTTP origin, MIME type and CORS. Do not assume a module specifier resolves identically across browser, Node and bundler environments.

## Common misconceptions
- Omitting a required extension from a Node relative ESM specifier.
- Confusing a package name (bare specifier) with a relative file path.
- Assuming importing a module is equivalent to executing a classic browser script.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — Exporting, importing, module scope and module graph.
- [Modules: ECMAScript modules](https://nodejs.org/docs/latest-v22.x/api/esm.html) — Node.js v22 ESM enabling, import specifiers, file URLs and resolution.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { pathToFileURL } from ''node:url'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-module-''));
try {
  const modulePath = join(directory, ''pricing.mjs'');
  await writeFile(modulePath, ''export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n'', { flag: ''wx'' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log(''module-resolution=file-url; total-cents=11000'');
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.explanation='The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export. The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation. The `finally` block removes the temporary module directory even if import or assertion fails.',
    x.common_mistakes='- Omitting a required extension from a Node relative ESM specifier.
- Confusing a package name (bare specifier) with a relative file path.
- Assuming importing a module is equivalent to executing a classic browser script.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules',
    x.code_sha256='e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='modules-and-module-resolution' AND x.slug='modules-and-module-resolution-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Modules and module resolution — practical JavaScript lab',
    x.summary='Modules and module resolution in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='45',
    x.prerequisites='JavaScript functions, file paths and asynchronous operations; Node.js 22.x for this host example.',
    x.content_markdown='# Practical lab: Modules and module resolution

## Measurable outcome
Create and import a named ESM export using a fully specified file URL.

## Prerequisites
JavaScript functions, file paths and asynchronous operations; Node.js 22.x for this host example.

## Starting code
```javascript
import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { pathToFileURL } from ''node:url'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-module-''));
try {
  const modulePath = join(directory, ''pricing.mjs'');
  await writeFile(modulePath, ''export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n'', { flag: ''wx'' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log(''module-resolution=file-url; total-cents=11000'');
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Guided investigation
1. Create a module with a named export and a clear input/output contract.
2. Import it with a file URL and call the export.
3. Change the import specifier to a missing file and capture the resolution error.
4. Compare `.mjs` with package-level `type: module` behavior using a separate test project.
5. Explain how browser module loading differs from Node''s file-based resolution.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Create two local ES modules with a named export and a default export, then test their import paths and demonstrate a missing-export failure. Keep all temporary files inside a disposable test directory.

## Evidence required before publication
- Exact sample SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — Exporting, importing, module scope and module graph.
- [Modules: ECMAScript modules](https://nodejs.org/docs/latest-v22.x/api/esm.html) — Node.js v22 ESM enabling, import specifiers, file URLs and resolution.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { pathToFileURL } from ''node:url'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-module-''));
try {
  const modulePath = join(directory, ''pricing.mjs'');
  await writeFile(modulePath, ''export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n'', { flag: ''wx'' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log(''module-resolution=file-url; total-cents=11000'');
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.walkthrough='The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export. The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation. The `finally` block removes the temporary module directory even if import or assertion fails.',
    x.project_exercise='Create two local ES modules with a named export and a default export, then test their import paths and demonstrate a missing-export failure. Keep all temporary files inside a disposable test directory.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2'
WHERE l.slug='javascript' AND t.slug='modules-and-module-resolution' AND x.slug='modules-and-module-resolution-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Modules and module resolution — JavaScript interview',
    x.question_text='How does Node.js resolve ECMAScript module specifiers, and why is a browser import not identical?',
    x.short_answer='Node.js ESM uses explicit specifier and package rules. Relative imports normally include file extensions, while bare specifiers are resolved as packages. Browser loading also depends on URL, origin, MIME and CORS behavior.',
    x.detailed_answer='A module exports bindings and imports dependencies into a module graph. Node determines module interpretation using `.mjs`, `.cjs` and package metadata, then resolves import specifiers under Node''s ESM rules. `file:` URLs identify local modules, and dynamic import returns a promise for the module namespace. Browser modules are fetched over URLs and subject to web security and MIME rules. Production applications should use explicit module boundaries, stable package metadata and tests against the actual runtime/bundler combination.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { pathToFileURL } from ''node:url'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-module-''));
try {
  const modulePath = join(directory, ''pricing.mjs'');
  await writeFile(modulePath, ''export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n'', { flag: ''wx'' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log(''module-resolution=file-url; total-cents=11000'');
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the difference between a relative and bare specifier?
2. When does Node treat a file as ESM?
3. What is a module namespace object?
4. Why can a module load in Node but fail in the browser?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Modules and module resolution, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='modules-and-module-resolution' AND x.slug='modules-and-module-resolution-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JavaScript modules', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules', s.source_section_hint='Exporting, importing, module scope and module graph',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='modules-and-module-resolution-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='JavaScript modules', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules', s.source_section_hint='Exporting, importing, module scope and module graph',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='modules-and-module-resolution-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='JavaScript modules', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules', s.source_section_hint='Exporting, importing, module scope and module graph',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='modules-and-module-resolution-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Promises, async functions and event loop — JavaScript reference',
    x.summary='Promises, async functions and event loop in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Promises, async functions and event loop — JavaScript reference

## Core contract
A Promise represents the eventual fulfillment or rejection of an asynchronous operation. `.then` callbacks and `await` continuations are scheduled as promise jobs; `await` pauses the surrounding async function, not the entire JavaScript agent. `Promise.all` aggregates completion and rejects when an input promise rejects, but it does not automatically cancel the remaining operations.

## Worked example
```javascript
import assert from ''node:assert/strict'';

const order = [''synchronous''];
const ready = Promise.resolve(''ready'').then((value) => {
  order.push(''promise-job'');
  return value.toUpperCase();
});
order.push(''after-scheduling'');
const result = await ready;
assert.deepEqual(order, [''synchronous'', ''after-scheduling'', ''promise-job'']);
assert.equal(result, ''READY'');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log(''order=synchronous,after-scheduling,promise-job; all=5'');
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
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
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
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const order = [''synchronous''];
const ready = Promise.resolve(''ready'').then((value) => {
  order.push(''promise-job'');
  return value.toUpperCase();
});
order.push(''after-scheduling'');
const result = await ready;
assert.deepEqual(order, [''synchronous'', ''after-scheduling'', ''promise-job'']);
assert.equal(result, ''READY'');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log(''order=synchronous,after-scheduling,promise-job; all=5'');',
    x.expected_output=NULL,
    x.explanation='The synchronous statements run before the promise reaction. Awaiting `ready` observes the completed reaction and returns its transformed value. `Promise.all` preserves input order in the fulfillment array even when operations complete at different times.',
    x.common_mistakes='- Assuming `async` moves CPU-heavy work to another thread.
- Forgetting to return or await a promise inside a chain.
- Assuming Promise.all cancels every remaining operation after one rejection.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises',
    x.code_sha256='a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='promises-async-functions-and-event-loop' AND x.slug='promises-async-functions-and-event-loop-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Promises, async functions and event loop — practical JavaScript lab',
    x.summary='Promises, async functions and event loop in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='45',
    x.prerequisites='Functions, callbacks, promises and exception handling.',
    x.content_markdown='# Practical lab: Promises, async functions and event loop

## Measurable outcome
Trace synchronous work and promise reactions, then compose asynchronous operations with explicit error/cancellation handling.

## Prerequisites
Functions, callbacks, promises and exception handling.

## Starting code
```javascript
import assert from ''node:assert/strict'';

const order = [''synchronous''];
const ready = Promise.resolve(''ready'').then((value) => {
  order.push(''promise-job'');
  return value.toUpperCase();
});
order.push(''after-scheduling'');
const result = await ready;
assert.deepEqual(order, [''synchronous'', ''after-scheduling'', ''promise-job'']);
assert.equal(result, ''READY'');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log(''order=synchronous,after-scheduling,promise-job; all=5'');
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
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const order = [''synchronous''];
const ready = Promise.resolve(''ready'').then((value) => {
  order.push(''promise-job'');
  return value.toUpperCase();
});
order.push(''after-scheduling'');
const result = await ready;
assert.deepEqual(order, [''synchronous'', ''after-scheduling'', ''promise-job'']);
assert.equal(result, ''READY'');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log(''order=synchronous,after-scheduling,promise-job; all=5'');',
    x.expected_output=NULL,
    x.walkthrough='The synchronous statements run before the promise reaction. Awaiting `ready` observes the completed reaction and returns its transformed value. `Promise.all` preserves input order in the fulfillment array even when operations complete at different times.',
    x.project_exercise='Implement a concurrent request coordinator with a concurrency bound, one AbortController per request group, deterministic aggregation and tests for rejection and caller cancellation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14'
WHERE l.slug='javascript' AND t.slug='promises-async-functions-and-event-loop' AND x.slug='promises-async-functions-and-event-loop-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Promises, async functions and event loop — JavaScript interview',
    x.question_text='What does `await` do, and why does it not make CPU-bound JavaScript parallel?',
    x.short_answer='`await` suspends the current async function until its promise settles and resumes it through asynchronous scheduling. Synchronous CPU work still runs on the current agent and can block the event loop; parallel CPU execution requires workers or another execution agent.',
    x.detailed_answer='Promises model eventual completion and support composition through chaining, `Promise.all`, `Promise.race` and related methods. Promise reactions run asynchronously after the current synchronous work. `await` is syntax over promise-based continuation; it does not itself create a thread. A rejected promise propagates as an exception at the await point unless handled. Systems must define cancellation, timeout, concurrency limits and cleanup separately from the promise''s settlement.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

const order = [''synchronous''];
const ready = Promise.resolve(''ready'').then((value) => {
  order.push(''promise-job'');
  return value.toUpperCase();
});
order.push(''after-scheduling'');
const result = await ready;
assert.deepEqual(order, [''synchronous'', ''after-scheduling'', ''promise-job'']);
assert.equal(result, ''READY'');
const values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);
assert.deepEqual(values, [2, 3]);
console.log(''order=synchronous,after-scheduling,promise-job; all=5'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the difference between a promise job and a timer callback?
2. Does Promise.all cancel its remaining inputs?
3. How do you propagate AbortSignal?
4. When should CPU-intensive work use a worker?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Promises, async functions and event loop, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='promises-async-functions-and-event-loop' AND x.slug='promises-async-functions-and-event-loop-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Using promises', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises', s.source_section_hint='Promise chaining, composition, error handling and timing',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='promises-async-functions-and-event-loop-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Using promises', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises', s.source_section_hint='Promise chaining, composition, error handling and timing',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='promises-async-functions-and-event-loop-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Using promises', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises', s.source_section_hint='Promise chaining, composition, error handling and timing',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='promises-async-functions-and-event-loop-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Iterators, generators and metaprogramming — JavaScript reference',
    x.summary='Iterators, generators and metaprogramming in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Iterators, generators and metaprogramming — JavaScript reference

## Core contract
An iterable supplies an iterator through `Symbol.iterator`; an iterator returns objects containing `value` and `done`. Generator functions (`function*`) produce iterators and suspend at `yield`, preserving their execution state between requests. This supports lazy processing, but a generator is usually a one-shot iterator rather than a reusable array.

## Worked example
```javascript
import assert from ''node:assert/strict'';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError(''size must be a positive integer'');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log(''first=1,2; remaining=3,4|5; invalid-size=RangeError'');
```

## Why the example works
Calling the generator returns an iterator without running the full body. Each `next()` advances until the next `yield`; spreading consumes the remaining iterator. Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.

## Boundary and failure analysis
An iterator can be stateful and exhausted. Reusing the same generator does not restart it; call the generator function again to get a new iterator. Lazy iteration can reduce intermediate arrays but may retain captured data and still requires memory bounds for untrusted streams.

## Common misconceptions
- Assuming generator functions execute fully when called.
- Attempting to iterate the same generator repeatedly as if it were an array.
- Building an unbounded lazy pipeline without cancellation or backpressure.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Iterators and generators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators) — Iterator protocol, iterables, generator functions and yield.
- [JavaScript typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) — Typed-array views and iteration support.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError(''size must be a positive integer'');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log(''first=1,2; remaining=3,4|5; invalid-size=RangeError'');',
    x.expected_output=NULL,
    x.explanation='Calling the generator returns an iterator without running the full body. Each `next()` advances until the next `yield`; spreading consumes the remaining iterator. Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.',
    x.common_mistakes='- Assuming generator functions execute fully when called.
- Attempting to iterate the same generator repeatedly as if it were an array.
- Building an unbounded lazy pipeline without cancellation or backpressure.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators',
    x.code_sha256='8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='iterators-generators-and-metaprogramming' AND x.slug='iterators-generators-and-metaprogramming-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Iterators, generators and metaprogramming — practical JavaScript lab',
    x.summary='Iterators, generators and metaprogramming in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='45',
    x.prerequisites='Arrays, loops, functions and iterable collections.',
    x.content_markdown='# Practical lab: Iterators, generators and metaprogramming

## Measurable outcome
Implement and consume a lazy generator while handling invalid bounds and one-shot iterator state.

## Prerequisites
Arrays, loops, functions and iterable collections.

## Starting code
```javascript
import assert from ''node:assert/strict'';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError(''size must be a positive integer'');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log(''first=1,2; remaining=3,4|5; invalid-size=RangeError'');
```

## Guided investigation
1. Run the generator and inspect the first `next()` result.
2. Consume the remainder with `for...of` and with spread syntax.
3. Attempt to consume the exhausted iterator a second time.
4. Test invalid page sizes and an empty input sequence.
5. Design a generator for paginated records and explain where a streaming source needs backpressure.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Write a generator that emits fixed-size pages from a large input source, validates the page size, supports early consumer termination and never materializes the entire source at once.

## Evidence required before publication
- Exact sample SHA-256: `8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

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
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError(''size must be a positive integer'');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log(''first=1,2; remaining=3,4|5; invalid-size=RangeError'');',
    x.expected_output=NULL,
    x.walkthrough='Calling the generator returns an iterator without running the full body. Each `next()` advances until the next `yield`; spreading consumes the remaining iterator. Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.',
    x.project_exercise='Write a generator that emits fixed-size pages from a large input source, validates the page size, supports early consumer termination and never materializes the entire source at once.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='8b78ab3f1f32f1327e7505fe9a441897bd90f048a020d1889220555e665b258c'
WHERE l.slug='javascript' AND t.slug='iterators-generators-and-metaprogramming' AND x.slug='iterators-generators-and-metaprogramming-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Iterators, generators and metaprogramming — JavaScript interview',
    x.question_text='How does a generator implement the iterable/iterator contract, and what is its lifecycle?',
    x.short_answer='Calling a generator function creates a generator object that implements the iterator protocol. Its body runs incrementally as `next()` is called, pauses at `yield`, and continues from that point. Once done, that generator is exhausted; call the generator function again for a fresh iterator.',
    x.detailed_answer='The iterable protocol exposes `Symbol.iterator`, while the iterator protocol provides `next()` results with `value` and `done`. Generator functions provide a concise stateful implementation: local variables persist across yields and execution resumes on the next request. This enables lazy transformations and early termination, but does not guarantee bounded memory or backpressure by itself. The consumer and source must define lifecycle, failure and cancellation behavior.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function* chunks(values, size) {
  if (!Number.isInteger(size) || size <= 0) throw new RangeError(''size must be a positive integer'');
  for (let index = 0; index < values.length; index += size) {
    yield values.slice(index, index + size);
  }
}
const iterator = chunks([1, 2, 3, 4, 5], 2);
assert.deepEqual(iterator.next(), { value: [1, 2], done: false });
assert.deepEqual([...iterator], [[3, 4], [5]]);
assert.throws(() => [...chunks([1], 0)], RangeError);
console.log(''first=1,2; remaining=3,4|5; invalid-size=RangeError'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the difference between an iterable and an iterator?
2. When does generator code begin executing?
3. What happens after done becomes true?
4. How can a lazy pipeline still consume excessive memory?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Iterators, generators and metaprogramming, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='iterators-generators-and-metaprogramming' AND x.slug='iterators-generators-and-metaprogramming-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Iterators and generators', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators', s.source_section_hint='Iterator protocol, iterables, generator functions and yield',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='iterators-generators-and-metaprogramming-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Iterators and generators', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators', s.source_section_hint='Iterator protocol, iterables, generator functions and yield',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='iterators-generators-and-metaprogramming-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Iterators and generators', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators', s.source_section_hint='Iterator protocol, iterables, generator functions and yield',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='iterators-generators-and-metaprogramming-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Errors, debugging and memory behavior — JavaScript reference',
    x.summary='Errors, debugging and memory behavior in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Errors, debugging and memory behavior — JavaScript reference

## Core contract
JavaScript errors should normally be represented by Error objects and handled at a layer that can recover or add useful context. The Error `cause` option preserves an underlying failure when wrapping it. Memory management is reachability-based; garbage collection timing is not deterministic. WeakMap can associate metadata with object keys without creating a strong reference to those keys, but it is not enumerable and does not prove that a key has been collected.

## Worked example
```javascript
import assert from ''node:assert/strict'';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error(''Settings payload is invalid JSON'', { cause });
  }
}
assert.throws(() => parseSettings(''{''), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: ''connection-7'' };
diagnostics.set(connection, { lastEvent: ''connected'' });
assert.equal(diagnostics.get(connection).lastEvent, ''connected'');
console.log(''cause=SyntaxError; weak-metadata=attached'');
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
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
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
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error(''Settings payload is invalid JSON'', { cause });
  }
}
assert.throws(() => parseSettings(''{''), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: ''connection-7'' };
diagnostics.set(connection, { lastEvent: ''connected'' });
assert.equal(diagnostics.get(connection).lastEvent, ''connected'');
console.log(''cause=SyntaxError; weak-metadata=attached'');',
    x.expected_output=NULL,
    x.explanation='The parsing function adds domain context while retaining the original SyntaxError as `cause`. The WeakMap attaches diagnostic metadata to the connection object without making the map an enumerable owner of every key. The example deliberately makes no claim about when garbage collection occurs.',
    x.common_mistakes='- Throwing strings instead of Error objects for application failures.
- Discarding an underlying exception when adding context.
- Using forced-GC timing or WeakMap non-enumerability as a correctness guarantee.
- Assuming a garbage collector will promptly release external resources.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling',
    x.code_sha256='36bad493bb4a159e06d80438daa0d994bba1fca91721d43939039d9b44636b35',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='errors-debugging-and-memory-behavior' AND x.slug='errors-debugging-and-memory-behavior-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Errors, debugging and memory behavior — practical JavaScript lab',
    x.summary='Errors, debugging and memory behavior in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='45',
    x.prerequisites='JSON parsing, try/catch, objects and garbage-collection basics.',
    x.content_markdown='# Practical lab: Errors, debugging and memory behavior

## Measurable outcome
Wrap a low-level parsing error with application context and associate non-owning metadata with an object.

## Prerequisites
JSON parsing, try/catch, objects and garbage-collection basics.

## Starting code
```javascript
import assert from ''node:assert/strict'';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error(''Settings payload is invalid JSON'', { cause });
  }
}
assert.throws(() => parseSettings(''{''), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: ''connection-7'' };
diagnostics.set(connection, { lastEvent: ''connected'' });
assert.equal(diagnostics.get(connection).lastEvent, ''connected'');
console.log(''cause=SyntaxError; weak-metadata=attached'');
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
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error(''Settings payload is invalid JSON'', { cause });
  }
}
assert.throws(() => parseSettings(''{''), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: ''connection-7'' };
diagnostics.set(connection, { lastEvent: ''connected'' });
assert.equal(diagnostics.get(connection).lastEvent, ''connected'');
console.log(''cause=SyntaxError; weak-metadata=attached'');',
    x.expected_output=NULL,
    x.walkthrough='The parsing function adds domain context while retaining the original SyntaxError as `cause`. The WeakMap attaches diagnostic metadata to the connection object without making the map an enumerable owner of every key. The example deliberately makes no claim about when garbage collection occurs.',
    x.project_exercise='Implement a parser that preserves the original cause, maps known validation errors to safe user messages and stores non-sensitive diagnostics using object-keyed metadata. Include tests for malformed and valid payloads.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='36bad493bb4a159e06d80438daa0d994bba1fca91721d43939039d9b44636b35'
WHERE l.slug='javascript' AND t.slug='errors-debugging-and-memory-behavior' AND x.slug='errors-debugging-and-memory-behavior-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Errors, debugging and memory behavior — JavaScript interview',
    x.question_text='How should application errors preserve low-level causes, and what guarantees does WeakMap provide for memory behavior?',
    x.short_answer='Wrap an underlying exception with an Error that includes a `cause` so diagnostic context is preserved. WeakMap holds keys weakly and is not enumerable, but applications cannot use it to observe or force garbage-collection timing.',
    x.detailed_answer='A boundary layer can translate a low-level exception into domain context while chaining the cause for logs and diagnostics. It should catch only errors it can handle and avoid exposing sensitive details to callers. Garbage collection reclaims unreachable objects at runtime-controlled times. WeakMap keys are weakly held and cannot be enumerated, which is useful for metadata without a strong ownership list; it does not guarantee when collection happens. Resource cleanup must use explicit lifecycle APIs rather than waiting for GC.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error(''Settings payload is invalid JSON'', { cause });
  }
}
assert.throws(() => parseSettings(''{''), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: ''connection-7'' };
diagnostics.set(connection, { lastEvent: ''connected'' });
assert.equal(diagnostics.get(connection).lastEvent, ''connected'');
console.log(''cause=SyntaxError; weak-metadata=attached'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. Why use Error cause?
2. When should an exception be translated?
3. Can WeakMap keys be enumerated?
4. Why is garbage-collection timing not a business-logic contract?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Errors, debugging and memory behavior, host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='errors-debugging-and-memory-behavior' AND x.slug='errors-debugging-and-memory-behavior-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Control flow and error handling', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling', s.source_section_hint='throw, try/catch/finally and Error objects',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='errors-debugging-and-memory-behavior-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Control flow and error handling', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling', s.source_section_hint='throw, try/catch/finally and Error objects',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='errors-debugging-and-memory-behavior-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Control flow and error handling', s.source_url='https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling', s.source_section_hint='throw, try/catch/finally and Error objects',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='errors-debugging-and-memory-behavior-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Browser APIs and DOM (host environment) — JavaScript reference',
    x.summary='Browser APIs and DOM (host environment) in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Browser APIs and DOM (host environment) — JavaScript reference

## Core contract
The DOM is a browser host API, not part of the ECMAScript language core. `querySelector` returns the first matching element or null. Event listeners should be attached to the intended target and removed when their lifecycle ends; an AbortSignal can own listener cleanup. Browser globals such as `document` must not be assumed in Node.js or worker environments.

## Worked example
```javascript
import assert from ''node:assert/strict'';

function bindSearch(root, onSearch) {
  const input = root.querySelector(''[data-search]'');
  const button = root.querySelector(''[data-submit]'');
  if (!input || !button) throw new Error(''Search form elements are missing'');
  const controller = new AbortController();
  button.addEventListener(''click'', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: ''  codivara  '' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === ''[data-search]'' ? input : selector === ''[data-submit]'' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event(''click''));
dispose();
button.dispatchEvent(new Event(''click''));
assert.deepEqual(calls, [''codivara'']);
console.log(''mock-dom-listener=once; abort-cleanup=passed'');
```

## Why the example works
The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal. The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.

## Boundary and failure analysis
Selectors can return null, multiple matches require `querySelectorAll`, and event listeners can leak when component lifecycles are not cleaned up. A mock cannot validate layout, bubbling, focus, accessibility tree, browser CSP, cross-origin fetch or real DOM integration; those require browser automation on supported engines.

## Common misconceptions
- Assuming `document` exists in every JavaScript runtime.
- Ignoring the null result from `querySelector`.
- Attaching listeners without a disposal/lifecycle strategy.
- Treating a mocked EventTarget test as a real browser integration pass.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Document.querySelector()](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector) — Selecting the first element matching a CSS selector.
- [EventTarget.addEventListener()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) — Event listener registration, options and abortable listeners.
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — AbortController and AbortSignal lifecycle for cancellable operations.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function bindSearch(root, onSearch) {
  const input = root.querySelector(''[data-search]'');
  const button = root.querySelector(''[data-submit]'');
  if (!input || !button) throw new Error(''Search form elements are missing'');
  const controller = new AbortController();
  button.addEventListener(''click'', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: ''  codivara  '' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === ''[data-search]'' ? input : selector === ''[data-submit]'' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event(''click''));
dispose();
button.dispatchEvent(new Event(''click''));
assert.deepEqual(calls, [''codivara'']);
console.log(''mock-dom-listener=once; abort-cleanup=passed'');',
    x.expected_output=NULL,
    x.explanation='The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal. The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.',
    x.common_mistakes='- Assuming `document` exists in every JavaScript runtime.
- Ignoring the null result from `querySelector`.
- Attaching listeners without a disposal/lifecycle strategy.
- Treating a mocked EventTarget test as a real browser integration pass.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector',
    x.code_sha256='3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='browser-apis-and-dom-host-environment' AND x.slug='browser-apis-and-dom-host-environment-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Browser APIs and DOM (host environment) — practical JavaScript lab',
    x.summary='Browser APIs and DOM (host environment) in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='45',
    x.prerequisites='HTML elements, CSS selectors, event listeners and basic JavaScript modules.',
    x.content_markdown='# Practical lab: Browser APIs and DOM (host environment)

## Measurable outcome
Create a lifecycle-safe DOM event binding and distinguish mocked contract tests from real browser verification.

## Prerequisites
HTML elements, CSS selectors, event listeners and basic JavaScript modules.

## Starting code
```javascript
import assert from ''node:assert/strict'';

function bindSearch(root, onSearch) {
  const input = root.querySelector(''[data-search]'');
  const button = root.querySelector(''[data-submit]'');
  if (!input || !button) throw new Error(''Search form elements are missing'');
  const controller = new AbortController();
  button.addEventListener(''click'', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: ''  codivara  '' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === ''[data-search]'' ? input : selector === ''[data-submit]'' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event(''click''));
dispose();
button.dispatchEvent(new Event(''click''));
assert.deepEqual(calls, [''codivara'']);
console.log(''mock-dom-listener=once; abort-cleanup=passed'');
```

## Guided investigation
1. Create a form with the two data attributes used by the function.
2. Call the function with the form as the root and verify trimmed input reaches the callback.
3. Test missing input and missing button behavior.
4. Call the returned cleanup function and verify later clicks no longer invoke the callback.
5. Repeat in a real browser with keyboard, focus, accessibility and browser-engine tests before production use.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build a search form component that validates missing DOM elements, handles keyboard and button submission once, aborts listeners on teardown and passes real browser tests in Chromium and Firefox.

## Evidence required before publication
- Exact sample SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Document.querySelector()](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector) — Selecting the first element matching a CSS selector.
- [EventTarget.addEventListener()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) — Event listener registration, options and abortable listeners.
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — AbortController and AbortSignal lifecycle for cancellable operations.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function bindSearch(root, onSearch) {
  const input = root.querySelector(''[data-search]'');
  const button = root.querySelector(''[data-submit]'');
  if (!input || !button) throw new Error(''Search form elements are missing'');
  const controller = new AbortController();
  button.addEventListener(''click'', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: ''  codivara  '' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === ''[data-search]'' ? input : selector === ''[data-submit]'' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event(''click''));
dispose();
button.dispatchEvent(new Event(''click''));
assert.deepEqual(calls, [''codivara'']);
console.log(''mock-dom-listener=once; abort-cleanup=passed'');',
    x.expected_output=NULL,
    x.walkthrough='The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal. The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.',
    x.project_exercise='Build a search form component that validates missing DOM elements, handles keyboard and button submission once, aborts listeners on teardown and passes real browser tests in Chromium and Firefox.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad'
WHERE l.slug='javascript' AND t.slug='browser-apis-and-dom-host-environment' AND x.slug='browser-apis-and-dom-host-environment-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Browser APIs and DOM (host environment) — JavaScript interview',
    x.question_text='Why is DOM code host-specific, and how should event listener lifetimes be controlled?',
    x.short_answer='The DOM is a browser API, not part of ECMAScript. `querySelector` can return null, and listeners should be registered with an explicit lifecycle; an AbortController can remove listeners registered with its signal. A Node mock is not a substitute for real browser tests.',
    x.detailed_answer='The document and element APIs exist in browser host environments. Code should query within a known root, validate required elements and avoid assuming browser globals in server-side JavaScript. Event listeners retain callback references and can outlive the intended component if not removed. AbortSignal options provide a lifecycle mechanism. Tests should cover null selectors, keyboard interaction, focus, accessibility and actual browsers; a mock only validates a narrower contract.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';

function bindSearch(root, onSearch) {
  const input = root.querySelector(''[data-search]'');
  const button = root.querySelector(''[data-submit]'');
  if (!input || !button) throw new Error(''Search form elements are missing'');
  const controller = new AbortController();
  button.addEventListener(''click'', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: ''  codivara  '' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === ''[data-search]'' ? input : selector === ''[data-submit]'' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event(''click''));
dispose();
button.dispatchEvent(new Event(''click''));
assert.deepEqual(calls, [''codivara'']);
console.log(''mock-dom-listener=once; abort-cleanup=passed'');',
    x.expected_output=NULL,
    x.follow_up_questions='1. What does querySelector return when there is no match?
2. When should querySelectorAll be used?
3. How does AbortSignal remove listeners?
4. Why is a DOM mock insufficient for browser compatibility?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Browser APIs and DOM (host environment), host boundaries and evidence-based validation.',
    x.official_source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='browser-apis-and-dom-host-environment' AND x.slug='browser-apis-and-dom-host-environment-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Document.querySelector()', s.source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector', s.source_section_hint='Selecting the first element matching a CSS selector',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='browser-apis-and-dom-host-environment-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Document.querySelector()', s.source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector', s.source_section_hint='Selecting the first element matching a CSS selector',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='browser-apis-and-dom-host-environment-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='Document.querySelector()', s.source_url='https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector', s.source_section_hint='Selecting the first element matching a CSS selector',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='browser-apis-and-dom-host-environment-interview')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Node.js APIs and runtime (host environment) — JavaScript reference',
    x.summary='Node.js APIs and runtime (host environment) in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.content_markdown='# Node.js APIs and runtime (host environment) — JavaScript reference

## Core contract
Node.js supplies server-side host APIs such as `node:fs/promises`, events and process metadata. These modules are not browser Web APIs and should be imported explicitly. File operations are asynchronous when using the promise API; code must still define path boundaries, collision behavior, cleanup and error handling. Runtime version data is operational evidence, not a guarantee that every platform behaves identically.

## Worked example
```javascript
import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, readFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { EventEmitter, once } from ''node:events'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-node-''));
try {
  const file = join(directory, ''record.txt'');
  await writeFile(file, ''ready\\n'', { flag: ''wx'' });
  assert.equal(await readFile(file, ''utf8''), ''ready\\n'');
  const emitter = new EventEmitter();
  const delivered = once(emitter, ''ready'');
  emitter.emit(''ready'', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Why the example works
The example uses Node''s promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`. The `finally` block removes the temporary directory regardless of success or failure.

## Boundary and failure analysis
The `wx` flag prevents silently overwriting an existing file, but the example''s temporary directory is not a substitute for validating user-supplied paths in a production service. File permissions, symlinks, path traversal, process termination and platform behavior must be considered at real trust boundaries.

## Common misconceptions
- Assuming Node built-in modules exist in a browser.
- Using synchronous file APIs on latency-sensitive server request paths without a measured reason.
- Trusting a user-provided path without root confinement and symlink-aware design.
- Forgetting cleanup on error or process shutdown.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara''s trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [File system](https://nodejs.org/docs/latest-v22.x/api/fs.html) — Node.js v22 file-system APIs and promise-based operations.
- [Events](https://nodejs.org/docs/latest-v22.x/api/events.html) — EventEmitter, event dispatch and once-based promise handling.
- [Process](https://nodejs.org/docs/latest-v22.x/api/process.html) — Process runtime information and process lifecycle.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, readFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { EventEmitter, once } from ''node:events'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-node-''));
try {
  const file = join(directory, ''record.txt'');
  await writeFile(file, ''ready\\n'', { flag: ''wx'' });
  assert.equal(await readFile(file, ''utf8''), ''ready\\n'');
  const emitter = new EventEmitter();
  const delivered = once(emitter, ''ready'');
  emitter.emit(''ready'', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.explanation='The example uses Node''s promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`. The `finally` block removes the temporary directory regardless of success or failure.',
    x.common_mistakes='- Assuming Node built-in modules exist in a browser.
- Using synchronous file APIs on latency-sensitive server request paths without a measured reason.
- Trusting a user-provided path without root confinement and symlink-aware design.
- Forgetting cleanup on error or process shutdown.',
    x.best_practices='- Separate ECMAScript semantics from browser/Node host behavior.
- Define and test normal, boundary and failure paths.
- Record exact source hash, runtime and trusted-runner evidence before publication.
- Preserve error causes and release resources on all paths.',
    x.official_source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html',
    x.code_sha256='2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='node-js-apis-and-runtime-host-environment' AND x.slug='node-js-apis-and-runtime-host-environment-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Node.js APIs and runtime (host environment) — practical JavaScript lab',
    x.summary='Node.js APIs and runtime (host environment) in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='45',
    x.prerequisites='Node.js 22.x, ECMAScript modules, promises and basic filesystem concepts.',
    x.content_markdown='# Practical lab: Node.js APIs and runtime (host environment)

## Measurable outcome
Use Node built-in asynchronous file and event APIs with unique temporary storage and reliable cleanup.

## Prerequisites
Node.js 22.x, ECMAScript modules, promises and basic filesystem concepts.

## Starting code
```javascript
import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, readFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { EventEmitter, once } from ''node:events'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-node-''));
try {
  const file = join(directory, ''record.txt'');
  await writeFile(file, ''ready\\n'', { flag: ''wx'' });
  assert.equal(await readFile(file, ''utf8''), ''ready\\n'');
  const emitter = new EventEmitter();
  const delivered = once(emitter, ''ready'');
  emitter.emit(''ready'', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Guided investigation
1. Run the sample with Node.js 22.x and record `process.versions.node`.
2. Inspect the exclusive-create flag and verify that a second write to the same path fails.
3. Await an event using `events.once` and inspect its emitted arguments.
4. Force a controlled file error and confirm the temporary directory cleanup still runs.
5. For production, design allowed-root checks and safe file names before accepting external paths.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a temporary upload staging helper that uses an allowlisted directory, exclusive file creation, bounded file sizes, cleanup on all outcomes and explicit handling for permission and disk errors.

## Evidence required before publication
- Exact sample SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [File system](https://nodejs.org/docs/latest-v22.x/api/fs.html) — Node.js v22 file-system APIs and promise-based operations.
- [Events](https://nodejs.org/docs/latest-v22.x/api/events.html) — EventEmitter, event dispatch and once-based promise handling.
- [Process](https://nodejs.org/docs/latest-v22.x/api/process.html) — Process runtime information and process lifecycle.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, readFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { EventEmitter, once } from ''node:events'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-node-''));
try {
  const file = join(directory, ''record.txt'');
  await writeFile(file, ''ready\\n'', { flag: ''wx'' });
  assert.equal(await readFile(file, ''utf8''), ''ready\\n'');
  const emitter = new EventEmitter();
  const delivered = once(emitter, ''ready'');
  emitter.emit(''ready'', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.walkthrough='The example uses Node''s promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`. The `finally` block removes the temporary directory regardless of success or failure.',
    x.project_exercise='Implement a temporary upload staging helper that uses an allowlisted directory, exclusive file creation, bounded file sizes, cleanup on all outcomes and explicit handling for permission and disk errors.',
    x.official_source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e'
WHERE l.slug='javascript' AND t.slug='node-js-apis-and-runtime-host-environment' AND x.slug='node-js-apis-and-runtime-host-environment-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Node.js APIs and runtime (host environment) — JavaScript interview',
    x.question_text='How do Node.js host APIs differ from ECMAScript features and browser Web APIs?',
    x.short_answer='ECMAScript specifies language behavior; Node.js adds host modules such as `node:fs/promises`, `node:events` and `process`. Browser APIs such as `document` are not generally available in Node. Applications should label their runtime dependency and test it in that host.',
    x.detailed_answer='Node exposes built-in modules for file I/O, networking, events, process lifecycle and other server-side capabilities. Importing `node:` specifiers makes the runtime dependency explicit. Promise-based APIs allow asynchronous control flow, but do not remove the need for validation, path confinement, resource cleanup or error handling. Code intended to run in both browser and Node environments should isolate host-specific adapters behind explicit interfaces and run integration tests in each target host.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='JavaScript',
    x.language_version='ECMAScript 2026 / Node.js 22.x',
    x.code_example='import assert from ''node:assert/strict'';
import { mkdtemp, writeFile, readFile, rm } from ''node:fs/promises'';
import { tmpdir } from ''node:os'';
import { join } from ''node:path'';
import { EventEmitter, once } from ''node:events'';

const directory = await mkdtemp(join(tmpdir(), ''codivara-node-''));
try {
  const file = join(directory, ''record.txt'');
  await writeFile(file, ''ready\\n'', { flag: ''wx'' });
  assert.equal(await readFile(file, ''utf8''), ''ready\\n'');
  const emitter = new EventEmitter();
  const delivered = once(emitter, ''ready'');
  emitter.emit(''ready'', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the benefit of a `node:` module specifier?
2. How does fs/promises differ from synchronous fs calls?
3. What does events.once return?
4. Why is path validation still required in Node applications?',
    x.interviewer_intent='Assess topic-specific JavaScript reasoning about Node.js APIs and runtime (host environment), host boundaries and evidence-based validation.',
    x.official_source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='javascript' AND t.slug='node-js-apis-and-runtime-host-environment' AND x.slug='node-js-apis-and-runtime-host-environment-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='File system', s.source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html', s.source_section_hint='Node.js v22 file-system APIs and promise-based operations',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='node-js-apis-and-runtime-host-environment-reference')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='File system', s.source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html', s.source_section_hint='Node.js v22 file-system APIs and promise-based operations',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='node-js-apis-and-runtime-host-environment-practical-lab')
  AND s.source_url='https://tc39.es/ecma262/';

UPDATE learning_content_sources s
SET s.source_title='File system', s.source_url='https://nodejs.org/docs/latest-v22.x/api/fs.html', s.source_section_hint='Node.js v22 file-system APIs and promise-based operations',
    s.source_version='ECMAScript 2026 / Node.js v22.x', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug='node-js-apis-and-runtime-host-environment-interview')
  AND s.source_url='https://tc39.es/ecma262/';
