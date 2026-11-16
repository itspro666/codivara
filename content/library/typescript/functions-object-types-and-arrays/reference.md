# Functions, object types and arrays in TypeScript

## Core contract
Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs. Object types are structural. Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.

## Worked example
```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = 'user') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = ['typescript', 'api'];
const user: User = { id: 'u-7', displayName: 'Ari', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push('unsafe');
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
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/functions.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
