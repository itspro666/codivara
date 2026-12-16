SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Everyday types and type inference — TypeScript reference', x.content_markdown='# Everyday types and type inference in TypeScript

## Core contract
Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values. TypeScript types are erased and do not change JavaScript runtime values. `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.

## Worked example
```typescript
const label = ''Codivara'';
let count = 3;
const maybe: unknown = JSON.parse(''{"active":true}'');
if (typeof maybe === ''object'' && maybe !== null && ''active'' in maybe && typeof maybe.active === ''boolean'') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = ''four'';
```

## Why the example works
Inference derives `label` as the literal string type, `count` as number, and `maybe` as unknown. The property access is safe only after object, null, property-existence and boolean checks. `@ts-expect-error` makes the intentional compile-time failure part of the example.

## Boundaries and failure modes
Inference can widen mutable values; JSON.parse returns any in the standard library declaration, so assigning its result to unknown immediately restores a safe boundary. A type annotation cannot validate network data. Compiler flags such as strictNullChecks affect diagnostics and must be pinned.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — The primitives; arrays; any; type annotations; inference; unknown; type assertions.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='everyday-types-and-type-inference' AND x.slug='everyday-types-and-type-inference-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='The primitives; arrays; any; type annotations; inference; unknown; type assertions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='everyday-types-and-type-inference-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Everyday types and type inference — TypeScript tutorial', x.content_markdown='# Practical lab: Everyday types and type inference

## Measurable outcome
Explain and implement the core contract: Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values. TypeScript types are erased and do not change JavaScript runtime values. `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
const label = ''Codivara'';
let count = 3;
const maybe: unknown = JSON.parse(''{"active":true}'');
if (typeof maybe === ''object'' && maybe !== null && ''active'' in maybe && typeof maybe.active === ''boolean'') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = ''four'';
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Inference can widen mutable values; JSON.parse returns any in the standard library declaration, so assigning its result to unknown immediately restores a safe boundary. A type annotation cannot validate network data. Compiler flags such as strictNullChecks affect diagnostics and must be pinned.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — The primitives; arrays; any; type annotations; inference; unknown; type assertions.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='everyday-types-and-type-inference' AND x.slug='everyday-types-and-type-inference-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='The primitives; arrays; any; type annotations; inference; unknown; type assertions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='everyday-types-and-type-inference-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Everyday types and type inference — TypeScript interview', x.question_text='What does TypeScript infer, and why should untrusted input be treated as unknown?',
    x.short_answer='The compiler infers types from initializers and usage; explicit annotations are useful at stable API boundaries. `unknown` accepts arbitrary values but blocks unsafe operations until code narrows it. Types are erased, so runtime input still needs validation.',
    x.detailed_answer='Inference reduces annotation noise but is affected by widening, contextual typing and compiler options. `any` opts out of checking and can spread unsafety; `unknown` forces the program to establish facts. A type assertion changes the compiler view only and performs no runtime check.

## Code to reason about
```typescript
const label = ''Codivara'';
let count = 3;
const maybe: unknown = JSON.parse(''{"active":true}'');
if (typeof maybe === ''object'' && maybe !== null && ''active'' in maybe && typeof maybe.active === ''boolean'') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = ''four'';
```

## Follow-up questions
1. When does a const variable receive a literal type?
2. How does unknown differ from any?
3. What does strictNullChecks change?
4. Why is a type assertion not validation?

## Practical scenario
Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — The primitives; arrays; any; type annotations; inference; unknown; type assertions.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
const label = ''Codivara'';
let count = 3;
const maybe: unknown = JSON.parse(''{"active":true}'');
if (typeof maybe === ''object'' && maybe !== null && ''active'' in maybe && typeof maybe.active === ''boolean'') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = ''four'';
```',
    x.follow_up_questions='1. When does a const variable receive a literal type?
2. How does unknown differ from any?
3. What does strictNullChecks change?
4. Why is a type assertion not validation?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='everyday-types-and-type-inference' AND x.slug='everyday-types-and-type-inference-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='The primitives; arrays; any; type annotations; inference; unknown; type assertions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='everyday-types-and-type-inference-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, object types and arrays — TypeScript reference', x.content_markdown='# Functions, object types and arrays in TypeScript

## Core contract
Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs. Object types are structural. Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.

## Worked example
```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = ''user'') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = [''typescript'', ''api''];
const user: User = { id: ''u-7'', displayName: ''Ari'', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push(''unsafe'');
```

## Why the example works
The alias gives a reusable object contract; the optional property may be absent, and the callback type makes the return type explicit. The default parameter supplies a value when the argument is omitted or undefined. Readonly prevents this reference from calling mutating array methods at compile time.

## Boundaries and failure modes
Optional is not the same as nullable. Readonly is shallow and compile-time only. JavaScript callers can violate declarations, and array/object aliasing means another mutable reference may still change the same runtime object.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html) — Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks.
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Property modifiers; optional properties; readonly properties; excess property checks; index signatures.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/functions.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='functions-object-types-and-arrays' AND x.slug='functions-object-types-and-arrays-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='More on Functions', s.source_url='https://www.typescriptlang.org/docs/handbook/2/functions.html', s.source_section_hint='Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='functions-object-types-and-arrays-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, object types and arrays — TypeScript tutorial', x.content_markdown='# Practical lab: Functions, object types and arrays

## Measurable outcome
Explain and implement the core contract: Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs. Object types are structural. Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = ''user'') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = [''typescript'', ''api''];
const user: User = { id: ''u-7'', displayName: ''Ari'', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push(''unsafe'');
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Optional is not the same as nullable. Readonly is shallow and compile-time only. JavaScript callers can violate declarations, and array/object aliasing means another mutable reference may still change the same runtime object.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html) — Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks.
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Property modifiers; optional properties; readonly properties; excess property checks; index signatures.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/functions.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='functions-object-types-and-arrays' AND x.slug='functions-object-types-and-arrays-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='More on Functions', s.source_url='https://www.typescriptlang.org/docs/handbook/2/functions.html', s.source_section_hint='Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='functions-object-types-and-arrays-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, object types and arrays — TypeScript interview', x.question_text='How do TypeScript function and object types model API contracts, and what does readonly guarantee?',
    x.short_answer='Function types constrain accepted arguments and returned values; object types are structurally checked. `readonly` prevents writes through that typed reference during compilation, but it neither deep-freezes nor validates the runtime object.',
    x.detailed_answer='Optional properties model possible absence, while union with null models an explicit null value. Function parameter variance and contextual typing affect assignability. Readonly is a static access restriction; use runtime copying/freezing when runtime immutability is required.

## Code to reason about
```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = ''user'') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = [''typescript'', ''api''];
const user: User = { id: ''u-7'', displayName: ''Ari'', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push(''unsafe'');
```

## Follow-up questions
1. What is the difference between `name?: string` and `name: string | undefined`?
2. Does readonly freeze an object?
3. How are rest parameters typed?
4. Why can aliasing defeat assumptions about readonly?

## Practical scenario
Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html) — Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks.
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Property modifiers; optional properties; readonly properties; excess property checks; index signatures.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/functions.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = ''user'') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = [''typescript'', ''api''];
const user: User = { id: ''u-7'', displayName: ''Ari'', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push(''unsafe'');
```',
    x.follow_up_questions='1. What is the difference between `name?: string` and `name: string | undefined`?
2. Does readonly freeze an object?
3. How are rest parameters typed?
4. Why can aliasing defeat assumptions about readonly?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='functions-object-types-and-arrays' AND x.slug='functions-object-types-and-arrays-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='More on Functions', s.source_url='https://www.typescriptlang.org/docs/handbook/2/functions.html', s.source_section_hint='Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='functions-object-types-and-arrays-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Unions, intersections and narrowing — TypeScript reference', x.content_markdown='# Unions, intersections and narrowing in TypeScript

## Core contract
Union types express alternatives; code must narrow before using members that are not common to every alternative. Discriminated unions use a shared literal property to make control flow exhaustive. Intersections combine requirements, but conflicting property types can produce unusable types.

## Worked example
```typescript
type Result<T> = { kind: ''ok''; value: T } | { kind: ''error''; message: string };
function unwrap<T>(result: Result<T>): T {
  switch (result.kind) {
    case ''ok'': return result.value;
    case ''error'': throw new Error(result.message);
    default: { const exhaustive: never = result; return exhaustive; }
  }
}
console.log(unwrap({ kind: ''ok'', value: 42 }));
```

## Why the example works
The literal `kind` discriminant narrows the union in each switch branch. If a new variant is added and not handled, assignment to never fails compilation, providing an exhaustiveness check.

## Boundaries and failure modes
Narrowing is control-flow-sensitive and can be invalidated by mutation or aliasing in complex code. `in` checks property presence, not its semantic validity. Intersection does not mean merge at runtime; it is a static requirement.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness.
- [Unions and Intersections](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types) — Union types and intersection types.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='unions-intersections-and-narrowing' AND x.slug='unions-intersections-and-narrowing-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Narrowing', s.source_url='https://www.typescriptlang.org/docs/handbook/2/narrowing.html', s.source_section_hint='typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='unions-intersections-and-narrowing-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Unions, intersections and narrowing — TypeScript tutorial', x.content_markdown='# Practical lab: Unions, intersections and narrowing

## Measurable outcome
Explain and implement the core contract: Union types express alternatives; code must narrow before using members that are not common to every alternative. Discriminated unions use a shared literal property to make control flow exhaustive. Intersections combine requirements, but conflicting property types can produce unusable types.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Result<T> = { kind: ''ok''; value: T } | { kind: ''error''; message: string };
function unwrap<T>(result: Result<T>): T {
  switch (result.kind) {
    case ''ok'': return result.value;
    case ''error'': throw new Error(result.message);
    default: { const exhaustive: never = result; return exhaustive; }
  }
}
console.log(unwrap({ kind: ''ok'', value: 42 }));
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Narrowing is control-flow-sensitive and can be invalidated by mutation or aliasing in complex code. `in` checks property presence, not its semantic validity. Intersection does not mean merge at runtime; it is a static requirement.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness.
- [Unions and Intersections](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types) — Union types and intersection types.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='unions-intersections-and-narrowing' AND x.slug='unions-intersections-and-narrowing-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Narrowing', s.source_url='https://www.typescriptlang.org/docs/handbook/2/narrowing.html', s.source_section_hint='typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='unions-intersections-and-narrowing-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Unions, intersections and narrowing — TypeScript interview', x.question_text='How do discriminated unions and the never type support exhaustive handling?',
    x.short_answer='A discriminated union shares a literal property whose value identifies each variant. Control-flow analysis narrows the current branch. Assigning the remaining value to never makes missing variants a compile-time error.',
    x.detailed_answer='Unions represent values satisfying at least one member type; intersections require satisfying all constituent types. Narrowing can use typeof, instanceof, in, equality checks, user-defined predicates and discriminants. Exhaustiveness is a maintainability technique, not runtime schema validation.

## Code to reason about
```typescript
type Result<T> = { kind: ''ok''; value: T } | { kind: ''error''; message: string };
function unwrap<T>(result: Result<T>): T {
  switch (result.kind) {
    case ''ok'': return result.value;
    case ''error'': throw new Error(result.message);
    default: { const exhaustive: never = result; return exhaustive; }
  }
}
console.log(unwrap({ kind: ''ok'', value: 42 }));
```

## Follow-up questions
1. What is a discriminant?
2. When can intersection properties conflict?
3. What does never represent?
4. Does a user-defined type predicate validate data automatically?

## Practical scenario
Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness.
- [Unions and Intersections](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types) — Union types and intersection types.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
type Result<T> = { kind: ''ok''; value: T } | { kind: ''error''; message: string };
function unwrap<T>(result: Result<T>): T {
  switch (result.kind) {
    case ''ok'': return result.value;
    case ''error'': throw new Error(result.message);
    default: { const exhaustive: never = result; return exhaustive; }
  }
}
console.log(unwrap({ kind: ''ok'', value: 42 }));
```',
    x.follow_up_questions='1. What is a discriminant?
2. When can intersection properties conflict?
3. What does never represent?
4. Does a user-defined type predicate validate data automatically?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='unions-intersections-and-narrowing' AND x.slug='unions-intersections-and-narrowing-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Narrowing', s.source_url='https://www.typescriptlang.org/docs/handbook/2/narrowing.html', s.source_section_hint='typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='unions-intersections-and-narrowing-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Interfaces, type aliases and structural typing — TypeScript reference', x.content_markdown='# Interfaces, type aliases and structural typing in TypeScript

## Core contract
TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals. Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.

## Worked example
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: ''r-1'', createdAt: new Date(), internalFlag: true };
const audited: Audited = record;
const outcome: ApiOutcome<Audited> = { ok: true, data: audited };
console.log(outcome.ok, audited.id);
```

## Why the example works
The variable has at least the members required by Audited, so the assignment is structurally compatible despite its additional property. The generic alias expresses a discriminated success/failure union that can be specialized for a payload type.

## Boundaries and failure modes
Excess-property checks are contextual checks, not exact-object or security guarantees. Declaration merging can unexpectedly augment public interfaces. Avoid treating compile-time shape compatibility as a sanitizer for untrusted JavaScript objects.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Type aliases; interfaces; extending; intersection types; excess property checks.
- [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html) — Structural typing; compatibility; function parameter and return compatibility.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='interfaces-type-aliases-and-structural-typing' AND x.slug='interfaces-type-aliases-and-structural-typing-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Object Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/objects.html', s.source_section_hint='Type aliases; interfaces; extending; intersection types; excess property checks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='interfaces-type-aliases-and-structural-typing-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Interfaces, type aliases and structural typing — TypeScript tutorial', x.content_markdown='# Practical lab: Interfaces, type aliases and structural typing

## Measurable outcome
Explain and implement the core contract: TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals. Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: ''r-1'', createdAt: new Date(), internalFlag: true };
const audited: Audited = record;
const outcome: ApiOutcome<Audited> = { ok: true, data: audited };
console.log(outcome.ok, audited.id);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Excess-property checks are contextual checks, not exact-object or security guarantees. Declaration merging can unexpectedly augment public interfaces. Avoid treating compile-time shape compatibility as a sanitizer for untrusted JavaScript objects.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Type aliases; interfaces; extending; intersection types; excess property checks.
- [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html) — Structural typing; compatibility; function parameter and return compatibility.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='interfaces-type-aliases-and-structural-typing' AND x.slug='interfaces-type-aliases-and-structural-typing-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Object Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/objects.html', s.source_section_hint='Type aliases; interfaces; extending; intersection types; excess property checks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='interfaces-type-aliases-and-structural-typing-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Interfaces, type aliases and structural typing — TypeScript interview', x.question_text='What is structural typing, and when might an interface be preferable to a type alias?',
    x.short_answer='Structural typing checks required members rather than nominal declaration identity. Interfaces are convenient for object contracts, extension and declaration merging; aliases can express unions, tuples and other type expressions.',
    x.detailed_answer='Compatibility depends on member types and function variance rules, not merely property names. Excess-property checks catch likely mistakes on fresh literals but do not make object types exact. Module augmentation and declaration merging should be intentional and documented.

## Code to reason about
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: ''r-1'', createdAt: new Date(), internalFlag: true };
const audited: Audited = record;
const outcome: ApiOutcome<Audited> = { ok: true, data: audited };
console.log(outcome.ok, audited.id);
```

## Follow-up questions
1. Does TypeScript use nominal typing by default?
2. What is declaration merging?
3. Why can a variable with extra properties be assignable?
4. How do type aliases represent unions?

## Practical scenario
Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Type aliases; interfaces; extending; intersection types; excess property checks.
- [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html) — Structural typing; compatibility; function parameter and return compatibility.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: ''r-1'', createdAt: new Date(), internalFlag: true };
const audited: Audited = record;
const outcome: ApiOutcome<Audited> = { ok: true, data: audited };
console.log(outcome.ok, audited.id);
```',
    x.follow_up_questions='1. Does TypeScript use nominal typing by default?
2. What is declaration merging?
3. Why can a variable with extra properties be assignable?
4. How do type aliases represent unions?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='interfaces-type-aliases-and-structural-typing' AND x.slug='interfaces-type-aliases-and-structural-typing-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Object Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/objects.html', s.source_section_hint='Type aliases; interfaces; extending; intersection types; excess property checks', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='interfaces-type-aliases-and-structural-typing-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Generics and reusable type-safe APIs — TypeScript reference', x.content_markdown='# Generics and reusable type-safe APIs in TypeScript

## Core contract
Generics preserve relationships between input and output types instead of erasing them to any. Constraints state the minimum capabilities required; defaults and inference improve ergonomics. A generic should model a real relationship, not add parameters that callers cannot meaningfully determine.

## Worked example
```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function getByKey<T, K extends keyof T>(value: T, key: K): T[K] {
  return value[key];
}
const account = { id: ''a-1'', enabled: true };
const id = getByKey(account, ''id''); // string
const enabled = getByKey(account, ''enabled''); // boolean
console.log(first([1, 2]), id, enabled);
```

## Why the example works
T is inferred from the readonly array. K is constrained to keys of T, and indexed access T[K] ties the return type to the chosen key. The call sites retain precise string and boolean result types.

## Boundaries and failure modes
Generic constraints do not validate runtime values. Inference can choose wider types than intended; readonly inputs avoid accidental mutation in the implementation but do not guarantee deep immutability. Avoid unsound casts to force a generic relationship.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) — Generic functions; inference; constraints; keyof; generic parameter defaults.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/generics.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='generics-and-reusable-type-safe-apis' AND x.slug='generics-and-reusable-type-safe-apis-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Generics', s.source_url='https://www.typescriptlang.org/docs/handbook/2/generics.html', s.source_section_hint='Generic functions; inference; constraints; keyof; generic parameter defaults', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='generics-and-reusable-type-safe-apis-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Generics and reusable type-safe APIs — TypeScript tutorial', x.content_markdown='# Practical lab: Generics and reusable type-safe APIs

## Measurable outcome
Explain and implement the core contract: Generics preserve relationships between input and output types instead of erasing them to any. Constraints state the minimum capabilities required; defaults and inference improve ergonomics. A generic should model a real relationship, not add parameters that callers cannot meaningfully determine.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function getByKey<T, K extends keyof T>(value: T, key: K): T[K] {
  return value[key];
}
const account = { id: ''a-1'', enabled: true };
const id = getByKey(account, ''id''); // string
const enabled = getByKey(account, ''enabled''); // boolean
console.log(first([1, 2]), id, enabled);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Generic constraints do not validate runtime values. Inference can choose wider types than intended; readonly inputs avoid accidental mutation in the implementation but do not guarantee deep immutability. Avoid unsound casts to force a generic relationship.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) — Generic functions; inference; constraints; keyof; generic parameter defaults.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/generics.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='generics-and-reusable-type-safe-apis' AND x.slug='generics-and-reusable-type-safe-apis-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Generics', s.source_url='https://www.typescriptlang.org/docs/handbook/2/generics.html', s.source_section_hint='Generic functions; inference; constraints; keyof; generic parameter defaults', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='generics-and-reusable-type-safe-apis-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Generics and reusable type-safe APIs — TypeScript interview', x.question_text='How do generic constraints and keyof preserve relationships in reusable APIs?',
    x.short_answer='Generics parameterize a type relationship. `K extends keyof T` limits K to valid keys, and `T[K]` returns the property type associated with that key.',
    x.detailed_answer='Inference derives type arguments from call-site evidence; constraints restrict the legal set but do not necessarily determine one exact subtype. Generic APIs should preserve correlations between arguments and results. Runtime checks remain separate for external data.

## Code to reason about
```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function getByKey<T, K extends keyof T>(value: T, key: K): T[K] {
  return value[key];
}
const account = { id: ''a-1'', enabled: true };
const id = getByKey(account, ''id''); // string
const enabled = getByKey(account, ''enabled''); // boolean
console.log(first([1, 2]), id, enabled);
```

## Follow-up questions
1. What is the purpose of extends in a generic parameter?
2. How does T[K] work?
3. When would a generic default help?
4. Why is any usually weaker than a generic?

## Practical scenario
Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) — Generic functions; inference; constraints; keyof; generic parameter defaults.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/generics.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function getByKey<T, K extends keyof T>(value: T, key: K): T[K] {
  return value[key];
}
const account = { id: ''a-1'', enabled: true };
const id = getByKey(account, ''id''); // string
const enabled = getByKey(account, ''enabled''); // boolean
console.log(first([1, 2]), id, enabled);
```',
    x.follow_up_questions='1. What is the purpose of extends in a generic parameter?
2. How does T[K] work?
3. When would a generic default help?
4. Why is any usually weaker than a generic?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='generics-and-reusable-type-safe-apis' AND x.slug='generics-and-reusable-type-safe-apis-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Generics', s.source_url='https://www.typescriptlang.org/docs/handbook/2/generics.html', s.source_section_hint='Generic functions; inference; constraints; keyof; generic parameter defaults', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='generics-and-reusable-type-safe-apis-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Classes, access modifiers and abstract classes — TypeScript reference', x.content_markdown='# Classes, access modifiers and abstract classes in TypeScript

## Core contract
Classes provide runtime constructors and prototype-based instance behavior. TypeScript adds static access modifiers, parameter properties, abstract members and implements checks. `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.

## Worked example
```typescript
abstract class Repository<T> {
  protected abstract keyOf(value: T): string;
  private readonly values = new Map<string, T>();
  save(value: T): void { this.values.set(this.keyOf(value), value); }
  find(key: string): T | undefined { return this.values.get(key); }
}
type Product = { id: string; name: string };
class ProductRepository extends Repository<Product> {
  protected keyOf(product: Product): string { return product.id; }
}
const repo = new ProductRepository(); repo.save({ id: ''p-1'', name: ''Pen'' });
console.log(repo.find(''p-1'')?.name);
```

## Why the example works
The abstract class cannot be instantiated directly and requires subclasses to implement keyOf. The generic parameter preserves the stored value type. The private map is inaccessible through ordinary TypeScript-checked code outside the class.

## Boundaries and failure modes
TypeScript private is not equivalent to JavaScript #private runtime enforcement. Inheritance can create fragile base-class contracts. Abstract classes have runtime identity; interfaces do not. Prefer composition when subclassing adds coupling without a genuine substitutability relationship.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html) — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/classes.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='classes-access-modifiers-and-abstract-classes' AND x.slug='classes-access-modifiers-and-abstract-classes-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Classes', s.source_url='https://www.typescriptlang.org/docs/handbook/2/classes.html', s.source_section_hint='Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='classes-access-modifiers-and-abstract-classes-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Classes, access modifiers and abstract classes — TypeScript tutorial', x.content_markdown='# Practical lab: Classes, access modifiers and abstract classes

## Measurable outcome
Explain and implement the core contract: Classes provide runtime constructors and prototype-based instance behavior. TypeScript adds static access modifiers, parameter properties, abstract members and implements checks. `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
abstract class Repository<T> {
  protected abstract keyOf(value: T): string;
  private readonly values = new Map<string, T>();
  save(value: T): void { this.values.set(this.keyOf(value), value); }
  find(key: string): T | undefined { return this.values.get(key); }
}
type Product = { id: string; name: string };
class ProductRepository extends Repository<Product> {
  protected keyOf(product: Product): string { return product.id; }
}
const repo = new ProductRepository(); repo.save({ id: ''p-1'', name: ''Pen'' });
console.log(repo.find(''p-1'')?.name);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
TypeScript private is not equivalent to JavaScript #private runtime enforcement. Inheritance can create fragile base-class contracts. Abstract classes have runtime identity; interfaces do not. Prefer composition when subclassing adds coupling without a genuine substitutability relationship.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html) — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/classes.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='classes-access-modifiers-and-abstract-classes' AND x.slug='classes-access-modifiers-and-abstract-classes-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Classes', s.source_url='https://www.typescriptlang.org/docs/handbook/2/classes.html', s.source_section_hint='Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='classes-access-modifiers-and-abstract-classes-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Classes, access modifiers and abstract classes — TypeScript interview', x.question_text='How do abstract classes, interfaces and private fields differ?',
    x.short_answer='An abstract class is a runtime class that cannot be instantiated directly and can require subclass implementations. An interface is erased and describes a static contract. TypeScript private/protected restrict access in type checking; ECMAScript #private provides runtime field privacy.',
    x.detailed_answer='Class inheritance combines runtime prototype behavior with static checking. Abstract members define required subclass behavior. TypeScript access modifiers do not automatically become runtime security controls; emitted output and target settings affect downlevel representation.

## Code to reason about
```typescript
abstract class Repository<T> {
  protected abstract keyOf(value: T): string;
  private readonly values = new Map<string, T>();
  save(value: T): void { this.values.set(this.keyOf(value), value); }
  find(key: string): T | undefined { return this.values.get(key); }
}
type Product = { id: string; name: string };
class ProductRepository extends Repository<Product> {
  protected keyOf(product: Product): string { return product.id; }
}
const repo = new ProductRepository(); repo.save({ id: ''p-1'', name: ''Pen'' });
console.log(repo.find(''p-1'')?.name);
```

## Follow-up questions
1. Can an interface contain runtime implementation?
2. What does implements check?
3. How does #private differ from private?
4. When is composition preferable to inheritance?

## Practical scenario
Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html) — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/classes.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
abstract class Repository<T> {
  protected abstract keyOf(value: T): string;
  private readonly values = new Map<string, T>();
  save(value: T): void { this.values.set(this.keyOf(value), value); }
  find(key: string): T | undefined { return this.values.get(key); }
}
type Product = { id: string; name: string };
class ProductRepository extends Repository<Product> {
  protected keyOf(product: Product): string { return product.id; }
}
const repo = new ProductRepository(); repo.save({ id: ''p-1'', name: ''Pen'' });
console.log(repo.find(''p-1'')?.name);
```',
    x.follow_up_questions='1. Can an interface contain runtime implementation?
2. What does implements check?
3. How does #private differ from private?
4. When is composition preferable to inheritance?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='classes-access-modifiers-and-abstract-classes' AND x.slug='classes-access-modifiers-and-abstract-classes-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Classes', s.source_url='https://www.typescriptlang.org/docs/handbook/2/classes.html', s.source_section_hint='Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='classes-access-modifiers-and-abstract-classes-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Modules, declaration files and module resolution — TypeScript reference', x.content_markdown='# Modules, declaration files and module resolution in TypeScript

## Core contract
An import/export makes a file a module under TypeScript module detection rules. Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions. Declaration files describe types for JavaScript modules; they do not implement runtime code.

## Worked example
```typescript
// math.ts
export function multiply(a: number, b: number): number { return a * b; }

// app.ts
import { multiply } from ''./math.js'';
const total: number = multiply(6, 7);
console.log(total);

// In NodeNext projects, the package type, emitted extension and Node''s
// runtime resolver must agree; a .d.ts file alone cannot create a module.
```

## Why the example works
The import specifier is resolved by the configured TypeScript module resolver and must remain valid for the target runtime after emission. The declaration of multiply is inferred from its implementation and exported to consumers.

## Boundaries and failure modes
Editor resolution success does not guarantee Node/browser runtime resolution. CommonJS and ESM differ; package.json exports, type, conditions and file extensions matter. Ambient declarations can lie about runtime behavior if not kept in sync.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) — Module detection; imports and exports; module resolution; package exports and conditions.
- [Declaration Files](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html) — Declaration files; ambient modules; publishing declarations.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/modules.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='modules-declaration-files-and-module-resolution' AND x.slug='modules-declaration-files-and-module-resolution-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Modules', s.source_url='https://www.typescriptlang.org/docs/handbook/2/modules.html', s.source_section_hint='Module detection; imports and exports; module resolution; package exports and conditions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='modules-declaration-files-and-module-resolution-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Modules, declaration files and module resolution — TypeScript tutorial', x.content_markdown='# Practical lab: Modules, declaration files and module resolution

## Measurable outcome
Explain and implement the core contract: An import/export makes a file a module under TypeScript module detection rules. Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions. Declaration files describe types for JavaScript modules; they do not implement runtime code.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
// math.ts
export function multiply(a: number, b: number): number { return a * b; }

// app.ts
import { multiply } from ''./math.js'';
const total: number = multiply(6, 7);
console.log(total);

// In NodeNext projects, the package type, emitted extension and Node''s
// runtime resolver must agree; a .d.ts file alone cannot create a module.
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Editor resolution success does not guarantee Node/browser runtime resolution. CommonJS and ESM differ; package.json exports, type, conditions and file extensions matter. Ambient declarations can lie about runtime behavior if not kept in sync.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) — Module detection; imports and exports; module resolution; package exports and conditions.
- [Declaration Files](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html) — Declaration files; ambient modules; publishing declarations.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/modules.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='modules-declaration-files-and-module-resolution' AND x.slug='modules-declaration-files-and-module-resolution-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Modules', s.source_url='https://www.typescriptlang.org/docs/handbook/2/modules.html', s.source_section_hint='Module detection; imports and exports; module resolution; package exports and conditions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='modules-declaration-files-and-module-resolution-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Modules, declaration files and module resolution — TypeScript interview', x.question_text='What role do declaration files and moduleResolution play, and why is type resolution not runtime loading?',
    x.short_answer='Declaration files provide compile-time descriptions of module exports. moduleResolution determines how TypeScript finds source or declaration files, while the runtime independently resolves and loads emitted JavaScript according to its module system and package configuration.',
    x.detailed_answer='Module kind and module resolution are related but distinct compiler settings. NodeNext models Node ESM/CommonJS rules using package metadata and extensions. Bundler resolution models bundler-oriented behavior. A declaration file contributes types only; it does not provide executable implementation.

## Code to reason about
```typescript
// math.ts
export function multiply(a: number, b: number): number { return a * b; }

// app.ts
import { multiply } from ''./math.js'';
const total: number = multiply(6, 7);
console.log(total);

// In NodeNext projects, the package type, emitted extension and Node''s
// runtime resolver must agree; a .d.ts file alone cannot create a module.
```

## Follow-up questions
1. What is the difference between .ts and .d.ts?
2. How does package.json type affect Node?
3. Why can a compile succeed but runtime import fail?
4. When should moduleResolution be Bundler?

## Practical scenario
Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) — Module detection; imports and exports; module resolution; package exports and conditions.
- [Declaration Files](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html) — Declaration files; ambient modules; publishing declarations.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/modules.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
// math.ts
export function multiply(a: number, b: number): number { return a * b; }

// app.ts
import { multiply } from ''./math.js'';
const total: number = multiply(6, 7);
console.log(total);

// In NodeNext projects, the package type, emitted extension and Node''s
// runtime resolver must agree; a .d.ts file alone cannot create a module.
```',
    x.follow_up_questions='1. What is the difference between .ts and .d.ts?
2. How does package.json type affect Node?
3. Why can a compile succeed but runtime import fail?
4. When should moduleResolution be Bundler?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='modules-declaration-files-and-module-resolution' AND x.slug='modules-declaration-files-and-module-resolution-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Modules', s.source_url='https://www.typescriptlang.org/docs/handbook/2/modules.html', s.source_section_hint='Module detection; imports and exports; module resolution; package exports and conditions', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='modules-declaration-files-and-module-resolution-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='TypeScript setup, compiler and project configuration — TypeScript reference', x.content_markdown='# TypeScript setup, compiler and project configuration in TypeScript

## Core contract
The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior. A tsconfig file is a reproducibility contract. `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.

## Worked example
```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022", "module": "NodeNext",
    "moduleResolution": "NodeNext", "strict": true,
    "noEmitOnError": true, "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
// Reproducible project check: npx tsc --project tsconfig.json --noEmit
```

## Why the example works
The target controls emitted syntax, module settings define the module contract, strict enables a family of stronger checks, and noEmitOnError prevents output when diagnostics exist. The command explicitly selects the project configuration.

## Boundaries and failure modes
Compiler defaults change across versions; pin TypeScript and runtime versions. `lib` controls ambient platform declarations, not polyfills. `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision. Build tools may override or bypass tsc.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [TSConfig Reference](https://www.typescriptlang.org/tsconfig/) — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/tsconfig/
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='typescript-setup-compiler-and-project-configuration' AND x.slug='typescript-setup-compiler-and-project-configuration-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='TSConfig Reference', s.source_url='https://www.typescriptlang.org/tsconfig/', s.source_section_hint='Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='typescript-setup-compiler-and-project-configuration-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='TypeScript setup, compiler and project configuration — TypeScript tutorial', x.content_markdown='# Practical lab: TypeScript setup, compiler and project configuration

## Measurable outcome
Explain and implement the core contract: The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior. A tsconfig file is a reproducibility contract. `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022", "module": "NodeNext",
    "moduleResolution": "NodeNext", "strict": true,
    "noEmitOnError": true, "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
// Reproducible project check: npx tsc --project tsconfig.json --noEmit
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Compiler defaults change across versions; pin TypeScript and runtime versions. `lib` controls ambient platform declarations, not polyfills. `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision. Build tools may override or bypass tsc.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [TSConfig Reference](https://www.typescriptlang.org/tsconfig/) — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/tsconfig/
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='typescript-setup-compiler-and-project-configuration' AND x.slug='typescript-setup-compiler-and-project-configuration-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='TSConfig Reference', s.source_url='https://www.typescriptlang.org/tsconfig/', s.source_section_hint='Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='typescript-setup-compiler-and-project-configuration-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='TypeScript setup, compiler and project configuration — TypeScript interview', x.question_text='Why should a TypeScript project pin its compiler and invoke tsc with an explicit project?',
    x.short_answer='Compiler version and tsconfig jointly determine diagnostics and emitted output. An explicit project invocation makes the selected configuration and source set clear; CI should use the lockfile-installed compiler rather than an unpinned global binary.',
    x.detailed_answer='Target, module, moduleResolution, lib, strictness and emit settings control different parts of the build. A type checker does not automatically bundle, polyfill or execute code. Reproducibility requires a pinned toolchain, deterministic package install and recorded commands.

## Code to reason about
```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022", "module": "NodeNext",
    "moduleResolution": "NodeNext", "strict": true,
    "noEmitOnError": true, "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
// Reproducible project check: npx tsc --project tsconfig.json --noEmit
```

## Follow-up questions
1. Does target install missing runtime APIs?
2. What does lib control?
3. What is the difference between tsc -p and tsc file.ts?
4. When can skipLibCheck hide incompatibilities?

## Practical scenario
Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [TSConfig Reference](https://www.typescriptlang.org/tsconfig/) — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/tsconfig/
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022", "module": "NodeNext",
    "moduleResolution": "NodeNext", "strict": true,
    "noEmitOnError": true, "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
// Reproducible project check: npx tsc --project tsconfig.json --noEmit
```',
    x.follow_up_questions='1. Does target install missing runtime APIs?
2. What does lib control?
3. What is the difference between tsc -p and tsc file.ts?
4. When can skipLibCheck hide incompatibilities?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='typescript-setup-compiler-and-project-configuration' AND x.slug='typescript-setup-compiler-and-project-configuration-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='TSConfig Reference', s.source_url='https://www.typescriptlang.org/tsconfig/', s.source_section_hint='Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='typescript-setup-compiler-and-project-configuration-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compiler options, build and project references — TypeScript reference', x.content_markdown='# Compiler options, build and project references in TypeScript

## Core contract
Project references split a codebase into dependency-aware TypeScript projects. Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata. `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.

## Worked example
```typescript
// tsconfig.json at solution root
{
  "files": [],
  "references": [{ "path": "./packages/core" }, { "path": "./apps/web" }]
}
// packages/core/tsconfig.json should enable composite and define its outputs.
// apps/web/tsconfig.json references ../packages/core.
// Build the graph: npx tsc --build --verbose
```

## Why the example works
The root config describes a project graph rather than compiling every source file itself. The build mode follows references in dependency order and reports which projects need rebuilding.

## Boundaries and failure modes
Project references do not replace package-manager dependency declarations or runtime bundling. Stale generated declarations can mislead consumers if build ordering is bypassed. Incremental metadata is a cache, not a source of truth; clean builds remain necessary in CI.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) — References; composite; declaration outputs; build mode; incremental build; clean builds.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/project-references.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='compiler-options-build-and-project-references' AND x.slug='compiler-options-build-and-project-references-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Project References', s.source_url='https://www.typescriptlang.org/docs/handbook/project-references.html', s.source_section_hint='References; composite; declaration outputs; build mode; incremental build; clean builds', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='compiler-options-build-and-project-references-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compiler options, build and project references — TypeScript tutorial', x.content_markdown='# Practical lab: Compiler options, build and project references

## Measurable outcome
Explain and implement the core contract: Project references split a codebase into dependency-aware TypeScript projects. Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata. `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
// tsconfig.json at solution root
{
  "files": [],
  "references": [{ "path": "./packages/core" }, { "path": "./apps/web" }]
}
// packages/core/tsconfig.json should enable composite and define its outputs.
// apps/web/tsconfig.json references ../packages/core.
// Build the graph: npx tsc --build --verbose
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Project references do not replace package-manager dependency declarations or runtime bundling. Stale generated declarations can mislead consumers if build ordering is bypassed. Incremental metadata is a cache, not a source of truth; clean builds remain necessary in CI.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) — References; composite; declaration outputs; build mode; incremental build; clean builds.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/project-references.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='compiler-options-build-and-project-references' AND x.slug='compiler-options-build-and-project-references-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Project References', s.source_url='https://www.typescriptlang.org/docs/handbook/project-references.html', s.source_section_hint='References; composite; declaration outputs; build mode; incremental build; clean builds', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='compiler-options-build-and-project-references-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compiler options, build and project references — TypeScript interview', x.question_text='How do project references and tsc --build help scale a TypeScript monorepo?',
    x.short_answer='Project references define dependencies between TypeScript projects. Build mode processes the graph in dependency order and can reuse incremental outputs, while composite projects produce the metadata and declarations required for reliable references.',
    x.detailed_answer='Use references to establish explicit compile-time boundaries and reduce whole-repository rebuilds. Keep package/runtime dependencies explicit, ensure declaration outputs correspond to current source, and validate both clean and incremental builds. A successful referenced build does not deploy or bundle the application.

## Code to reason about
```typescript
// tsconfig.json at solution root
{
  "files": [],
  "references": [{ "path": "./packages/core" }, { "path": "./apps/web" }]
}
// packages/core/tsconfig.json should enable composite and define its outputs.
// apps/web/tsconfig.json references ../packages/core.
// Build the graph: npx tsc --build --verbose
```

## Follow-up questions
1. What does composite enable?
2. Why do consumers use declaration outputs?
3. What is the role of tsbuildinfo?
4. Why run a clean CI build as well as incremental builds?

## Practical scenario
Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) — References; composite; declaration outputs; build mode; incremental build; clean builds.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/project-references.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
// tsconfig.json at solution root
{
  "files": [],
  "references": [{ "path": "./packages/core" }, { "path": "./apps/web" }]
}
// packages/core/tsconfig.json should enable composite and define its outputs.
// apps/web/tsconfig.json references ../packages/core.
// Build the graph: npx tsc --build --verbose
```',
    x.follow_up_questions='1. What does composite enable?
2. Why do consumers use declaration outputs?
3. What is the role of tsbuildinfo?
4. Why run a clean CI build as well as incremental builds?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='compiler-options-build-and-project-references' AND x.slug='compiler-options-build-and-project-references-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Project References', s.source_url='https://www.typescriptlang.org/docs/handbook/project-references.html', s.source_section_hint='References; composite; declaration outputs; build mode; incremental build; clean builds', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='compiler-options-build-and-project-references-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Conditional, mapped and template literal types — TypeScript reference', x.content_markdown='# Conditional, mapped and template literal types in TypeScript

## Core contract
Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns. These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.

## Worked example
```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<''save''>; // ''onSave''
const draft: Draft = { title: ''notes'' };
const event: SaveEvent = ''onSave'';
console.log(draft, event);
```

## Why the example works
The conditional type infers the array element type; the mapped type iterates over keys and makes each property optional; the template literal combines a prefix with a capitalized string literal. These are compile-time transformations only.

## Boundaries and failure modes
Conditional types distribute over unions when the checked type parameter is naked on the left of extends. Wrapping both sides in tuples suppresses distribution. Recursive and cross-product template types can increase compiler work substantially.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html) — Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='conditional-mapped-and-template-literal-types' AND x.slug='conditional-mapped-and-template-literal-types-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Creating Types from Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/types-from-types.html', s.source_section_hint='Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='conditional-mapped-and-template-literal-types-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Conditional, mapped and template literal types — TypeScript tutorial', x.content_markdown='# Practical lab: Conditional, mapped and template literal types

## Measurable outcome
Explain and implement the core contract: Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns. These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<''save''>; // ''onSave''
const draft: Draft = { title: ''notes'' };
const event: SaveEvent = ''onSave'';
console.log(draft, event);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Conditional types distribute over unions when the checked type parameter is naked on the left of extends. Wrapping both sides in tuples suppresses distribution. Recursive and cross-product template types can increase compiler work substantially.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html) — Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='conditional-mapped-and-template-literal-types' AND x.slug='conditional-mapped-and-template-literal-types-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Creating Types from Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/types-from-types.html', s.source_section_hint='Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='conditional-mapped-and-template-literal-types-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Conditional, mapped and template literal types — TypeScript interview', x.question_text='What does distributive conditional typing mean, and how do mapped types transform object properties?',
    x.short_answer='A conditional type distributes over a union when its checked type is a naked type parameter. A mapped type iterates over keys such as keyof T and computes a property type for each key.',
    x.detailed_answer='Conditional types use assignability to choose a branch and can infer components with infer. Mapped types can add/remove readonly or optional modifiers. Template literal types form unions of string patterns. These operations are erased and should not be mistaken for runtime transformations.

## Code to reason about
```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<''save''>; // ''onSave''
const draft: Draft = { title: ''notes'' };
const event: SaveEvent = ''onSave'';
console.log(draft, event);
```

## Follow-up questions
1. How can you suppress distributive behavior?
2. What does infer bind?
3. How do mapped modifiers work?
4. Why can recursive type-level computation hurt editor performance?

## Practical scenario
Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html) — Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<''save''>; // ''onSave''
const draft: Draft = { title: ''notes'' };
const event: SaveEvent = ''onSave'';
console.log(draft, event);
```',
    x.follow_up_questions='1. How can you suppress distributive behavior?
2. What does infer bind?
3. How do mapped modifiers work?
4. Why can recursive type-level computation hurt editor performance?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='conditional-mapped-and-template-literal-types' AND x.slug='conditional-mapped-and-template-literal-types-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Creating Types from Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/types-from-types.html', s.source_section_hint='Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='conditional-mapped-and-template-literal-types-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Utility types and type-level programming — TypeScript reference', x.content_markdown='# Utility types and type-level programming in TypeScript

## Core contract
Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures. They are compile-time operators; they do not clone, validate or transform runtime objects.

## Worked example
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, ''email'' | ''displayName'' | ''active''>>;
type PublicAccount = Omit<Account, ''active''>;
type Flags = Record<''canRead'' | ''canWrite'', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```

## Why the example works
Pick selects the editable subset, Partial makes its selected properties optional, Omit removes a key from the public view, and Record requires both named boolean flags. The original Account type remains unchanged.

## Boundaries and failure modes
Partial is shallow and may be too permissive for patch APIs; distinguish omitted properties from explicit undefined/null. Utility types do not sanitize serialized data. Deep utility types can have surprising interactions with unions and index signatures.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html) — Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/utility-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='utility-types-and-type-level-programming' AND x.slug='utility-types-and-type-level-programming-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Utility Types', s.source_url='https://www.typescriptlang.org/docs/handbook/utility-types.html', s.source_section_hint='Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='utility-types-and-type-level-programming-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Utility types and type-level programming — TypeScript tutorial', x.content_markdown='# Practical lab: Utility types and type-level programming

## Measurable outcome
Explain and implement the core contract: Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures. They are compile-time operators; they do not clone, validate or transform runtime objects.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, ''email'' | ''displayName'' | ''active''>>;
type PublicAccount = Omit<Account, ''active''>;
type Flags = Record<''canRead'' | ''canWrite'', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Partial is shallow and may be too permissive for patch APIs; distinguish omitted properties from explicit undefined/null. Utility types do not sanitize serialized data. Deep utility types can have surprising interactions with unions and index signatures.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html) — Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/utility-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='utility-types-and-type-level-programming' AND x.slug='utility-types-and-type-level-programming-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Utility Types', s.source_url='https://www.typescriptlang.org/docs/handbook/utility-types.html', s.source_section_hint='Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='utility-types-and-type-level-programming-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Utility types and type-level programming — TypeScript interview', x.question_text='How do utility types improve API contracts, and why do they not perform runtime validation?',
    x.short_answer='Utility types derive new static types from existing ones. For example, Pick selects keys, Partial makes properties optional and Record defines a key-to-value mapping. They do not change runtime data or validate incoming payloads.',
    x.detailed_answer='Utility types reduce duplication but should express domain intent rather than merely compress syntax. A patch contract needs explicit semantics for omitted, undefined and null values. Use runtime validation and deliberate merge logic at the API boundary.

## Code to reason about
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, ''email'' | ''displayName'' | ''active''>>;
type PublicAccount = Omit<Account, ''active''>;
type Flags = Record<''canRead'' | ''canWrite'', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```

## Follow-up questions
1. What is the difference between Pick and Omit?
2. Is Partial recursive?
3. What does Record<K,V> express?
4. How do you distinguish omission from explicit null in a PATCH request?

## Practical scenario
Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html) — Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/utility-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, ''email'' | ''displayName'' | ''active''>>;
type PublicAccount = Omit<Account, ''active''>;
type Flags = Record<''canRead'' | ''canWrite'', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```',
    x.follow_up_questions='1. What is the difference between Pick and Omit?
2. Is Partial recursive?
3. What does Record<K,V> express?
4. How do you distinguish omission from explicit null in a PATCH request?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='utility-types-and-type-level-programming' AND x.slug='utility-types-and-type-level-programming-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Utility Types', s.source_url='https://www.typescriptlang.org/docs/handbook/utility-types.html', s.source_section_hint='Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='utility-types-and-type-level-programming-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='JavaScript interoperability and runtime validation — TypeScript reference', x.content_markdown='# JavaScript interoperability and runtime validation in TypeScript

## Core contract
TypeScript declarations describe expected values but are erased from emitted JavaScript. Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion. Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.

## Worked example
```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== ''object'' || input === null) throw new TypeError(''profile must be an object'');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== ''string'' || value.id.length === 0) throw new TypeError(''id is required'');
  if (typeof value.displayName !== ''string'') throw new TypeError(''displayName must be a string'');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse(''{"id":"p-1","displayName":"Ari"}'') as unknown);
console.log(parsed.id);
```

## Why the example works
The only assertion is to a dictionary of unknown values after confirming a non-null object. Every required property is then checked at runtime and a fresh Profile object is constructed, preventing unvalidated extra fields from silently becoming trusted domain state.

## Boundaries and failure modes
`typeof null` is object, arrays also satisfy object checks, and property accessors/proxies can have side effects. Add explicit array rejection where needed, bound string lengths, validate nested arrays and catch JSON.parse syntax errors. Static predicates can be dishonest if their implementation is incomplete.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — unknown; any; type assertions; type guards and static-only type semantics.
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — Runtime typeof, in, equality and user-defined type guards.
- [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse) — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='javascript-interoperability-and-runtime-validation' AND x.slug='javascript-interoperability-and-runtime-validation-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='unknown; any; type assertions; type guards and static-only type semantics', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='javascript-interoperability-and-runtime-validation-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='JavaScript interoperability and runtime validation — TypeScript tutorial', x.content_markdown='# Practical lab: JavaScript interoperability and runtime validation

## Measurable outcome
Explain and implement the core contract: TypeScript declarations describe expected values but are erased from emitted JavaScript. Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion. Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== ''object'' || input === null) throw new TypeError(''profile must be an object'');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== ''string'' || value.id.length === 0) throw new TypeError(''id is required'');
  if (typeof value.displayName !== ''string'') throw new TypeError(''displayName must be a string'');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse(''{"id":"p-1","displayName":"Ari"}'') as unknown);
console.log(parsed.id);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
`typeof null` is object, arrays also satisfy object checks, and property accessors/proxies can have side effects. Add explicit array rejection where needed, bound string lengths, validate nested arrays and catch JSON.parse syntax errors. Static predicates can be dishonest if their implementation is incomplete.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — unknown; any; type assertions; type guards and static-only type semantics.
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — Runtime typeof, in, equality and user-defined type guards.
- [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse) — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='javascript-interoperability-and-runtime-validation' AND x.slug='javascript-interoperability-and-runtime-validation-tutorial' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='unknown; any; type assertions; type guards and static-only type semantics', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='javascript-interoperability-and-runtime-validation-tutorial') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='JavaScript interoperability and runtime validation — TypeScript interview', x.question_text='Why can an interface or type assertion not validate JSON at runtime?',
    x.short_answer='TypeScript types are erased during compilation. JSON.parse and external JavaScript can produce values that violate declared interfaces. Runtime checks must establish the required properties before constructing a trusted domain value.',
    x.detailed_answer='A robust boundary accepts unknown, validates object/null/array distinctions and every required field, applies length/range constraints, and returns a new typed value or a controlled error. Runtime schema libraries can centralize this policy, but their schema and dependency versions also require testing.

## Code to reason about
```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== ''object'' || input === null) throw new TypeError(''profile must be an object'');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== ''string'' || value.id.length === 0) throw new TypeError(''id is required'');
  if (typeof value.displayName !== ''string'') throw new TypeError(''displayName must be a string'');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse(''{"id":"p-1","displayName":"Ari"}'') as unknown);
console.log(parsed.id);
```

## Follow-up questions
1. Why is JSON.parse unsafe as a typed boundary?
2. What is the difference between a type guard and a type assertion?
3. Why construct a fresh domain object?
4. How should nested arrays and size limits be validated?

## Practical scenario
Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — unknown; any; type assertions; type guards and static-only type semantics.
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — Runtime typeof, in, equality and user-defined type guards.
- [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse) — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== ''object'' || input === null) throw new TypeError(''profile must be an object'');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== ''string'' || value.id.length === 0) throw new TypeError(''id is required'');
  if (typeof value.displayName !== ''string'') throw new TypeError(''displayName must be a string'');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse(''{"id":"p-1","displayName":"Ari"}'') as unknown);
console.log(parsed.id);
```',
    x.follow_up_questions='1. Why is JSON.parse unsafe as a typed boundary?
2. What is the difference between a type guard and a type assertion?
3. Why construct a fresh domain object?
4. How should nested arrays and size limits be validated?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='typescript' AND t.slug='javascript-interoperability-and-runtime-validation' AND x.slug='javascript-interoperability-and-runtime-validation-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='Everyday Types', s.source_url='https://www.typescriptlang.org/docs/handbook/2/everyday-types.html', s.source_section_hint='unknown; any; type assertions; type guards and static-only type semantics', s.source_version='TypeScript 5.9.x / official handbook and MDN JSON reference', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='typescript') AND slug='javascript-interoperability-and-runtime-validation-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html';
