# Generics, variance and type erasure — Kotlin interview preparation

## Core explanation
Kotlin generics express reusable type relationships. Declaration-site variance (`out`/`in`) and use-site projections control safe substitutability, while bounds constrain admissible type arguments. On the JVM, generic arguments are generally erased at runtime; reified type parameters are available only in inline functions and do not restore arbitrary nested generic type information.

## Questions and answer expectations
### 1. Explain PECS and how Kotlin declaration-site variance expresses it.
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Why is `List<String>` a subtype of `List<Any>` but `MutableList<String>` is not?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. What does type erasure mean on the JVM?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. What can and cannot be checked with a reified type parameter?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Implement a producer/consumer API for immutable events. Make producers covariant and consumers contravariant only where the method positions permit it. Add a bounded generic maximum function and a reified runtime filter; explain why checking `List<String>` is not equivalent to checking `List<*>`.

A complete solution should explicitly address: empty producer; consumer of a supertype; attempt to consume from `Source<out T>`; attempt to produce from `Sink<in T>`; star projection; null generic value; raw Java caller; nested generic runtime check; unchecked cast failure at element use.

## Evaluation rubric
- Relate producer/consumer positions to out/in variance and demonstrate the PECS principle with Kotlin declaration-site variance.
- Explain why immutable List can be covariant while MutableList must remain invariant to prevent unsafe writes.
- Distinguish compile-time generic types from erased JVM runtime representation and identify the resulting type-check limitation.
- State which reified checks are available for inline type parameters and which nested generic arguments remain erased.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Declaring `out` on a type that consumes T
- declaring `in` on a type that produces T
- assuming JVM generic arguments survive erasure
- believing reified checks inspect nested generic arguments
- suppressing unchecked-cast warnings without a proof
- using `Any` where a bounded type variable is required.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Generics](https://kotlinlang.org/docs/generics.html) — Mapped topic scope: Type parameters, variance, declaration-site/use-site projections and type erasure.
- [Kotlin — Java interoperability](https://kotlinlang.org/docs/java-interop.html) — Mapped topic scope: JVM interoperability context for generic declarations and runtime type behavior.
- [Kotlin type checks and casts](https://kotlinlang.org/docs/typecasts.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin inline functions](https://kotlinlang.org/docs/inline-functions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
