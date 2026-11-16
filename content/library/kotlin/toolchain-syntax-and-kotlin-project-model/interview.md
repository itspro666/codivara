# Toolchain, syntax and Kotlin project model — Kotlin interview preparation

## Core explanation
Kotlin code is compiled for a target platform through a compiler and build tool. The language version, API version, compiler plugin, JDK, JVM target and Gradle version are separate compatibility dimensions. Reproducible builds require pinned toolchains and dependency versions rather than relying on whatever is installed globally.

## Questions and answer expectations
### 1. What does the Gradle wrapper guarantee?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Distinguish Kotlin compiler version, language version, API version and JVM target.
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. Why configure a JDK toolchain?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. What belongs in source control for a reproducible build?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: source files and packages, `main`, compiler CLI, Gradle Kotlin DSL, wrapper, plugin and dependency versioning, language/API versions, JDK toolchains, JVM target, source sets and build lifecycle.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Create a minimal Kotlin/JVM project with a checked-in Gradle wrapper, pinned Kotlin plugin and JDK toolchain. Add a unit test and CI command that runs the wrapper without relying on a globally installed Gradle. Record exact version outputs.

A complete solution should explicitly address: clean checkout without local Gradle; wrong JDK installed; compiler/plugin incompatibility; wrapper distribution unavailable; test task not discovered; language version differs from API version; reproducible dependency resolution; build from a path containing spaces.

## Evaluation rubric
- Explain that the Gradle wrapper pins the Gradle distribution, not every JDK, plugin, dependency or remote build input.
- Distinguish compiler version, language/API version and JVM bytecode target; explain the compatibility risks of changing each independently.
- Explain how a declared JDK toolchain selects the compiler/runtime toolchain and why developer-local defaults are not reproducible.
- Identify wrapper files, build scripts, version catalogs and lock/configuration inputs that should be reviewed and committed for reproducible builds.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Using `gradle` instead of the wrapper in CI
- pinning the compiler but not plugins/dependencies
- assuming JVM target equals the JDK used to run Gradle
- treating Kotlin language version and API version as synonyms
- committing generated build output
- failing to record toolchain provenance.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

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
