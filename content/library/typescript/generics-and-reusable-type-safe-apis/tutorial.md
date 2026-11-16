# Practical lab: Generics and reusable type-safe APIs

## Measurable outcome
Explain and implement the core contract: Generics preserve relationships between input and output types instead of erasing them to any. Constraints state the minimum capabilities required; defaults and inference improve ergonomics. A generic should model a real relationship, not add parameters that callers cannot meaningfully determine.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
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

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Generic constraints do not validate runtime values. Inference can choose wider types than intended; readonly inputs avoid accidental mutation in the implementation but do not guarantee deep immutability. Avoid unsound casts to force a generic relationship.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Implement a typed `pluck` helper using keyof and indexed access. Add tests with two properties of different types and ensure an invalid key is rejected at compile time.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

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
