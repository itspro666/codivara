# Variables, types, operators and control flow — Kotlin interview preparation

## Core explanation
Kotlin declarations distinguish reassignment from rebinding: `val` exposes a read-only reference while `var` permits assignment. Type inference does not remove static typing. Numeric conversions are explicit, Boolean conditions are not implicitly truthy, and `if`/`when`/loops are expressions or structured statements with defined result behavior.

## Questions and answer expectations
### 1. What is the difference between `val` and deep immutability?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Why does Kotlin require explicit numeric conversions?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. When is a `when` expression exhaustive, and why does exhaustiveness matter?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. How do `==` and `===` differ?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Build a score-reporting command-line program. Parse each raw token independently, reject malformed integers, distinguish a parse failure from an out-of-range score, classify valid scores, and calculate count/minimum/maximum without treating an empty input as a numeric zero.

A complete solution should explicitly address: empty argument list; whitespace-only token; nonnumeric token; Int.MIN_VALUE and Int.MAX_VALUE; score -1, 0, 100, 101; duplicate scores; a range whose upper bound is inclusive versus exclusive; a `when` branch whose order changes the result.

## Evaluation rubric
- Distinguish a read-only reference from deep immutability and show how a mutable object reachable through val can still change.
- Explain Kotlin numeric type separation and require explicit conversions; identify precision/range risks when converting values.
- State when a when expression is exhaustive for sealed/enum/Boolean domains and how exhaustive branches protect future changes.
- Distinguish structural equality via == from referential identity via === and state which domain comparisons should use.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Assuming `val` makes an object deeply immutable
- expecting Java-style implicit numeric widening
- using `==` when referential identity `===` is intended
- assuming a `when` without `else` is exhaustive in every context
- using `until` as if its upper bound were included
- assuming a `for` loop can mutate the collection it traverses safely.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Types overview](https://kotlinlang.org/docs/types-overview.html) — Mapped topic scope: Basic types, numbers, booleans, characters, strings and arrays.
- [Kotlin — Control flow](https://kotlinlang.org/docs/control-flow.html) — Mapped topic scope: Conditions, loops and ranges.
- [Kotlin basic types](https://kotlinlang.org/docs/basic-types.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
