# Practical lab: Unions, intersections and narrowing

## Measurable outcome
Explain and implement the core contract: Union types express alternatives; code must narrow before using members that are not common to every alternative. Discriminated unions use a shared literal property to make control flow exhaustive. Intersections combine requirements, but conflicting property types can produce unusable types.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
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

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Narrowing is control-flow-sensitive and can be invalidated by mutation or aliasing in complex code. `in` checks property presence, not its semantic validity. Intersection does not mean merge at runtime; it is a static requirement.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a `pending` variant, observe the exhaustive error, then handle it. Add an unknown external value and show the difference between a discriminant check and validating every required field.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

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
