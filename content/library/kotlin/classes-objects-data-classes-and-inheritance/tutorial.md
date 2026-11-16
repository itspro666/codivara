# Classes, objects, data classes and inheritance — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin classes define state and behavior through primary/secondary constructors, properties and member functions. Inheritance is opt-in (`open`), while interfaces support contracts and default implementations. Data classes generate value-oriented methods from primary-constructor properties; `copy` is shallow and does not make referenced mutable objects immutable.

The key design question for this topic is: **constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Model a small order domain with immutable `LineItem` values and a notification abstraction. Enforce invariants at construction, expose calculated totals, use polymorphism for delivery strategies, and document which objects own mutable state.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- blank identifier
- zero and negative quantity
- zero price
- multiplication overflow
- equality for equivalent data instances
- copy with changed field
- shallow copy with a mutable nested reference
- overriding dispatch through base type
- object singleton initialization

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Expecting classes to be inheritable without `open`
- putting derived state into constructor properties unnecessarily
- assuming `copy` performs a deep copy
- weakening invariants through public mutable properties
- confusing companion objects with Java static fields
- calling overridable members from constructors.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Classes](https://kotlinlang.org/docs/classes.html) — Mapped topic scope: Classes, constructors, properties, inheritance and data classes.
- [Kotlin — Inheritance](https://kotlinlang.org/docs/inheritance.html) — Mapped topic scope: Base classes, overriding and inheritance constraints.
- [Kotlin data classes](https://kotlinlang.org/docs/data-classes.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin interfaces](https://kotlinlang.org/docs/interfaces.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
