# Multiplatform source sets and tooling — Kotlin interview preparation

## Core explanation
Kotlin Multiplatform shares code through source sets that participate in one or more target compilations. `commonMain` must use APIs available to every configured target; platform-specific APIs belong in target source sets. `expect`/`actual` declarations can bridge platform differences, but they add compilation and API consistency constraints.

## Questions and answer expectations
### 1. What is a Kotlin source set?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Why can `commonMain` not use JVM-only APIs?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. When is expect/actual appropriate?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. How should multiplatform support be tested and documented?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: Kotlin Multiplatform plugin, targets, compilations, source sets, common code, platform-specific code, `expect`/`actual`, hierarchy templates, shared dependencies and platform testing.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Extract a pure domain module into `commonMain`, keep filesystem access in platform-specific source sets, and provide `expect`/`actual` only for a genuinely platform-dependent capability. Configure at least JVM plus one additional target in a reproducible build and test each target that the environment supports.

A complete solution should explicitly address: common code imports JVM-only class; target lacks dependency; actual declaration missing; signature mismatch between expect and actual; target not installed; shared test assumes filesystem behavior; platform-specific serialization difference; dependency supports only one target.

## Evaluation rubric
- Define source sets and their dependency hierarchy; explain how common code is compiled for multiple targets.
- Identify why JVM-only APIs cannot compile in commonMain and how expect/actual or platform-specific source sets isolate the dependency.
- Choose expect/actual only for a genuine platform-specific implementation boundary and compare alternatives such as injected interfaces.
- List target-specific compile and runtime tests, toolchain versions and API availability evidence needed before claiming multiplatform support.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Putting platform APIs in common code
- assuming every library supports every target
- adding targets without CI coverage
- using expect/actual for code that can be injected through an interface
- assuming source-set hierarchy is arbitrary
- confusing shared source with identical runtime behavior.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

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
