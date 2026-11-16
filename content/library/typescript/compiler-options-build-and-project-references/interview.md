# Compiler options, build and project references — TypeScript interview guide

## Core question
How do project references and tsc --build help scale a TypeScript monorepo?

## Short answer
Project references define dependencies between TypeScript projects. Build mode processes the graph in dependency order and can reuse incremental outputs, while composite projects produce the metadata and declarations required for reliable references.

## Detailed answer
Use references to establish explicit compile-time boundaries and reduce whole-repository rebuilds. Keep package/runtime dependencies explicit, ensure declaration outputs correspond to current source, and validate both clean and incremental builds. A successful referenced build does not deploy or bundle the application.

## Code to reason about
```typescript
// tsconfig.json at solution root
{
  "files": [],
  "references": [{ "path": "./packages/core" }, { "path": "./apps/web" }]
}
// packages/core/tsconfig.json should enable composite and define its outputs.
// apps/web/tsconfig.json references ../packages/core.
// Build the graph: npx tsc --build --verbose
```

## Follow-up questions
1. What does composite enable?
2. Why do consumers use declaration outputs?
3. What is the role of tsbuildinfo?
4. Why run a clean CI build as well as incremental builds?

## Practical scenario
Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.

## Evaluation rubric
A strong answer accurately explains the TypeScript rule, distinguishes static checking from runtime behavior, identifies at least one boundary/failure case, and proposes a reproducible test using a pinned compiler and host. Penalize claims that assertions or interfaces validate external data.

## Source sections checked
- [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) — References; composite; declaration outputs; build mode; incremental build; clean builds.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/project-references.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
