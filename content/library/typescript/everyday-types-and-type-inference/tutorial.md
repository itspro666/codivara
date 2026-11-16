# Practical lab: Everyday types and type inference

## Measurable outcome
Explain and implement the core contract: Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values. TypeScript types are erased and do not change JavaScript runtime values. `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
const label = 'Codivara';
let count = 3;
const maybe: unknown = JSON.parse('{"active":true}');
if (typeof maybe === 'object' && maybe !== null && 'active' in maybe && typeof maybe.active === 'boolean') {
  console.log(label, count + 1, maybe.active);
}
// @ts-expect-error: a string is not assignable to number
count = 'four';
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Inference can widen mutable values; JSON.parse returns any in the standard library declaration, so assigning its result to unknown immediately restores a safe boundary. A type annotation cannot validate network data. Compiler flags such as strictNullChecks affect diagnostics and must be pinned.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create typed boundaries for a function accepting a numeric quantity. Compare inferred and explicit annotations, then parse malformed JSON and show why a static type alone is insufficient.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — The primitives; arrays; any; type annotations; inference; unknown; type assertions.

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
