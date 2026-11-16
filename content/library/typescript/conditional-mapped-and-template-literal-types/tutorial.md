# Practical lab: Conditional, mapped and template literal types

## Measurable outcome
Explain and implement the core contract: Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns. These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Element<T> = T extends readonly (infer U)[] ? U : T;
type Optional<T> = { [K in keyof T]?: T[K] };
type EventName<T extends string> = `on${Capitalize<T>}`;
type Item = Element<readonly { id: string }[]>;
type Draft = Optional<{ id: string; title: string }>;
type SaveEvent = EventName<'save'>; // 'onSave'
const draft: Draft = { title: 'notes' };
const event: SaveEvent = 'onSave';
console.log(draft, event);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Conditional types distribute over unions when the checked type parameter is naked on the left of extends. Wrapping both sides in tuples suppresses distribution. Recursive and cross-product template types can increase compiler work substantially.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add a union input and inspect distributive behavior. Then use `[T] extends [U]` to make the check non-distributive. Keep generated public types readable with named helper aliases.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html) — Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
