# Practical lab: Compiler options, build and project references

## Measurable outcome
Explain and implement the core contract: Project references split a codebase into dependency-aware TypeScript projects. Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata. `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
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

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
Project references do not replace package-manager dependency declarations or runtime bundling. Stale generated declarations can mislead consumers if build ordering is bypassed. Incremental metadata is a cache, not a source of truth; clean builds remain necessary in CI.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Create core and web projects, enable composite on the referenced project, add a type export, and build with --build. Remove generated outputs and rebuild to verify clean reproducibility.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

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
