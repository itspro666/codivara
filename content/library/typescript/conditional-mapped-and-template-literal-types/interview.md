# Conditional, mapped and template literal types — TypeScript interview guide

## Core question
What does distributive conditional typing mean, and how do mapped types transform object properties?

## Short answer
A conditional type distributes over a union when its checked type is a naked type parameter. A mapped type iterates over keys such as keyof T and computes a property type for each key.

## Detailed answer
Conditional types use assignability to choose a branch and can infer components with infer. Mapped types can add/remove readonly or optional modifiers. Template literal types form unions of string patterns. These operations are erased and should not be mistaken for runtime transformations.

## Code to reason about
```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<'save'>; // 'onSave'
const draft: Draft = { title: 'notes' };
const event: SaveEvent = 'onSave';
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
