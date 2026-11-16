# Coroutines, cancellation and structured concurrency — Kotlin interview preparation

## Core explanation
A coroutine is a suspendable computation, not a dedicated operating-system thread. Suspending can free a thread while work waits; CPU-bound code still consumes execution capacity. Structured concurrency ties child lifetimes to a scope. Cancellation is cooperative, propagates through job hierarchies, and must not be swallowed accidentally.

## Questions and answer expectations
### 1. How is a coroutine different from a thread?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. What does structured concurrency guarantee?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. Why must cancellation be cooperative?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. How do `coroutineScope` and `supervisorScope` differ?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: suspend functions, coroutine builders, Job hierarchy, CoroutineScope, dispatchers, structured concurrency, cancellation, exception propagation, timeout and blocking boundaries.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Implement a bounded fan-out service that loads several independent resources concurrently. Use a parent scope, cap concurrency, propagate cancellation, set a timeout, and ensure a child failure has a documented effect on siblings and the caller.

A complete solution should explicitly address: empty request list; one child fails; parent cancelled before start; cancellation during delay; blocking call that ignores cancellation; timeout; child launched into wrong scope; resource cleanup in finally; dispatcher starvation under CPU load.

## Evaluation rubric
- Compare coroutine scheduling and suspension with OS threads; distinguish concurrency from parallel execution.
- Explain parent-child job lifetime, cancellation propagation and child failure behavior within a structured scope.
- Show how cancellation is observed at suspension points or explicit checks and why swallowing CancellationException breaks cooperative shutdown.
- Compare failure propagation in coroutineScope with sibling supervision in supervisorScope and choose based on the required failure policy.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Treating `GlobalScope` as a normal application scope
- launching work and losing its Job
- using `Thread.sleep` in suspend code
- swallowing `CancellationException`
- assuming `async` is always faster
- confusing parallel execution with suspension
- failing to bound fan-out.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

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
