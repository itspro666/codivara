# Exceptions, scope functions and DSLs — Kotlin interview preparation

## Core explanation
Kotlin exceptions are unchecked at the language level: callers are not forced to catch or declare them. Use exceptions for exceptional failures, and represent expected domain outcomes explicitly when that improves control flow. Scope functions (`let`, `run`, `with`, `apply`, `also`) differ by receiver/argument and return value; DSLs use lambdas with receivers and should make receiver scope and evaluation order understandable.

## Questions and answer expectations
### 1. Why does Kotlin not enforce checked exceptions?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Compare `let`, `run`, `with`, `apply` and `also`.
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. When is `Result` appropriate?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. How can a DSL avoid ambiguous implicit receivers?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Build a small configuration DSL with explicit defaults and validation. Parse external values at the boundary, return actionable errors, ensure resources are closed with `use`, and demonstrate each scope function with a one-line statement describing its receiver and result.

A complete solution should explicitly address: malformed integer; out-of-range port; missing config; exception thrown inside `apply`; exception transformed to Result; finally executes on failure; resource close failure; nested receiver ambiguity; DSL block that fails validation.

## Evaluation rubric
- Explain Kotlin unchecked exception policy and how API contracts, documentation and result types communicate expected failures.
- Compare receiver/return behavior of let, run, with, apply and also; choose one based on transformation versus configuration intent.
- Distinguish a success/failure value from thrown exceptions and state when Result improves an explicit boundary contract.
- Explain receiver ambiguity in nested DSL scopes and how DSL markers constrain implicit receiver resolution.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Catching `Throwable` and swallowing fatal errors
- using exceptions for ordinary branching
- confusing `apply` return (receiver) with `also` return (receiver) and `let`/`run` return (lambda result)
- deep nesting of implicit receivers
- assuming `runCatching` catches only expected exceptions.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Exceptions](https://kotlinlang.org/docs/exceptions.html) — Mapped topic scope: Exception hierarchy, throw and try expressions.
- [Kotlin — Type-safe builders](https://kotlinlang.org/docs/type-safe-builders.html) — Mapped topic scope: Receivers and DSL-style builders.
- [Kotlin scope functions](https://kotlinlang.org/docs/scope-functions.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
