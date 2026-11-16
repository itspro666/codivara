# Functions, default arguments and lambdas — Kotlin interview preparation

## Core explanation
Kotlin functions have explicit parameter and return types where needed, support named and default arguments, and can be passed as values through function types. Lambdas and anonymous functions capture lexical variables. Inline functions can affect allocation and non-local control flow, so their contracts deserve separate attention from ordinary function calls.

## Questions and answer expectations
### 1. What is a higher-order function?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. How do named and default arguments improve call-site clarity?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. What is captured by a closure?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. What restrictions do `noinline` and `crossinline` introduce?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Create a reusable filtering and transformation API over an `Iterable<T>`. Accept predicates and transforms as function values, make optional behavior explicit with named defaults, and demonstrate a closure that captures a counter without leaking mutable global state.

A complete solution should explicitly address: empty iterable; no predicate match; first and last match; lambda with multiple parameters; trailing-lambda syntax; named argument after defaults; vararg expansion; closure observes updated captured state; non-local return inside inline versus non-inline lambda.

## Evaluation rubric
- Define a higher-order function in terms of function parameters/returns and show how it separates policy from iteration or execution.
- Explain how defaults and named arguments improve call sites, including overload/JVM interoperability caveats where applicable.
- Trace captured variables and their lifetime; distinguish immutable capture from mutable shared state and concurrency hazards.
- Explain how noinline and crossinline change lambda inlining and non-local return behavior; identify when each restriction is required.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Confusing a function type with a suspend function type
- assuming default arguments create Java overloads without `@JvmOverloads`
- overusing nested lambdas
- capturing mutable state in callbacks without synchronization
- assuming `inline` always improves performance
- using non-local returns without understanding inline constraints.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Functions](https://kotlinlang.org/docs/functions.html) — Mapped topic scope: Function declarations, parameters, default/named arguments and return types.
- [Kotlin — Lambdas](https://kotlinlang.org/docs/lambdas.html) — Mapped topic scope: Lambda expressions and higher-order functions.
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
