# Java interoperability and JVM behavior — practical Kotlin tutorial

## Outcome
Build a small, testable implementation that applies the topic to a realistic engineering task. This lesson uses the Kotlin 2.x documentation baseline; for local execution pin the compiler, Gradle plugin, JDK and target. Do not infer that a feature available on one platform is available on all Kotlin targets.

## Mental model
Kotlin/JVM and Java can call each other, but their type and API models are not identical. Java nullability often appears as flexible platform types; Kotlin properties and top-level declarations compile to JVM members with naming/annotation rules. Binary compatibility, overload generation, checked exceptions and collection mutability must be considered at public boundaries.

The key design question for this topic is: **platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility**. Before coding, write down the invariant the program must preserve and the observable behavior expected when the invariant cannot be met.

## Starting implementation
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

## Build the exercise
Publish a small Kotlin/JVM library and call it from Java. Inspect generated signatures with `javap`, test nullability from Java callers, verify overloads and exception declarations, and write a compatibility note for a public API change.

1. Create a small module with one public entry point and keep parsing/validation separate from domain logic.
2. Implement the happy path with the smallest useful data model. Prefer immutable values unless mutation is required by the task.
3. Add explicit handling for malformed or absent input. Do not hide an error behind a default unless the fallback is part of the stated contract.
4. Add tests that assert outputs and side effects. Avoid tests that merely assert the implementation's private structure.
5. Run the Gradle wrapper from a clean checkout and record compiler, plugin, JDK, target, command, exit code and test count.

## Test matrix
- Java passes null to Kotlin parameter
- Java implementation returns null
- Kotlin default parameter from Java
- overloaded signatures clash after erasure
- property getter naming
- checked exception declaration
- mutable collection passed across boundary
- binary consumer compiled against old signature

For each test, record input, expected outcome, actual outcome, and whether the outcome is guaranteed by the language, library or platform. Include a regression test for every defect discovered.

## Debugging and performance
Start with the simplest correct implementation. Inspect compiler diagnostics before suppressing warnings. For performance-sensitive paths, measure representative input sizes with a repeatable benchmark; do not infer speed from source brevity or from a single warm run. For asynchronous work, measure queueing, cancellation and resource use as well as throughput.

## Common traps
- Assuming Kotlin non-null types protect against every Java caller
- forgetting annotations on public Java APIs
- assuming default arguments are ordinary Java overloads
- exposing Kotlin-only constructs without Java-friendly facade
- changing public method signatures without compatibility review.

## Completion checklist
- [ ] Explain the type/API contract in your own words.
- [ ] Tests cover normal, empty, invalid and boundary cases relevant to the task.
- [ ] Public behavior is deterministic where the contract requires it.
- [ ] Toolchain and target are pinned and recorded.
- [ ] No warning is suppressed without a documented reason.
- [ ] Independent reviewer checks source claims and platform/version caveats.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Java interoperability](https://kotlinlang.org/docs/java-interop.html) — Mapped topic scope: Calling Java from Kotlin and JVM interop considerations.
- [Kotlin — Calling Kotlin from Java](https://kotlinlang.org/docs/java-to-kotlin-interop.html) — Mapped topic scope: Java source interoperability with Kotlin declarations.
- [Kotlin calling Java](https://kotlinlang.org/docs/java-interop.html#calling-java-from-kotlin) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
