# Interfaces, type aliases and structural typing in TypeScript

## Core contract
TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals. Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.

## Worked example
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: 'r-1', createdAt: new Date(), internalFlag: true };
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
