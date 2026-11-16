# Null safety and type checks — Kotlin reference

## Scope and engineering contract
Kotlin separates nullable `T?` from non-nullable `T`. Safe calls, Elvis expressions, explicit checks and smart casts make absence visible in the type flow. The compiler can prove safety only within the facts it can track; mutable properties, custom getters, concurrency and Java platform types can invalidate assumptions at interop boundaries.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
data class Profile(val displayName: String?)

fun label(profile: Profile?): String {
    val name = profile?.displayName?.trim()
        ?.takeIf { it.isNotEmpty() }
        ?: return "Anonymous"
    return name
}

fun main() {
    println(label(Profile("  Ada  ")))
    println(label(Profile("   ")))
    println(label(null))
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Implement a profile normalizer that accepts nullable profile objects and nullable display names. Normalize whitespace, return a documented fallback for absent/blank names, and isolate any Java interop value behind a single validation function.

Required boundary probes: null profile; non-null profile with null field; empty and whitespace-only string; valid string; failed safe cast; nullable collection element; Java method returning null despite a Kotlin non-null expectation; mutable property changed between check and use. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Using `!!` as routine control flow
- assuming `String?` and `String` are interchangeable
- confusing a safe call with validation of business rules
- treating platform types as guaranteed non-null
- expecting smart casts across unstable mutable properties
- silently converting invalid data to an arbitrary default.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin null safety](https://kotlinlang.org/docs/null-safety.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin type checks and casts](https://kotlinlang.org/docs/typecasts.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin Java interoperability](https://kotlinlang.org/docs/java-interop.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
