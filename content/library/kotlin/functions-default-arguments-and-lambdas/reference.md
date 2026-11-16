# Functions, default arguments and lambdas — Kotlin reference

## Scope and engineering contract
Kotlin functions have explicit parameter and return types where needed, support named and default arguments, and can be passed as values through function types. Lambdas and anonymous functions capture lexical variables. Inline functions can affect allocation and non-local control flow, so their contracts deserve separate attention from ordinary function calls.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
fun <T> firstOrNull(items: Iterable<T>, accept: (T) -> Boolean): T? {
    for (item in items) if (accept(item)) return item
    return null
}

fun greeting(name: String, prefix: String = "Hello"): String =
    "$prefix, ${name.trim()}"

fun main() {
    val found = firstOrNull(listOf(2, 4, 7, 8)) { it % 2 != 0 }
    println(greeting("Kotlin", prefix = "Welcome"))
    println(found)
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Create a reusable filtering and transformation API over an `Iterable<T>`. Accept predicates and transforms as function values, make optional behavior explicit with named defaults, and demonstrate a closure that captures a counter without leaking mutable global state.

Required boundary probes: empty iterable; no predicate match; first and last match; lambda with multiple parameters; trailing-lambda syntax; named argument after defaults; vararg expansion; closure observes updated captured state; non-local return inside inline versus non-inline lambda. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Confusing a function type with a suspend function type
- assuming default arguments create Java overloads without `@JvmOverloads`
- overusing nested lambdas
- capturing mutable state in callbacks without synchronization
- assuming `inline` always improves performance
- using non-local returns without understanding inline constraints.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin functions](https://kotlinlang.org/docs/functions.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin lambdas and higher-order functions](https://kotlinlang.org/docs/lambdas.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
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
