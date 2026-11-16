# Conditional, mapped and template literal types in TypeScript

## Core contract
Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns. These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.

## Worked example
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
