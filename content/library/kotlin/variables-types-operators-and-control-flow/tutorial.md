# Variables, types, operators and control flow — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin declarations distinguish reassignment from rebinding: `val` exposes a read-only reference while `var` permits assignment. Type inference does not remove static typing. Numeric conversions are explicit, Boolean conditions are not implicitly truthy, and `if`/`when`/loops are expressions or structured statements with defined result behavior.

The key design question for this topic is: **declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Build a score-reporting command-line program. Parse each raw token independently, reject malformed integers, distinguish a parse failure from an out-of-range score, classify valid scores, and calculate count/minimum/maximum without treating an empty input as a numeric zero.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- empty argument list
- whitespace-only token
- nonnumeric token
- Int.MIN_VALUE and Int.MAX_VALUE
- score -1, 0, 100, 101
- duplicate scores
- a range whose upper bound is inclusive versus exclusive
- a `when` branch whose order changes the result

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Assuming `val` makes an object deeply immutable
- expecting Java-style implicit numeric widening
- using `==` when referential identity `===` is intended
- assuming a `when` without `else` is exhaustive in every context
- using `until` as if its upper bound were included
- assuming a `for` loop can mutate the collection it traverses safely.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Types overview](https://kotlinlang.org/docs/types-overview.html) — Mapped topic scope: Basic types, numbers, booleans, characters, strings and arrays.
- [Kotlin — Control flow](https://kotlinlang.org/docs/control-flow.html) — Mapped topic scope: Conditions, loops and ranges.
- [Kotlin basic types](https://kotlinlang.org/docs/basic-types.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
