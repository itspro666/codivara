# Java interoperability and JVM behavior — Kotlin interview preparation

## Core explanation
Kotlin/JVM and Java can call each other, but their type and API models are not identical. Java nullability often appears as flexible platform types; Kotlin properties and top-level declarations compile to JVM members with naming/annotation rules. Binary compatibility, overload generation, checked exceptions and collection mutability must be considered at public boundaries.

## Questions and answer expectations
### 1. What is a platform type?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. How do Kotlin properties map to JVM methods?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. What do `@JvmStatic`, `@JvmField` and `@JvmOverloads` change?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. Why should Java-facing APIs be tested from Java?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: platform types, Java nullability annotations, properties and getters, static interop, `@JvmStatic`, `@JvmField`, `@JvmOverloads`, `@Throws`, SAM conversion and bytecode/API compatibility.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Publish a small Kotlin/JVM library and call it from Java. Inspect generated signatures with `javap`, test nullability from Java callers, verify overloads and exception declarations, and write a compatibility note for a public API change.

A complete solution should explicitly address: Java passes null to Kotlin parameter; Java implementation returns null; Kotlin default parameter from Java; overloaded signatures clash after erasure; property getter naming; checked exception declaration; mutable collection passed across boundary; binary consumer compiled against old signature.

## Evaluation rubric
- Define a platform type as Java-origin nullability with incomplete Kotlin guarantees and show where an explicit boundary check belongs.
- Trace Kotlin property access to JVM getter/setter methods and note backing-field and visibility constraints.
- Distinguish static bridge methods, exposed fields and overload generation; describe the Java call-site shape each annotation changes.
- Propose a Java-side compile/test that verifies actual generated signatures, nullability behavior and binary-facing API compatibility.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Assuming Kotlin non-null types protect against every Java caller
- forgetting annotations on public Java APIs
- assuming default arguments are ordinary Java overloads
- exposing Kotlin-only constructs without Java-friendly facade
- changing public method signatures without compatibility review.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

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
