# Variables, types, operators and control flow — Kotlin reference

## Scope and engineering contract
Kotlin declarations distinguish reassignment from rebinding: `val` exposes a read-only reference while `var` permits assignment. Type inference does not remove static typing. Numeric conversions are explicit, Boolean conditions are not implicitly truthy, and `if`/`when`/loops are expressions or structured statements with defined result behavior.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
fun classify(score: Int): String = when {
    score !in 0..100 -> "invalid"
    score >= 90 -> "excellent"
    score >= 60 -> "pass"
    else -> "retry"
}

fun main() {
    val scores = listOf(95, 72, 41, 120)
    for (score in scores) println("$score: ${classify(score)}")
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Build a score-reporting command-line program. Parse each raw token independently, reject malformed integers, distinguish a parse failure from an out-of-range score, classify valid scores, and calculate count/minimum/maximum without treating an empty input as a numeric zero.

Required boundary probes: empty argument list; whitespace-only token; nonnumeric token; Int.MIN_VALUE and Int.MAX_VALUE; score -1, 0, 100, 101; duplicate scores; a range whose upper bound is inclusive versus exclusive; a `when` branch whose order changes the result. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Assuming `val` makes an object deeply immutable
- expecting Java-style implicit numeric widening
- using `==` when referential identity `===` is intended
- assuming a `when` without `else` is exhaustive in every context
- using `until` as if its upper bound were included
- assuming a `for` loop can mutate the collection it traverses safely.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Kotlin — Types overview](https://kotlinlang.org/docs/types-overview.html) — Basic types, numbers, booleans, characters, strings and arrays..

## Source research
- [Kotlin basic types](https://kotlinlang.org/docs/basic-types.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin control flow](https://kotlinlang.org/docs/control-flow.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
