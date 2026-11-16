# Classes, objects, data classes and inheritance — Kotlin reference

## Scope and engineering contract
Kotlin classes define state and behavior through primary/secondary constructors, properties and member functions. Inheritance is opt-in (`open`), while interfaces support contracts and default implementations. Data classes generate value-oriented methods from primary-constructor properties; `copy` is shallow and does not make referenced mutable objects immutable.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
data class LineItem(val sku: String, val quantity: Int, val unitPriceCents: Long) {
    init {
        require(sku.isNotBlank())
        require(quantity > 0)
        require(unitPriceCents >= 0)
    }
    val totalCents: Long get() = quantity.toLong() * unitPriceCents
}

open class Notification(val destination: String) {
    open fun deliver(): String = "queued:$destination"
}
class EmailNotification(destination: String) : Notification(destination) {
    override fun deliver(): String = "email:$destination"
}

fun main() {
    val item = LineItem("SKU-7", 3, 125L)
    println(item.copy(quantity = 4).totalCents)
    println(EmailNotification("ops@example.test").deliver())
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Model a small order domain with immutable `LineItem` values and a notification abstraction. Enforce invariants at construction, expose calculated totals, use polymorphism for delivery strategies, and document which objects own mutable state.

Required boundary probes: blank identifier; zero and negative quantity; zero price; multiplication overflow; equality for equivalent data instances; copy with changed field; shallow copy with a mutable nested reference; overriding dispatch through base type; object singleton initialization. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Expecting classes to be inheritable without `open`
- putting derived state into constructor properties unnecessarily
- assuming `copy` performs a deep copy
- weakening invariants through public mutable properties
- confusing companion objects with Java static fields
- calling overridable members from constructors.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin classes](https://kotlinlang.org/docs/classes.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin inheritance](https://kotlinlang.org/docs/inheritance.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin data classes](https://kotlinlang.org/docs/data-classes.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin interfaces](https://kotlinlang.org/docs/interfaces.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
