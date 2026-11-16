# Functions, default arguments and lambdas — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin functions have explicit parameter and return types where needed, support named and default arguments, and can be passed as values through function types. Lambdas and anonymous functions capture lexical variables. Inline functions can affect allocation and non-local control flow, so their contracts deserve separate attention from ordinary function calls.

The key design question for this topic is: **function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Create a reusable filtering and transformation API over an `Iterable<T>`. Accept predicates and transforms as function values, make optional behavior explicit with named defaults, and demonstrate a closure that captures a counter without leaking mutable global state.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- empty iterable
- no predicate match
- first and last match
- lambda with multiple parameters
- trailing-lambda syntax
- named argument after defaults
- vararg expansion
- closure observes updated captured state
- non-local return inside inline versus non-inline lambda

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Confusing a function type with a suspend function type
- assuming default arguments create Java overloads without `@JvmOverloads`
- overusing nested lambdas
- capturing mutable state in callbacks without synchronization
- assuming `inline` always improves performance
- using non-local returns without understanding inline constraints.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Functions](https://kotlinlang.org/docs/functions.html) — Mapped topic scope: Function declarations, parameters, default/named arguments and return types.
- [Kotlin — Lambdas](https://kotlinlang.org/docs/lambdas.html) — Mapped topic scope: Lambda expressions and higher-order functions.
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
