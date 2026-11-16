# Everyday types and type inference in TypeScript

## Core contract
Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values. TypeScript types are erased and do not change JavaScript runtime values. `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.

## Worked example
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
