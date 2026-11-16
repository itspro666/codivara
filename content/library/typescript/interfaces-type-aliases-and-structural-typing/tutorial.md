# Practical lab: Interfaces, type aliases and structural typing

## Measurable outcome
Explain and implement the core contract: TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals. Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
interface Identified { id: string }
interface Audited extends Identified { createdAt: Date }
type ApiOutcome<T> = { ok: true; data: T } | { ok: false; reason: string };
const record = { id: 'r-1', createdAt: new Date(), internalFlag: true };
const audited: Audited = record;
const outcome: ApiOutcome<Audited> = { ok: true, data: audited };
console.log(outcome.ok, audited.id);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Excess-property checks are contextual checks, not exact-object or security guarantees. Declaration merging can unexpectedly augment public interfaces. Avoid treating compile-time shape compatibility as a sanitizer for untrusted JavaScript objects.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Compare interface extension with intersections; add an optional member and demonstrate a fresh-object excess-property diagnostic versus assignment through a variable.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Type aliases; interfaces; extending; intersection types; excess property checks.
- [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html) — Structural typing; compatibility; function parameter and return compatibility.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/objects.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
