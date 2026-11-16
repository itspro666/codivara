# Collections, sequences and higher-order functions — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin collection interfaces distinguish read-only access from mutable operations, but read-only does not imply deep immutability or thread safety. Eager collection operators generally materialize intermediate results; sequences can defer work and reduce intermediate allocations but may add iterator/lambda overhead. Choose based on workload and measure.

The key design question for this topic is: **List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Process a stream of sales records: reject invalid rows, group by SKU, calculate totals, and return a deterministic sorted report. Implement an eager and a sequence-based variant, verify identical results, then benchmark representative data sizes before choosing.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- empty input
- duplicate keys
- duplicate set elements
- stable versus unspecified ordering
- negative and zero amounts
- overflow policy
- sequence short-circuiting with `first`
- side-effecting transform invocation counts
- mutation through an alias
- large input memory profile

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Assuming `List<T>` guarantees immutable backing storage
- converting to a sequence for every small pipeline
- putting side effects in lazy operators
- relying on map iteration order without a contract
- mutating a collection during iteration
- using `groupBy` when a streaming aggregate would bound memory better.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Collections overview](https://kotlinlang.org/docs/collections-overview.html) — Mapped topic scope: Collection interfaces and read-only/mutable behavior.
- [Kotlin — Sequences](https://kotlinlang.org/docs/sequences.html) — Mapped topic scope: Lazy sequence operations and evaluation.
- [Kotlin — Scope functions](https://kotlinlang.org/docs/scope-functions.html) — Mapped topic scope: let, run, with, apply and also.
- [Kotlin collection operations](https://kotlinlang.org/docs/collection-operations.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
