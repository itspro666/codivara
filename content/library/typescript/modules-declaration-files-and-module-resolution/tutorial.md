# Practical lab: Modules, declaration files and module resolution

## Measurable outcome
Explain and implement the core contract: An import/export makes a file a module under TypeScript module detection rules. Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions. Declaration files describe types for JavaScript modules; they do not implement runtime code.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
// math.ts
export function multiply(a: number, b: number): number { return a * b; }

// app.ts
import { multiply } from './math.js';
const total: number = multiply(6, 7);
console.log(total);

// In NodeNext projects, the package type, emitted extension and Node's
// runtime resolver must agree; a .d.ts file alone cannot create a module.
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Editor resolution success does not guarantee Node/browser runtime resolution. CommonJS and ESM differ; package.json exports, type, conditions and file extensions matter. Ambient declarations can lie about runtime behavior if not kept in sync.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) — Module detection; imports and exports; module resolution; package exports and conditions.
- [Declaration Files](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html) — Declaration files; ambient modules; publishing declarations.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/modules.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
