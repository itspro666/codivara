# Everyday types and type inference — TypeScript interview guide

## Core question
What does TypeScript infer, and why should untrusted input be treated as unknown?

## Short answer
The compiler infers types from initializers and usage; explicit annotations are useful at stable API boundaries. `unknown` accepts arbitrary values but blocks unsafe operations until code narrows it. Types are erased, so runtime input still needs validation.

## Detailed answer
Inference reduces annotation noise but is affected by widening, contextual typing and compiler options. `any` opts out of checking and can spread unsafety; `unknown` forces the program to establish facts. A type assertion changes the compiler view only and performs no runtime check.

## Code to reason about
```typescript
const label = 'Codivara';
let count = 3;
const maybe: unknown = JSON.parse('{"active":true}');
if (typeof maybe === 'object' && maybe !== null && 'active' in maybe && typeof maybe.active === 'boolean') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = 'four';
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
