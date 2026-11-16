# Toolchain, syntax and Kotlin project model — Kotlin reference

## Scope and engineering contract
Kotlin code is compiled for a target platform through a compiler and build tool. The language version, API version, compiler plugin, JDK, JVM target and Gradle version are separate compatibility dimensions. Reproducible builds require pinned toolchains and dependency versions rather than relying on whatever is installed globally.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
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

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Create a minimal Kotlin/JVM project with a checked-in Gradle wrapper, pinned Kotlin plugin and JDK toolchain. Add a unit test and CI command that runs the wrapper without relying on a globally installed Gradle. Record exact version outputs.

Required boundary probes: clean checkout without local Gradle; wrong JDK installed; compiler/plugin incompatibility; wrapper distribution unavailable; test task not discovered; language version differs from API version; reproducible dependency resolution; build from a path containing spaces. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Using `gradle` instead of the wrapper in CI
- pinning the compiler but not plugins/dependencies
- assuming JVM target equals the JDK used to run Gradle
- treating Kotlin language version and API version as synonyms
- committing generated build output
- failing to record toolchain provenance.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Kotlin — Getting started](https://kotlinlang.org/docs/getting-started.html) — Installation and project entry points..
- [Kotlin — Basic syntax](https://kotlinlang.org/docs/basic-syntax.html) — Program structure, packages, main function and basic declarations..

## Source research
- [Kotlin Gradle configuration](https://kotlinlang.org/docs/gradle-configure-project.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin compiler options](https://kotlinlang.org/docs/compiler-reference.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Gradle wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
