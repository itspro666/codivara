# Unions, intersections and narrowing in TypeScript

## Core contract
Union types express alternatives; code must narrow before using members that are not common to every alternative. Discriminated unions use a shared literal property to make control flow exhaustive. Intersections combine requirements, but conflicting property types can produce unusable types.

## Worked example
```typescript
type Result<T> = { kind: 'ok'; value: T } | { kind: 'error'; message: string };
function unwrap<T>(result: Result<T>): T {
  switch (result.kind) {
    case 'ok': return result.value;
    case 'error': throw new Error(result.message);
    default: { const exhaustive: never = result; return exhaustive; }
  }
}
console.log(unwrap({ kind: 'ok', value: 42 }));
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
