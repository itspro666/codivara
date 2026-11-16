# Interfaces, delegation and sealed hierarchies — Kotlin reference

## Scope and engineering contract
Interfaces describe capabilities without requiring a shared class hierarchy. Kotlin delegation forwards an interface implementation to another object and can reduce boilerplate, but it does not automatically define lifecycle or thread-safety policy. Sealed classes and interfaces constrain direct subtype declarations and enable exhaustive `when` handling for closed result models.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
interface contracts, default members, delegation by `by`, delegated properties, sealed class/interface restrictions, exhaustive `when`, object/data subclasses and API evolution. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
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

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Design a sealed `PaymentState` model for pending, authorized, declined and reversed states. Add a pure renderer and transition function. Use an interface to isolate a payment gateway and delegation to add metrics without duplicating the underlying implementation.

Required boundary probes: every sealed subtype; invalid transition; new subtype added and all `when` sites recompiled; delegate throws; delegate returns null; metrics wrapper records exactly once; recursive delegation or accidental self-delegation; Java caller sees intended interface methods. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Using a sealed hierarchy for values that should be open to third-party extension
- relying on package/module restrictions without checking the targeted Kotlin version
- assuming delegation intercepts every method or changes delegate internals
- adding a subtype without updating serialization
- treating an interface default method as identical across JVM bytecode modes.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin interfaces](https://kotlinlang.org/docs/interfaces.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin sealed classes and interfaces](https://kotlinlang.org/docs/sealed-classes.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin delegation](https://kotlinlang.org/docs/delegation.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
