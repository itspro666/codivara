# Practical lab: Classes, access modifiers and abstract classes

## Measurable outcome
Explain and implement the core contract: Classes provide runtime constructors and prototype-based instance behavior. TypeScript adds static access modifiers, parameter properties, abstract members and implements checks. `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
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

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
TypeScript private is not equivalent to JavaScript #private runtime enforcement. Inheritance can create fragile base-class contracts. Abstract classes have runtime identity; interfaces do not. Prefer composition when subclassing adds coupling without a genuine substitutability relationship.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a second repository specialization and test the compile-time boundary for private/protected members. Compare a TypeScript private field with a #private field in emitted JavaScript.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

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
