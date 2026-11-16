# Modules, declaration files and module resolution — TypeScript interview guide

## Core question
What role do declaration files and moduleResolution play, and why is type resolution not runtime loading?

## Short answer
Declaration files provide compile-time descriptions of module exports. moduleResolution determines how TypeScript finds source or declaration files, while the runtime independently resolves and loads emitted JavaScript according to its module system and package configuration.

## Detailed answer
Module kind and module resolution are related but distinct compiler settings. NodeNext models Node ESM/CommonJS rules using package metadata and extensions. Bundler resolution models bundler-oriented behavior. A declaration file contributes types only; it does not provide executable implementation.

## Code to reason about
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

## Follow-up questions
1. What is the difference between .ts and .d.ts?
2. How does package.json type affect Node?
3. Why can a compile succeed but runtime import fail?
4. When should moduleResolution be Bundler?

## Practical scenario
Build a two-module project using NodeNext. Inspect emitted imports, package.json type and file extensions. Then deliberately mismatch one runtime path and record the actual resolution failure.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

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
