# Collections, sequences and higher-order functions — Kotlin reference

## Scope and engineering contract
Kotlin collection interfaces distinguish read-only access from mutable operations, but read-only does not imply deep immutability or thread safety. Eager collection operators generally materialize intermediate results; sequences can defer work and reduce intermediate allocations but may add iterator/lambda overhead. Choose based on workload and measure.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
data class Sale(val sku: String, val cents: Long)

fun revenueBySku(sales: List<Sale>): Map<String, Long> =
    sales.asSequence()
        .filter { it.cents >= 0 }
        .groupBy { it.sku }
        .mapValues { (_, rows) -> rows.sumOf { it.cents } }

fun main() {
    val result = revenueBySku(listOf(Sale("A", 100), Sale("B", 80), Sale("A", 25)))
    println(result.toSortedMap())
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Process a stream of sales records: reject invalid rows, group by SKU, calculate totals, and return a deterministic sorted report. Implement an eager and a sequence-based variant, verify identical results, then benchmark representative data sizes before choosing.

Required boundary probes: empty input; duplicate keys; duplicate set elements; stable versus unspecified ordering; negative and zero amounts; overflow policy; sequence short-circuiting with `first`; side-effecting transform invocation counts; mutation through an alias; large input memory profile. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Assuming `List<T>` guarantees immutable backing storage
- converting to a sequence for every small pipeline
- putting side effects in lazy operators
- relying on map iteration order without a contract
- mutating a collection during iteration
- using `groupBy` when a streaming aggregate would bound memory better.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Kotlin — Scope functions](https://kotlinlang.org/docs/scope-functions.html) — let, run, with, apply and also..

## Source research
- [Kotlin collections overview](https://kotlinlang.org/docs/collections-overview.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin collection operations](https://kotlinlang.org/docs/collection-operations.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin sequences](https://kotlinlang.org/docs/sequences.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
