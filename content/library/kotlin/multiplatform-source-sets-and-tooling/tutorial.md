# Multiplatform source sets and tooling — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin Multiplatform shares code through source sets that participate in one or more target compilations. `commonMain` must use APIs available to every configured target; platform-specific APIs belong in target source sets. `expect`/`actual` declarations can bridge platform differences, but they add compilation and API consistency constraints.

The key design question for this topic is: **Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
// commonMain/kotlin/PlatformInfo.kt
expect fun platformName(): String

fun greeting(): String = "Hello from ${platformName()}"

// jvmMain/kotlin/PlatformInfo.jvm.kt
actual fun platformName(): String = "JVM"

// jsMain/kotlin/PlatformInfo.js.kt
actual fun platformName(): String = "JS"
```

## Build the exercise
Extract a pure domain module into `commonMain`, keep filesystem access in platform-specific source sets, and provide `expect`/`actual` only for a genuinely platform-dependent capability. Configure at least JVM plus one additional target in a reproducible build and test each target that the environment supports.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- common code imports JVM-only class
- target lacks dependency
- actual declaration missing
- signature mismatch between expect and actual
- target not installed
- shared test assumes filesystem behavior
- platform-specific serialization difference
- dependency supports only one target

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Putting platform APIs in common code
- assuming every library supports every target
- adding targets without CI coverage
- using expect/actual for code that can be injected through an interface
- assuming source-set hierarchy is arbitrary
- confusing shared source with identical runtime behavior.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Multiplatform overview](https://kotlinlang.org/docs/multiplatform.html) — Mapped topic scope: Targets, source sets and multiplatform project structure.
- [Kotlin — Multiplatform project structure](https://kotlinlang.org/docs/multiplatform-discover-project.html) — Mapped topic scope: Kotlin Multiplatform project and source-set structure.
- [Kotlin Multiplatform project structure](https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin Multiplatform DSL](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin Multiplatform setup](https://kotlinlang.org/docs/multiplatform/multiplatform-setup.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

These links and section labels are carried forward from the existing Kotlin topic source map or the record's prior official reading list. They improve navigation and traceability; they do not establish that every statement in this record has been checked against the cited text. Independent claim-to-source, edition/platform and editorial review remain pending.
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
