# Utility types and type-level programming in TypeScript

## Core contract
Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures. They are compile-time operators; they do not clone, validate or transform runtime objects.

## Worked example
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, 'email' | 'displayName' | 'active'>>;
type PublicAccount = Omit<Account, 'active'>;
type Flags = Record<'canRead' | 'canWrite', boolean>;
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/utility-types.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
