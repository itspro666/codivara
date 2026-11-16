# Practical lab: Functions, object types and arrays

## Measurable outcome
Explain and implement the core contract: Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs. Object types are structural. Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type User = { id: string; displayName: string; tags?: readonly string[] };
type Formatter = (user: User, prefix?: string) => string;
const formatUser: Formatter = (user, prefix = 'user') => `${prefix}:${user.id}:${user.displayName}`;
const tags: readonly string[] = ['typescript', 'api'];
const user: User = { id: 'u-7', displayName: 'Ari', tags };
console.log(formatUser(user));
// @ts-expect-error readonly array cannot be mutated through this reference
tags.push('unsafe');
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Optional is not the same as nullable. Readonly is shallow and compile-time only. JavaScript callers can violate declarations, and array/object aliasing means another mutable reference may still change the same runtime object.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add an optional email, a nullable middle name and a readonly collection. Test omitted, undefined and null separately under strictNullChecks; document whether the API copies or merely views the array.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html) — Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks.
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html) — Property modifiers; optional properties; readonly properties; excess property checks; index signatures.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/functions.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
