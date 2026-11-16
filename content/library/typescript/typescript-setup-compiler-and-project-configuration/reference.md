# TypeScript setup, compiler and project configuration in TypeScript

## Core contract
The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior. A tsconfig file is a reproducibility contract. `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.

## Worked example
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

## Why the example works
The target controls emitted syntax, module settings define the module contract, strict enables a family of stronger checks, and noEmitOnError prevents output when diagnostics exist. The command explicitly selects the project configuration.

## Boundaries and failure modes
Compiler defaults change across versions; pin TypeScript and runtime versions. `lib` controls ambient platform declarations, not polyfills. `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision. Build tools may override or bypass tsc.

## Common mistakes
- Confusing compile-time types with runtime validation.
- Ignoring compiler options and the exact runtime/module host.
- Using assertions to silence a diagnostic without proving the invariant.

## Engineering checklist
- Pin TypeScript and runtime versions; preserve tsconfig and lockfile.
- Test valid, boundary and invalid values at external boundaries.
- Keep compiler, bundler, module loader and runtime responsibilities distinct.
- Capture exact code hashes and trusted-runner evidence before publication.

## Review prompts
- Which facts are static and which execute at runtime?
- Which compiler setting changes this result?
- What malformed input or compatibility boundary is not covered?

## Source sections checked
- [TSConfig Reference](https://www.typescriptlang.org/tsconfig/) — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/tsconfig/
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
