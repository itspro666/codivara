# TypeScript setup, compiler and project configuration — TypeScript interview guide

## Core question
Why should a TypeScript project pin its compiler and invoke tsc with an explicit project?

## Short answer
Compiler version and tsconfig jointly determine diagnostics and emitted output. An explicit project invocation makes the selected configuration and source set clear; CI should use the lockfile-installed compiler rather than an unpinned global binary.

## Detailed answer
Target, module, moduleResolution, lib, strictness and emit settings control different parts of the build. A type checker does not automatically bundle, polyfill or execute code. Reproducibility requires a pinned toolchain, deterministic package install and recorded commands.

## Code to reason about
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

## Follow-up questions
1. Does target install missing runtime APIs?
2. What does lib control?
3. What is the difference between tsc -p and tsc file.ts?
4. When can skipLibCheck hide incompatibilities?

## Practical scenario
Create a clean project with a lockfile and exact TypeScript dev dependency. Compare project-mode compilation with a file-argument invocation; record compiler version, config discovery and output artifacts.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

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
