# Utility types and type-level programming — TypeScript interview guide

## Core question
How do utility types improve API contracts, and why do they not perform runtime validation?

## Short answer
Utility types derive new static types from existing ones. For example, Pick selects keys, Partial makes properties optional and Record defines a key-to-value mapping. They do not change runtime data or validate incoming payloads.

## Detailed answer
Utility types reduce duplication but should express domain intent rather than merely compress syntax. A patch contract needs explicit semantics for omitted, undefined and null values. Use runtime validation and deliberate merge logic at the API boundary.

## Code to reason about
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, 'email' | 'displayName' | 'active'>>;
type PublicAccount = Omit<Account, 'active'>;
type Flags = Record<'canRead' | 'canWrite', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```

## Follow-up questions
1. What is the difference between Pick and Omit?
2. Is Partial recursive?
3. What does Record<K,V> express?
4. How do you distinguish omission from explicit null in a PATCH request?

## Practical scenario
Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html) — Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/utility-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
