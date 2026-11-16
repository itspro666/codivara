# Classes, access modifiers and abstract classes — TypeScript interview guide

## Core question
How do abstract classes, interfaces and private fields differ?

## Short answer
An abstract class is a runtime class that cannot be instantiated directly and can require subclass implementations. An interface is erased and describes a static contract. TypeScript private/protected restrict access in type checking; ECMAScript #private provides runtime field privacy.

## Detailed answer
Class inheritance combines runtime prototype behavior with static checking. Abstract members define required subclass behavior. TypeScript access modifiers do not automatically become runtime security controls; emitted output and target settings affect downlevel representation.

## Code to reason about
```typescript
abstract class Repository<T> {
  protected abstract keyOf(value: T): string;
  private readonly values = new Map<string, T>();
  save(value: T): void { this.values.set(this.keyOf(value), value); }
  find(key: string): T | undefined { return this.values.get(key); }
}
type Product = { id: string; name: string };
class ProductRepository extends Repository<Product> {
  protected keyOf(product: Product): string { return product.id; }
}
const repo = new ProductRepository(); repo.save({ id: 'p-1', name: 'Pen' });
console.log(repo.find('p-1')?.name);
```

## Follow-up questions
1. Can an interface contain runtime implementation?
2. What does implements check?
3. How does #private differ from private?
4. When is composition preferable to inheritance?

## Practical scenario
Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html) — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/classes.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
