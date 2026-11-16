# Generics, variance and type erasure — Kotlin reference

## Scope and engineering contract
Kotlin generics express reusable type relationships. Declaration-site variance (`out`/`in`) and use-site projections control safe substitutability, while bounds constrain admissible type arguments. On the JVM, generic arguments are generally erased at runtime; reified type parameters are available only in inline functions and do not restore arbitrary nested generic type information.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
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

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Implement a producer/consumer API for immutable events. Make producers covariant and consumers contravariant only where the method positions permit it. Add a bounded generic maximum function and a reified runtime filter; explain why checking `List<String>` is not equivalent to checking `List<*>`.

Required boundary probes: empty producer; consumer of a supertype; attempt to consume from `Source<out T>`; attempt to produce from `Sink<in T>`; star projection; null generic value; raw Java caller; nested generic runtime check; unchecked cast failure at element use. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Declaring `out` on a type that consumes T
- declaring `in` on a type that produces T
- assuming JVM generic arguments survive erasure
- believing reified checks inspect nested generic arguments
- suppressing unchecked-cast warnings without a proof
- using `Any` where a bounded type variable is required.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Kotlin — Java interoperability](https://kotlinlang.org/docs/java-interop.html) — JVM interoperability context for generic declarations and runtime type behavior..

## Source research
- [Kotlin generics](https://kotlinlang.org/docs/generics.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin type checks and casts](https://kotlinlang.org/docs/typecasts.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin inline functions](https://kotlinlang.org/docs/inline-functions.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
