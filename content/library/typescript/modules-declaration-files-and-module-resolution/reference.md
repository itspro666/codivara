# Modules, declaration files and module resolution in TypeScript

## Core contract
An import/export makes a file a module under TypeScript module detection rules. Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions. Declaration files describe types for JavaScript modules; they do not implement runtime code.

## Worked example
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

## Why the example works
The import specifier is resolved by the configured TypeScript module resolver and must remain valid for the target runtime after emission. The declaration of multiply is inferred from its implementation and exported to consumers.

## Boundaries and failure modes
Editor resolution success does not guarantee Node/browser runtime resolution. CommonJS and ESM differ; package.json exports, type, conditions and file extensions matter. Ambient declarations can lie about runtime behavior if not kept in sync.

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
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) — Module detection; imports and exports; module resolution; package exports and conditions.
- [Declaration Files](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html) — Declaration files; ambient modules; publishing declarations.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/modules.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
