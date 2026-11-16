# Structures, classes and enumerations — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about structures, classes and enumerations beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
How would you decide between a struct with an enum state and a class hierarchy for a workflow object?

### Model answer
Begin with identity, aliasing and substitution requirements. A struct plus enum often makes a small finite state machine explicit and gives value semantics. A class hierarchy is appropriate only when stable reference identity and substitutable behavior are needed. In either design, prevent invalid state combinations and test permitted transitions.

## Code-reading exercise
```swift
struct Parcel {
    let trackingCode: String
    var status: DeliveryStatus
}
enum DeliveryStatus {
    case queued
    case inTransit(carrier: String)
    case delivered
}
func statusLabel(_ status: DeliveryStatus) -> String {
    switch status {
    case .queued: return "Queued"
    case .inTransit(let carrier): return "With \(carrier)"
    case .delivered: return "Delivered"
    }
}
let parcel = Parcel(trackingCode: "PKG-204", status: .inTransit(carrier: "NorthLine"))
print(statusLabel(parcel.status))
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Choosing a class only to mutate a value; expecting a struct copy to share later mutations; using several Boolean flags for mutually exclusive states; creating invalid state combinations with unrelated optionals; and using inheritance where composition or a protocol would be easier to reason about. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A parcel has a tracking identifier and a delivery state. The parcel value is modeled as a struct because copies represent independent snapshots. Delivery state is an enum because exactly one status is active; the in-transit case carries a carrier reference rather than separate optional fields that could contradict one another.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a returned parcel state carrying a return authorization code. Write a transition function that rejects a direct transition from queued to returned and explain whether this behavior belongs on the enum, the parcel value or a separate domain service. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Structures and Classes](https://docs.swift.org/swift-book/LanguageGuide/ClassesAndStructures.html) — Value types, reference types, properties, methods and initialization.
- [The Swift Programming Language — Enumerations](https://docs.swift.org/latest/documentation/the-swift-programming-language/enumerations/) — Enumeration cases and associated values.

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

- [Classes and Structures — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md) — Value types, reference types, identity and inheritance.
- [Enumerations — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Enumerations.md) — Enumeration cases, associated values and pattern matching.
