# Generics and reusable type-safe APIs — TypeScript interview guide

## Core question
How do generic constraints and keyof preserve relationships in reusable APIs?

## Short answer
Generics parameterize a type relationship. `K extends keyof T` limits K to valid keys, and `T[K]` returns the property type associated with that key.

## Detailed answer
Inference derives type arguments from call-site evidence; constraints restrict the legal set but do not necessarily determine one exact subtype. Generic APIs should preserve correlations between arguments and results. Runtime checks remain separate for external data.

## Code to reason about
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

## Follow-up questions
1. What is the purpose of extends in a generic parameter?
2. How does T[K] work?
3. When would a generic default help?
4. Why is any usually weaker than a generic?

## Practical scenario
Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) — Generic functions; inference; constraints; keyof; generic parameter defaults.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/generics.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
