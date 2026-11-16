# Interfaces, delegation and sealed hierarchies — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Interfaces describe capabilities without requiring a shared class hierarchy. Kotlin delegation forwards an interface implementation to another object and can reduce boilerplate, but it does not automatically define lifecycle or thread-safety policy. Sealed classes and interfaces constrain direct subtype declarations and enable exhaustive `when` handling for closed result models.

The key design question for this topic is: **interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
interface PriceSource { fun priceCents(sku: String): Long? }
class CachedPriceSource(private val delegate: PriceSource) : PriceSource by delegate

sealed interface Lookup {
    data class Found(val cents: Long) : Lookup
    data object Missing : Lookup
    data class Failed(val reason: String) : Lookup
}

fun render(result: Lookup): String = when (result) {
    is Lookup.Found -> "${result.cents} cents"
    Lookup.Missing -> "not found"
    is Lookup.Failed -> "error: ${result.reason}"
}

fun main() { println(render(Lookup.Found(250))) }
```

## Build the exercise
Design a sealed `PaymentState` model for pending, authorized, declined and reversed states. Add a pure renderer and transition function. Use an interface to isolate a payment gateway and delegation to add metrics without duplicating the underlying implementation.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- every sealed subtype
- invalid transition
- new subtype added and all `when` sites recompiled
- delegate throws
- delegate returns null
- metrics wrapper records exactly once
- recursive delegation or accidental self-delegation
- Java caller sees intended interface methods

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Using a sealed hierarchy for values that should be open to third-party extension
- relying on package/module restrictions without checking the targeted Kotlin version
- assuming delegation intercepts every method or changes delegate internals
- adding a subtype without updating serialization
- treating an interface default method as identical across JVM bytecode modes.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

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
