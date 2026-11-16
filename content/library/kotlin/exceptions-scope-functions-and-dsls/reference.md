# Exceptions, scope functions and DSLs — Kotlin reference

## Scope and engineering contract
Kotlin exceptions are unchecked at the language level: callers are not forced to catch or declare them. Use exceptions for exceptional failures, and represent expected domain outcomes explicitly when that improves control flow. Scope functions (`let`, `run`, `with`, `apply`, `also`) differ by receiver/argument and return value; DSLs use lambdas with receivers and should make receiver scope and evaluation order understandable.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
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

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Build a small configuration DSL with explicit defaults and validation. Parse external values at the boundary, return actionable errors, ensure resources are closed with `use`, and demonstrate each scope function with a one-line statement describing its receiver and result.

Required boundary probes: malformed integer; out-of-range port; missing config; exception thrown inside `apply`; exception transformed to Result; finally executes on failure; resource close failure; nested receiver ambiguity; DSL block that fails validation. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Catching `Throwable` and swallowing fatal errors
- using exceptions for ordinary branching
- confusing `apply` return (receiver) with `also` return (receiver) and `let`/`run` return (lambda result)
- deep nesting of implicit receivers
- assuming `runCatching` catches only expected exceptions.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin exceptions](https://kotlinlang.org/docs/exceptions.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin scope functions](https://kotlinlang.org/docs/scope-functions.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin type-safe builders](https://kotlinlang.org/docs/type-safe-builders.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
