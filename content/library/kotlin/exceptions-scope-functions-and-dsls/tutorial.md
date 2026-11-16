# Exceptions, scope functions and DSLs — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin exceptions are unchecked at the language level: callers are not forced to catch or declare them. Use exceptions for exceptional failures, and represent expected domain outcomes explicitly when that improves control flow. Scope functions (`let`, `run`, `with`, `apply`, `also`) differ by receiver/argument and return value; DSLs use lambdas with receivers and should make receiver scope and evaluation order understandable.

The key design question for this topic is: **throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
data class Config(var host: String = "localhost", var port: Int = 8080)

fun parsePort(raw: String): Result<Int> = runCatching {
    raw.toInt().also { require(it in 1..65535) }
}

fun main() {
    val config = Config().apply {
        host = "127.0.0.1"
        port = parsePort("9090").getOrThrow()
    }
    config.also { println("configured ${it.host}:${it.port}") }
}
```

## Build the exercise
Build a small configuration DSL with explicit defaults and validation. Parse external values at the boundary, return actionable errors, ensure resources are closed with `use`, and demonstrate each scope function with a one-line statement describing its receiver and result.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- malformed integer
- out-of-range port
- missing config
- exception thrown inside `apply`
- exception transformed to Result
- finally executes on failure
- resource close failure
- nested receiver ambiguity
- DSL block that fails validation

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Catching `Throwable` and swallowing fatal errors
- using exceptions for ordinary branching
- confusing `apply` return (receiver) with `also` return (receiver) and `let`/`run` return (lambda result)
- deep nesting of implicit receivers
- assuming `runCatching` catches only expected exceptions.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Exceptions](https://kotlinlang.org/docs/exceptions.html) — Mapped topic scope: Exception hierarchy, throw and try expressions.
- [Kotlin — Type-safe builders](https://kotlinlang.org/docs/type-safe-builders.html) — Mapped topic scope: Receivers and DSL-style builders.
- [Kotlin scope functions](https://kotlinlang.org/docs/scope-functions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
