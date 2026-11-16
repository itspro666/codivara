# Unions, intersections and narrowing — TypeScript interview guide

## Core question
How do discriminated unions and the never type support exhaustive handling?

## Short answer
A discriminated union shares a literal property whose value identifies each variant. Control-flow analysis narrows the current branch. Assigning the remaining value to never makes missing variants a compile-time error.

## Detailed answer
Unions represent values satisfying at least one member type; intersections require satisfying all constituent types. Narrowing can use typeof, instanceof, in, equality checks, user-defined predicates and discriminants. Exhaustiveness is a maintainability technique, not runtime schema validation.

## Code to reason about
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

## Follow-up questions
1. What is a discriminant?
2. When can intersection properties conflict?
3. What does never represent?
4. Does a user-defined type predicate validate data automatically?

## Practical scenario
Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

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
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
