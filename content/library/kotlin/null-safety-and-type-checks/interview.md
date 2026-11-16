# Null safety and type checks — Kotlin interview preparation

## Core explanation
Kotlin separates nullable `T?` from non-nullable `T`. Safe calls, Elvis expressions, explicit checks and smart casts make absence visible in the type flow. The compiler can prove safety only within the facts it can track; mutable properties, custom getters, concurrency and Java platform types can invalidate assumptions at interop boundaries.

## Questions and answer expectations
### 1. What guarantee does Kotlin null safety provide, and what does it not provide?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. When can a smart cast be unavailable?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. Why are Java platform types a risk boundary?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. When is `as?` preferable to `as`?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Implement a profile normalizer that accepts nullable profile objects and nullable display names. Normalize whitespace, return a documented fallback for absent/blank names, and isolate any Java interop value behind a single validation function.

A complete solution should explicitly address: null profile; non-null profile with null field; empty and whitespace-only string; valid string; failed safe cast; nullable collection element; Java method returning null despite a Kotlin non-null expectation; mutable property changed between check and use.

## Evaluation rubric
- Distinguish compiler-checked nullable/non-nullable types from business validity, Java interop and other runtime boundaries.
- Explain smart-cast stability requirements and why mutable properties, custom getters or captured state can prevent a safe cast.
- Describe platform-type uncertainty at Java boundaries and show how explicit nullable types or validation prevent unchecked assumptions.
- Compare throwing cast as with nullable cast as? and select based on whether a failed conversion is exceptional or expected input.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Using `!!` as routine control flow
- assuming `String?` and `String` are interchangeable
- confusing a safe call with validation of business rules
- treating platform types as guaranteed non-null
- expecting smart casts across unstable mutable properties
- silently converting invalid data to an arbitrary default.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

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
