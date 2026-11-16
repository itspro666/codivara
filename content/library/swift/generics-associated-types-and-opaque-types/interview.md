# Generics, associated types and opaque types — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about generics, associated types and opaque types beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
Choose between a generic parameter, `some Protocol` and `any Protocol` for a public API that must accept different implementations but preserve the concrete item type in its return value.

### Model answer
Use a generic parameter when the API needs to name and preserve the relationship between input and output types. Use `some` for a hidden implementation-selected type with one underlying type identity in the declaration. Use `any` where runtime heterogeneity is required and loss of some static relationships is acceptable. Explain the API’s type relationship before selecting syntax.

## Code-reading exercise
```swift
protocol PageSource {
    associatedtype Item
    func loadPage(_ index: Int) -> [Item]
}
struct MemoryPageSource<Element>: PageSource {
    let pages: [[Element]]
    func loadPage(_ index: Int) -> [Element] {
        guard pages.indices.contains(index) else { return [] }
        return pages[index]
    }
}
func firstPage<S: PageSource>(from source: S) -> [S.Item] {
    source.loadPage(0)
}
let source = MemoryPageSource(pages: [["alpha", "beta"]])
print(firstPage(from: source))
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Adding constraints that the algorithm does not need; using `Any` or broad existentials when a generic parameter expresses a relationship more clearly; expecting `some` to mean any type can be returned on each branch; and erasing associated-type information before the caller has finished using it. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A page source loads a page of items. The source chooses the item type, while a generic consumer retains that type in its result. This is a natural associated-type relationship: each source has an `Item`, and the generic function returns that exact associated item type.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add an associated `Cursor` type and a method that loads the next page. State which same-type constraints are required so a cursor from one source cannot accidentally be used with another source. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Generics](https://docs.swift.org/latest/documentation/the-swift-programming-language/generics/) — Generic functions/types, constraints and associated types.
- [The Swift Programming Language — Opaque and Boxed Protocol Types](https://docs.swift.org/latest/documentation/the-swift-programming-language/opaquetypes/) — Opaque result types and boxed protocol types.

Use the official material to confirm exact wording and current version behavior. These source pointers have not completed independent claim-level or licensing review.

---

Status: DRAFT
Language: Swift
Version baseline: Swift 6 language mode; source examples locally checked with Swift 6.2.1 on x86_64-unknown-linux-gnu; Apple SDK and alternate platform builds remain pending
Toolchain policy: record `swift --version`, `swiftc --version`, `swift package --version`, target triple, language mode, build and test commands
Primary source portal: https://www.swift.org/documentation/tspl/
Exact topic section: TOPIC_SPECIFIC_URLS_MAPPED_REVIEW_PENDING
Code verification: PASS_LOCAL_SWIFT_6_2_1_COMPILE_AND_RUNTIME_12_OF_12; NOT_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Publication: NOT_PUBLISHED


## V75 official source mirror (traceability only)

These official source links are mirrored from the corresponding reference record to preserve the library-wide source-link invariant. The tutorial/interview claims themselves were not claim-reviewed in V75. The Swift book source repository currently identifies TSPL 6.4; local specimens were checked with Swift 6.2.1, so version-sensitive material needs manual review.

- [Generics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Generics.md) — Generic functions/types, constraints and associated types.
- [Opaque Types — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OpaqueTypes.md) — Opaque result types and type identity.
