# Coroutines, cancellation and structured concurrency — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
A coroutine is a suspendable computation, not a dedicated operating-system thread. Suspending can free a thread while work waits; CPU-bound code still consumes execution capacity. Structured concurrency ties child lifetimes to a scope. Cancellation is cooperative, propagates through job hierarchies, and must not be swallowed accidentally.

The key design question for this topic is: **suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
```kotlin
import kotlinx.coroutines.*

suspend fun fetchLabel(id: Int): String {
    delay(10) // stand-in for cancellable asynchronous I/O
    return "item-$id"
}

suspend fun loadLabels(ids: List<Int>): List<String> = coroutineScope {
    ids.map { id -> async { fetchLabel(id) } }.awaitAll()
}

fun main() = runBlocking {
    println(loadLabels(listOf(1, 2, 3)))
}
```

## Build the exercise
Implement a bounded fan-out service that loads several independent resources concurrently. Use a parent scope, cap concurrency, propagate cancellation, set a timeout, and ensure a child failure has a documented effect on siblings and the caller.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- empty request list
- one child fails
- parent cancelled before start
- cancellation during delay
- blocking call that ignores cancellation
- timeout
- child launched into wrong scope
- resource cleanup in finally
- dispatcher starvation under CPU load

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Treating `GlobalScope` as a normal application scope
- launching work and losing its Job
- using `Thread.sleep` in suspend code
- swallowing `CancellationException`
- assuming `async` is always faster
- confusing parallel execution with suspension
- failing to bound fan-out.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html) — Mapped topic scope: Suspending functions, coroutine builders and structured concurrency.
- [Kotlin — Cancellation and timeouts](https://kotlinlang.org/docs/cancellation-and-timeouts.html) — Mapped topic scope: Cooperative cancellation and timeout behavior.
- [Kotlin coroutine exception handling](https://kotlinlang.org/docs/exception-handling.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [kotlinx.coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
