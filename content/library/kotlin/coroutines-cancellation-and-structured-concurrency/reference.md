# Coroutines, cancellation and structured concurrency — Kotlin reference

## Scope and engineering contract
A coroutine is a suspendable computation, not a dedicated operating-system thread. Suspending can free a thread while work waits; CPU-bound code still consumes execution capacity. Structured concurrency ties child lifetimes to a scope. Cancellation is cooperative, propagates through job hierarchies, and must not be swallowed accidentally.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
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

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Implement a bounded fan-out service that loads several independent resources concurrently. Use a parent scope, cap concurrency, propagate cancellation, set a timeout, and ensure a child failure has a documented effect on siblings and the caller.

Required boundary probes: empty request list; one child fails; parent cancelled before start; cancellation during delay; blocking call that ignores cancellation; timeout; child launched into wrong scope; resource cleanup in finally; dispatcher starvation under CPU load. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Treating `GlobalScope` as a normal application scope
- launching work and losing its Job
- using `Thread.sleep` in suspend code
- swallowing `CancellationException`
- assuming `async` is always faster
- confusing parallel execution with suspension
- failing to bound fan-out.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin coroutine cancellation and timeouts](https://kotlinlang.org/docs/cancellation-and-timeouts.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin coroutine exception handling](https://kotlinlang.org/docs/exception-handling.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [kotlinx.coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
