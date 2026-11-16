# Properties, methods and access control — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about properties, methods and access control beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
Why is a computed property often preferable to storing two unit representations, and what must be considered when publishing it?

### Model answer
One stored source of truth prevents drift between representations. A computed property derives the alternate unit on demand and can centralize conversion behavior. Public exposure still needs a stable unit contract, rounding policy and access-control review; source compatibility and the visibility of associated types matter.

## Code-reading exercise
```swift
struct Thermostat {
    private(set) var targetCelsius: Double
    var targetFahrenheit: Double {
        get { targetCelsius * 9.0 / 5.0 + 32.0 }
        set { targetCelsius = (newValue - 32.0) * 5.0 / 9.0 }
    }
    init(targetCelsius: Double) { self.targetCelsius = targetCelsius }
}
var room = Thermostat(targetCelsius: 20.0)
room.targetFahrenheit = 77.0
print("target C: \(room.targetCelsius)")
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Duplicating the same state in Celsius and Fahrenheit stored fields; exposing `public var` for state that must be constrained; assuming a setter is invoked during initialization; using observers for critical validation; and making declarations public without considering whether their types are public too. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A thermostat stores a target in Celsius but exposes Fahrenheit as a computed property. The stored value remains the single source of truth. The setter converts units and the initializer validates the accepted range; callers cannot mutate the stored Celsius property directly.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a `setTarget(celsius:)` method that returns a typed validation result. Decide which members should be `private`, `internal` or `public` in a package and justify each boundary. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Properties](https://docs.swift.org/latest/documentation/the-swift-programming-language/properties/) — Stored/computed properties, observers and property wrappers where applicable.
- [The Swift Programming Language — Methods](https://docs.swift.org/latest/documentation/the-swift-programming-language/methods/) — Instance/type methods and mutating methods.
- [The Swift Programming Language — Access Control](https://docs.swift.org/latest/documentation/the-swift-programming-language/accesscontrol/) — Access levels and module boundaries.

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

- [Properties — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Properties.md) — Stored and computed properties, observers and property wrappers.
- [Methods — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Methods.md) — Instance and type methods, mutating methods.
- [Access Control — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md) — Access levels and module boundaries.
