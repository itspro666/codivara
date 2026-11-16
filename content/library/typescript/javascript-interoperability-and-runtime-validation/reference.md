# JavaScript interoperability and runtime validation in TypeScript

## Core contract
TypeScript declarations describe expected values but are erased from emitted JavaScript. Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion. Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.

## Worked example
```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== 'object' || input === null) throw new TypeError('profile must be an object');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== 'string' || value.id.length === 0) throw new TypeError('id is required');
  if (typeof value.displayName !== 'string') throw new TypeError('displayName must be a string');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse('{"id":"p-1","displayName":"Ari"}') as unknown);
console.log(parsed.id);
```

## Why the example works
The only assertion is to a dictionary of unknown values after confirming a non-null object. Every required property is then checked at runtime and a fresh Profile object is constructed, preventing unvalidated extra fields from silently becoming trusted domain state.

## Boundaries and failure modes
`typeof null` is object, arrays also satisfy object checks, and property accessors/proxies can have side effects. Add explicit array rejection where needed, bound string lengths, validate nested arrays and catch JSON.parse syntax errors. Static predicates can be dishonest if their implementation is incomplete.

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
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — unknown; any; type assertions; type guards and static-only type semantics.
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — Runtime typeof, in, equality and user-defined type guards.
- [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse) — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation.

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
