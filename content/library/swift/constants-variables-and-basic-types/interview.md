# Constants, variables and basic types — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about constants, variables and basic types beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
A teammate changes a public quantity from Int to Double to accommodate fractional values. What compatibility and correctness questions should the review raise?

### Model answer
Ask whether the domain really admits fractions, what rounding rule applies, whether existing callers depend on integer semantics, how values are encoded across APIs and databases, and whether NaN or infinity can enter. A type change is a contract change; it is not just a syntax convenience. If fractional quantities are legitimate, document units and precision and test conversion boundaries.

## Code-reading exercise
```swift
let seatLimit: Int = 8
var occupiedSeats = 3
occupiedSeats += 2
let openSeats = seatLimit - occupiedSeats
print("open seats: \(openSeats)")
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Using `var` by default hides which values are intended to change; assuming inferred types can change after assignment; treating `Double` as decimal currency; force-converting untrusted text; confusing a string representation with serialization; and using arithmetic without an overflow policy. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A seat-allocation service receives a capacity and an occupied count. The type system prevents passing a String where an Int is required, but it does not prove that capacity is positive or occupied is nonnegative. Those are domain invariants and need explicit validation at the boundary.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Extend the seat example with a function that rejects negative capacity, negative occupancy, and occupancy greater than capacity. Add tests for exactly-full capacity and zero capacity. Explain why the compiler cannot enforce those business constraints from the Int type alone. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Constants, variables, type inference, basic types and optionals.
- [The Swift Programming Language — Basic Operators](https://docs.swift.org/latest/documentation/the-swift-programming-language/basicoperators/) — Arithmetic, comparison, logical and overflow operators.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Constants, variables, built-in types, type safety and inference.
