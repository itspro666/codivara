# Generics and reusable type-safe APIs in TypeScript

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
const account = { id: 'a-1', enabled: true };
const id = getByKey(account, 'id'); // string
const enabled = getByKey(account, 'enabled'); // boolean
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/generics.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
