# Compiler options, build and project references in TypeScript

## Core contract
Project references split a codebase into dependency-aware TypeScript projects. Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata. `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.

## Worked example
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

## Why the example works
The root config describes a project graph rather than compiling every source file itself. The build mode follows references in dependency order and reports which projects need rebuilding.

## Boundaries and failure modes
Project references do not replace package-manager dependency declarations or runtime bundling. Stale generated declarations can mislead consumers if build ordering is bypassed. Incremental metadata is a cache, not a source of truth; clean builds remain necessary in CI.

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
- [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) — References; composite; declaration outputs; build mode; incremental build; clean builds.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/project-references.html
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
