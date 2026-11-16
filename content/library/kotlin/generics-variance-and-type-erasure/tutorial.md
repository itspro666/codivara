# Generics, variance and type erasure — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin generics express reusable type relationships. Declaration-site variance (`out`/`in`) and use-site projections control safe substitutability, while bounds constrain admissible type arguments. On the JVM, generic arguments are generally erased at runtime; reified type parameters are available only in inline functions and do not restore arbitrary nested generic type information.

The key design question for this topic is: **generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
interface Source<out T> { fun next(): T? }
interface Sink<in T> { fun accept(value: T) }

fun <T : Comparable<T>> maxOrNull(values: Iterable<T>): T? =
    values.maxOrNull()

inline fun <reified T> Iterable<*>.firstInstanceOrNull(): T? =
    firstOrNull { it is T } as? T

fun main() {
    val names: List<String> = listOf("Ada", "Lin")
    val values: List<Any> = names
    println(values)
    println(maxOrNull(listOf(4, 9, 2)))
    println(listOf<Any>("x", 7).firstInstanceOrNull<String>())
}
```

## Build the exercise
Implement a producer/consumer API for immutable events. Make producers covariant and consumers contravariant only where the method positions permit it. Add a bounded generic maximum function and a reified runtime filter; explain why checking `List<String>` is not equivalent to checking `List<*>`.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- empty producer
- consumer of a supertype
- attempt to consume from `Source<out T>`
- attempt to produce from `Sink<in T>`
- star projection
- null generic value
- raw Java caller
- nested generic runtime check
- unchecked cast failure at element use

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Declaring `out` on a type that consumes T
- declaring `in` on a type that produces T
- assuming JVM generic arguments survive erasure
- believing reified checks inspect nested generic arguments
- suppressing unchecked-cast warnings without a proof
- using `Any` where a bounded type variable is required.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Generics](https://kotlinlang.org/docs/generics.html) — Mapped topic scope: Type parameters, variance, declaration-site/use-site projections and type erasure.
- [Kotlin — Java interoperability](https://kotlinlang.org/docs/java-interop.html) — Mapped topic scope: JVM interoperability context for generic declarations and runtime type behavior.
- [Kotlin type checks and casts](https://kotlinlang.org/docs/typecasts.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin inline functions](https://kotlinlang.org/docs/inline-functions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
