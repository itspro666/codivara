# Functions, object types and arrays — TypeScript interview guide

## Core question
How do TypeScript function and object types model API contracts, and what does readonly guarantee?

## Short answer
Function types constrain accepted arguments and returned values; object types are structurally checked. `readonly` prevents writes through that typed reference during compilation, but it neither deep-freezes nor validates the runtime object.

## Detailed answer
Optional properties model possible absence, while union with null models an explicit null value. Function parameter variance and contextual typing affect assignability. Readonly is a static access restriction; use runtime copying/freezing when runtime immutability is required.

## Code to reason about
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

## Follow-up questions
1. What is the difference between `name?: string` and `name: string | undefined`?
2. Does readonly freeze an object?
3. How are rest parameters typed?
4. Why can aliasing defeat assumptions about readonly?

## Practical scenario
Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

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
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
