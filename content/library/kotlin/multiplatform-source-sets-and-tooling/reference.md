# Multiplatform source sets and tooling — Kotlin reference

## Scope and engineering contract
Kotlin Multiplatform shares code through source sets that participate in one or more target compilations. `commonMain` must use APIs available to every configured target; platform-specific APIs belong in target source sets. `expect`/`actual` declarations can bridge platform differences, but they add compilation and API consistency constraints.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
// commonMain/kotlin/PlatformInfo.kt
expect fun platformName(): String

fun greeting(): String = "Hello from ${platformName()}"

// jvmMain/kotlin/PlatformInfo.jvm.kt
actual fun platformName(): String = "JVM"

// jsMain/kotlin/PlatformInfo.js.kt
actual fun platformName(): String = "JS"
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Extract a pure domain module into `commonMain`, keep filesystem access in platform-specific source sets, and provide `expect`/`actual` only for a genuinely platform-dependent capability. Configure at least JVM plus one additional target in a reproducible build and test each target that the environment supports.

Required boundary probes: common code imports JVM-only class; target lacks dependency; actual declaration missing; signature mismatch between expect and actual; target not installed; shared test assumes filesystem behavior; platform-specific serialization difference; dependency supports only one target. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Putting platform APIs in common code
- assuming every library supports every target
- adding targets without CI coverage
- using expect/actual for code that can be injected through an interface
- assuming source-set hierarchy is arbitrary
- confusing shared source with identical runtime behavior.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Kotlin — Multiplatform overview](https://kotlinlang.org/docs/multiplatform.html) — Targets, source sets and multiplatform project structure..
- [Kotlin — Multiplatform project structure](https://kotlinlang.org/docs/multiplatform-discover-project.html) — Kotlin Multiplatform project and source-set structure..

## Source research
- [Kotlin Multiplatform project structure](https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin Multiplatform DSL](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin Multiplatform setup](https://kotlinlang.org/docs/multiplatform/multiplatform-setup.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

These links are research locations, not evidence that every statement in this record has been independently verified. Exact claim-to-source mapping, version alignment, licensing and editorial approval remain open.

---
Status: DRAFT
Language: Kotlin
Version baseline: Kotlin 2.x; current official documentation portal reports Kotlin 2.4.21 (2026-10-08). Pin the exact compiler, Gradle plugin, JDK and target for each verification run.
Toolchain policy: Prefer the project Gradle wrapper and pinned Kotlin Gradle plugin; record platform target and JDK.
Primary source portal: https://kotlinlang.org/docs/reference/
Exact topic section: MAPPED_REVIEW_PENDING
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Source claim review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
