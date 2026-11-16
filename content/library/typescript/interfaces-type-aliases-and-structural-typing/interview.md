# Interfaces, type aliases and structural typing — TypeScript interview guide

## Core question
What is structural typing, and when might an interface be preferable to a type alias?

## Short answer
Structural typing checks required members rather than nominal declaration identity. Interfaces are convenient for object contracts, extension and declaration merging; aliases can express unions, tuples and other type expressions.

## Detailed answer
Compatibility depends on member types and function variance rules, not merely property names. Excess-property checks catch likely mistakes on fresh literals but do not make object types exact. Module augmentation and declaration merging should be intentional and documented.

## Code to reason about
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: 'r-1', createdAt: new Date(), internalFlag: true };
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
