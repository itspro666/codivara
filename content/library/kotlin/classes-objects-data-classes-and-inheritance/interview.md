# Classes, objects, data classes and inheritance — Kotlin interview preparation

## Core explanation
Kotlin classes define state and behavior through primary/secondary constructors, properties and member functions. Inheritance is opt-in (`open`), while interfaces support contracts and default implementations. Data classes generate value-oriented methods from primary-constructor properties; `copy` is shallow and does not make referenced mutable objects immutable.

## Questions and answer expectations
### 1. What methods does a data class generate, and from which properties?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 2. Why is data-class `copy` shallow?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 3. How do `open`, `abstract` and `final` affect inheritance?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

### 4. When would composition be preferable to inheritance?
**Answer outline:** Define the relevant rule, show a minimal example, state what the rule guarantees, and name a limitation or failure mode. Connect the explanation to this topic's engineering contract: constructors, init blocks, properties and backing fields, custom accessors, visibility, inheritance, overriding, abstract classes, interfaces, objects, companion objects and data-class generation.

**Follow-up:** Give a production scenario where misunderstanding this behavior could cause a defect. Explain the test that would detect it.

## Applied design prompt
Model a small order domain with immutable `LineItem` values and a notification abstraction. Enforce invariants at construction, expose calculated totals, use polymorphism for delivery strategies, and document which objects own mutable state.

A complete solution should explicitly address: blank identifier; zero and negative quantity; zero price; multiplication overflow; equality for equivalent data instances; copy with changed field; shallow copy with a mutable nested reference; overriding dispatch through base type; object singleton initialization.

## Evaluation rubric
- Derive the generated component functions, equality and copy behavior from primary-constructor properties; distinguish body properties and inheritance restrictions.
- Explain that copy creates a new outer instance while referenced mutable members may remain shared; demonstrate an observable mutation.
- Compare final-by-default, open and abstract declarations and identify which members/classes may be overridden or instantiated.
- Compare an inheritance hierarchy with injected collaborators; discuss substitutability, lifecycle and test seams for the chosen design.
- A strong answer gives a small concrete example and explains the trade-off, not just syntax.
- A strong answer identifies at least one failure mode or boundary condition and explains how it would be tested.
- A strong answer recognizes version, interoperability, performance or lifecycle constraints when relevant.

## Red flags
- Expecting classes to be inheritable without `open`
- putting derived state into constructor properties unnecessarily
- assuming `copy` performs a deep copy
- weakening invariants through public mutable properties
- confusing companion objects with Java static fields
- calling overridable members from constructors.

## Practice task
Implement the exercise without copying the reference example. Add at least five focused tests, including one negative case and one boundary case. Explain one alternative design and why you rejected it.

## Official documentation (topic-specific section mapping; claim review pending)

- [Kotlin — Classes](https://kotlinlang.org/docs/classes.html) — Mapped topic scope: Classes, constructors, properties, inheritance and data classes.
- [Kotlin — Inheritance](https://kotlinlang.org/docs/inheritance.html) — Mapped topic scope: Base classes, overriding and inheritance constraints.
- [Kotlin data classes](https://kotlinlang.org/docs/data-classes.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.
- [Kotlin interfaces](https://kotlinlang.org/docs/interfaces.html) — Additional official reading: Exact section-to-claim mapping not yet recorded.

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
