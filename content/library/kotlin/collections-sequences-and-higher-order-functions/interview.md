# Collections, sequences and higher-order functions — Kotlin interview preparation

## Core explanation
Kotlin collection interfaces distinguish read-only access from mutable operations, but read-only does not imply deep immutability or thread safety. Eager collection operators generally materialize intermediate results; sequences can defer work and reduce intermediate allocations but may add iterator/lambda overhead. Choose based on workload and measure.

## Questions and answer expectations
### 1. How do read-only and mutable collection interfaces differ?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. When can a sequence reduce allocations?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. Why should side effects be avoided in lazy pipelines?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. What is the complexity of common list, set and map operations?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Process a stream of sales records: reject invalid rows, group by SKU, calculate totals, and return a deterministic sorted report. Implement an eager and a sequence-based variant, verify identical results, then benchmark representative data sizes before choosing.

A complete solution should explicitly address: empty input; duplicate keys; duplicate set elements; stable versus unspecified ordering; negative and zero amounts; overflow policy; sequence short-circuiting with `first`; side-effecting transform invocation counts; mutation through an alias; large input memory profile.

## Evaluation rubric
- Distinguish read-only access from immutable ownership; identify aliasing and the mutation paths still available through another reference.
- Compare eager collection operations with lazy sequence pipelines, including intermediate allocations, terminal evaluation and small-input trade-offs.
- Trace when a lazy pipeline executes and explain why side effects make ordering, repetition and debugging harder to reason about.
- Give expected average-case costs for list indexing/search, set membership and map lookup, then state the assumptions and worst-case caveats.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Assuming `List<T>` guarantees immutable backing storage
- converting to a sequence for every small pipeline
- putting side effects in lazy operators
- relying on map iteration order without a contract
- mutating a collection during iteration
- using `groupBy` when a streaming aggregate would bound memory better.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Collections overview](https://kotlinlang.org/docs/collections-overview.html) — Mapped topic scope: Collection interfaces and read-only/mutable behavior.
- [Kotlin — Sequences](https://kotlinlang.org/docs/sequences.html) — Mapped topic scope: Lazy sequence operations and evaluation.
- [Kotlin — Scope functions](https://kotlinlang.org/docs/scope-functions.html) — Mapped topic scope: let, run, with, apply and also.
- [Kotlin collection operations](https://kotlinlang.org/docs/collection-operations.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
