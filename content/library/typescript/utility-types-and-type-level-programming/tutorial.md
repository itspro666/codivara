# Practical lab: Utility types and type-level programming

## Measurable outcome
Explain and implement the core contract: Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures. They are compile-time operators; they do not clone, validate or transform runtime objects.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Account = { id: string; email: string; displayName?: string; active: boolean };
type AccountPatch = Partial<Pick<Account, 'email' | 'displayName' | 'active'>>;
type PublicAccount = Omit<Account, 'active'>;
type Flags = Record<'canRead' | 'canWrite', boolean>;
const patch: AccountPatch = { active: false };
const flags: Flags = { canRead: true, canWrite: false };
console.log(patch, flags);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Partial is shallow and may be too permissive for patch APIs; distinguish omitted properties from explicit undefined/null. Utility types do not sanitize serialized data. Deep utility types can have surprising interactions with unions and index signatures.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Design a PATCH DTO that distinguishes omitted fields from null-clearing semantics. Add compile-time tests for forbidden fields and runtime tests that implement the actual merge policy.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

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
