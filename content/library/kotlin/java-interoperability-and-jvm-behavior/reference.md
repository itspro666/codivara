# Java interoperability and JVM behavior — Kotlin reference

## Scope and engineering contract
Kotlin/JVM and Java can call each other, but their type and API models are not identical. Java nullability often appears as flexible platform types; Kotlin properties and top-level declarations compile to JVM members with naming/annotation rules. Binary compatibility, overload generation, checked exceptions and collection mutability must be considered at public boundaries.

This reference is an engineering map, not a substitute for the language specification or platform documentation. Separate language guarantees from standard-library behavior, compiler implementation, JVM/Android/JS/Native runtime behavior and third-party framework contracts. The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.

## Focus areas
platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility. For each construct, identify its compile-time contract, runtime effects, ownership/visibility, failure channel and compatibility implications.

## Worked example
```kotlin
// Kotlin source file: Api.kt
class UserApi(private val repository: UserRepository) {
    fun findName(id: Long): String? = repository.findName(id)
}

interface UserRepository { fun findName(id: Long): String? }

@JvmOverloads
fun greet(name: String, prefix: String = "Hello"): String = "$prefix, $name"

@Throws(java.io.IOException::class)
fun readConfig(path: java.nio.file.Path): String =
    java.nio.file.Files.readString(path)

fun main() {
    val api = UserApi(object : UserRepository {
        override fun findName(id: Long): String? = if (id == 1L) "Ada" else null
    })
    println(api.findName(1L))
}
```

Read the example line by line. Identify inputs, outputs, mutation, exceptions, platform dependencies and what is intentionally omitted. A small successful example demonstrates only the path it executes; it does not prove all branches, concurrency properties, binary compatibility or performance.

## Invariants and boundaries
Publish a small Kotlin/JVM library and call it from Java. Inspect generated signatures with `javap`, test nullability from Java callers, verify overloads and exception declarations, and write a compatibility note for a public API change.

Required boundary probes: Java passes null to Kotlin parameter; Java implementation returns null; Kotlin default parameter from Java; overloaded signatures clash after erasure; property getter naming; checked exception declaration; mutable collection passed across boundary; binary consumer compiled against old signature. State expected behavior before running each probe. If a result depends on compiler version, JVM target, scheduling or platform APIs, record that dependency rather than presenting it as a universal Kotlin rule.

## Failure modes and review concerns
- Assuming Kotlin non-null types protect against every Java caller
- forgetting annotations on public Java APIs
- assuming default arguments are ordinary Java overloads
- exposing Kotlin-only constructs without Java-friendly facade
- changing public method signatures without compatibility review.

## API and production review
- Validate untrusted values at the boundary; types do not validate business rules by themselves.
- Keep mutable state private and document thread-safety and lifecycle expectations.
- Prefer explicit result/error contracts for expected failures; do not swallow cancellation or fatal failures.
- Pin public API and dependency compatibility assumptions.
- Add tests for empty, invalid, boundary and failure paths as well as the happy path.

## Source research
- [Kotlin Java interoperability](https://kotlinlang.org/docs/java-interop.html) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin calling Java](https://kotlinlang.org/docs/java-interop.html#calling-java-from-kotlin) — official documentation selected for this topic; verify each claim against the exact relevant section.
- [Kotlin calling Kotlin from Java](https://kotlinlang.org/docs/java-to-kotlin-interop.html) — official documentation selected for this topic; verify each claim against the exact relevant section.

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
