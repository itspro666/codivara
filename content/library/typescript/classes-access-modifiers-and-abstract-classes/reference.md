# Classes, access modifiers and abstract classes in TypeScript

## Core contract
Classes provide runtime constructors and prototype-based instance behavior. TypeScript adds static access modifiers, parameter properties, abstract members and implements checks. `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.

## Worked example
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

## Why the example works
The abstract class cannot be instantiated directly and requires subclasses to implement keyOf. The generic parameter preserves the stored value type. The private map is inaccessible through ordinary TypeScript-checked code outside the class.

## Boundaries and failure modes
TypeScript private is not equivalent to JavaScript #private runtime enforcement. Inheritance can create fragile base-class contracts. Abstract classes have runtime identity; interfaces do not. Prefer composition when subclassing adds coupling without a genuine substitutability relationship.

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
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html) — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/classes.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
