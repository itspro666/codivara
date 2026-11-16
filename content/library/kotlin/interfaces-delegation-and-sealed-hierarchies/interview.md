# Interfaces, delegation and sealed hierarchies — Kotlin interview preparation

## Core explanation
Interfaces describe capabilities without requiring a shared class hierarchy. Kotlin delegation forwards an interface implementation to another object and can reduce boilerplate, but it does not automatically define lifecycle or thread-safety policy. Sealed classes and interfaces constrain direct subtype declarations and enable exhaustive `when` handling for closed result models.

## Questions and answer expectations
### 1. When should a result be modeled as a sealed hierarchy?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. What does interface delegation generate conceptually?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. How does exhaustiveness improve maintenance?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. What compatibility concerns arise when adding a sealed subtype?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Design a sealed `PaymentState` model for pending, authorized, declined and reversed states. Add a pure renderer and transition function. Use an interface to isolate a payment gateway and delegation to add metrics without duplicating the underlying implementation.

A complete solution should explicitly address: every sealed subtype; invalid transition; new subtype added and all `when` sites recompiled; delegate throws; delegate returns null; metrics wrapper records exactly once; recursive delegation or accidental self-delegation; Java caller sees intended interface methods.

## Evaluation rubric
- Choose a sealed hierarchy for a closed set of domain outcomes and explain how exhaustive when expressions expose missing cases.
- Explain delegation as forwarding interface implementation to a delegate object and identify the generated/overridden behavior.
- Show how exhaustive handling turns a newly added subtype into a compile-time review point for consumers in scope.
- Discuss source and binary compatibility when a sealed subtype is added, including module/package and consumer recompilation concerns.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Using a sealed hierarchy for values that should be open to third-party extension
- relying on package/module restrictions without checking the targeted Kotlin version
- assuming delegation intercepts every method or changes delegate internals
- adding a subtype without updating serialization
- treating an interface default method as identical across JVM bytecode modes.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Interfaces](https://kotlinlang.org/docs/interfaces.html) — Mapped topic scope: Interface contracts and implementations.
- [Kotlin — Delegation](https://kotlinlang.org/docs/delegation.html) — Mapped topic scope: Delegation by interface and class delegation.
- [Kotlin — Sealed classes and interfaces](https://kotlinlang.org/docs/sealed-classes.html) — Mapped topic scope: Closed hierarchies and exhaustive when expressions.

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
