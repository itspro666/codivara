# Practical lab: TypeScript setup, compiler and project configuration

## Measurable outcome
Explain and implement the core contract: The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior. A tsconfig file is a reproducibility contract. `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
// tsconfig.json
{
  "compilerOptions": {
    "target": "ES2022", "module": "NodeNext",
    "moduleResolution": "NodeNext", "strict": true,
    "noEmitOnError": true, "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
// Reproducible project check: npx tsc --project tsconfig.json --noEmit
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Compiler defaults change across versions; pin TypeScript and runtime versions. `lib` controls ambient platform declarations, not polyfills. `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision. Build tools may override or bypass tsc.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [TSConfig Reference](https://www.typescriptlang.org/tsconfig/) — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/tsconfig/
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
