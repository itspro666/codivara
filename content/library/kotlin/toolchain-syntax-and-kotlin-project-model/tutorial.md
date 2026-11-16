# Toolchain, syntax and Kotlin project model — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin code is compiled for a target platform through a compiler and build tool. The language version, API version, compiler plugin, JDK, JVM target and Gradle version are separate compatibility dimensions. Reproducible builds require pinned toolchains and dependency versions rather than relying on whatever is installed globally.

The key design question for this topic is: **source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
// build.gradle.kts (illustrative Kotlin/JVM configuration)
plugins {
    kotlin("jvm") version "2.4.21"
}

repositories { mavenCentral() }

kotlin {
    jvmToolchain(21)
    compilerOptions {
        // Set languageVersion/apiVersion explicitly when the project policy requires it.
    }
}

dependencies {
    testImplementation(kotlin("test"))
}
```

## Build the exercise
Create a minimal Kotlin/JVM project with a checked-in Gradle wrapper, pinned Kotlin plugin and JDK toolchain. Add a unit test and CI command that runs the wrapper without relying on a globally installed Gradle. Record exact version outputs.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- clean checkout without local Gradle
- wrong JDK installed
- compiler/plugin incompatibility
- wrapper distribution unavailable
- test task not discovered
- language version differs from API version
- reproducible dependency resolution
- build from a path containing spaces

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Using `gradle` instead of the wrapper in CI
- pinning the compiler but not plugins/dependencies
- assuming JVM target equals the JDK used to run Gradle
- treating Kotlin language version and API version as synonyms
- committing generated build output
- failing to record toolchain provenance.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Getting started](https://kotlinlang.org/docs/getting-started.html) — Mapped topic scope: Installation and project entry points.
- [Kotlin — Basic syntax](https://kotlinlang.org/docs/basic-syntax.html) — Mapped topic scope: Program structure, packages, main function and basic declarations.
- [Kotlin Gradle configuration](https://kotlinlang.org/docs/gradle-configure-project.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin compiler options](https://kotlinlang.org/docs/compiler-reference.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Gradle wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
