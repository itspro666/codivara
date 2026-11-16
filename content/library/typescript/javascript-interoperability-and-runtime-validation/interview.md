# JavaScript interoperability and runtime validation — TypeScript interview guide

## Core question
Why can an interface or type assertion not validate JSON at runtime?

## Short answer
TypeScript types are erased during compilation. JSON.parse and external JavaScript can produce values that violate declared interfaces. Runtime checks must establish the required properties before constructing a trusted domain value.

## Detailed answer
A robust boundary accepts unknown, validates object/null/array distinctions and every required field, applies length/range constraints, and returns a new typed value or a controlled error. Runtime schema libraries can centralize this policy, but their schema and dependency versions also require testing.

## Code to reason about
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

## Follow-up questions
1. Why is JSON.parse unsafe as a typed boundary?
2. What is the difference between a type guard and a type assertion?
3. Why construct a fresh domain object?
4. How should nested arrays and size limits be validated?

## Practical scenario
Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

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
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
