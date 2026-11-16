# Null safety and type checks — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin separates nullable `T?` from non-nullable `T`. Safe calls, Elvis expressions, explicit checks and smart casts make absence visible in the type flow. The compiler can prove safety only within the facts it can track; mutable properties, custom getters, concurrency and Java platform types can invalidate assumptions at interop boundaries.

The key design question for this topic is: **nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Implement a profile normalizer that accepts nullable profile objects and nullable display names. Normalize whitespace, return a documented fallback for absent/blank names, and isolate any Java interop value behind a single validation function.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- null profile
- non-null profile with null field
- empty and whitespace-only string
- valid string
- failed safe cast
- nullable collection element
- Java method returning null despite a Kotlin non-null expectation
- mutable property changed between check and use

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Using `!!` as routine control flow
- assuming `String?` and `String` are interchangeable
- confusing a safe call with validation of business rules
- treating platform types as guaranteed non-null
- expecting smart casts across unstable mutable properties
- silently converting invalid data to an arbitrary default.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Null safety](https://kotlinlang.org/docs/null-safety.html) — Mapped topic scope: Nullable types, safe calls, Elvis operator and smart casts.
- [Kotlin — Type checks and casts](https://kotlinlang.org/docs/typecasts.html) — Mapped topic scope: is checks, smart casts and explicit casts.
- [Kotlin Java interoperability](https://kotlinlang.org/docs/java-interop.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
