# Protocols, extensions and protocol-oriented design — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about protocols, extensions and protocol-oriented design beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
A protocol extension provides a method with a default body. A conforming type declares a same-named method, but a generic caller still uses the default. Explain how to redesign the contract.

### Model answer
If conformer-specific dispatch is required, make the method a protocol requirement. A method that exists only in an extension is statically selected according to the extension visible to the generic context. The protocol must state the behavior that callers are allowed to customize.

## Code-reading exercise
```swift
protocol Costed {
    var amountInCents: Int { get }
}
extension Costed {
    var displayAmount: String {
        "\(amountInCents / 100) dollars and \(amountInCents % 100) cents"
    }
}
struct Fare: Costed {
    let amountInCents: Int
}
let fare = Fare(amountInCents: 1275)
print(fare.displayAmount)
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Treating protocol extensions as class inheritance; assuming every extension method dispatches dynamically; creating large protocols with unrelated requirements; using `any P` where a generic `T: P` is needed to preserve a concrete associated type; and assuming a default implementation is always the best behavior for every conformer. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A fare can report an amount in minor currency units. A `Costed` protocol captures the read-only capability, and an extension supplies a standard display string. Other types can conform without inheriting from a base class.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Introduce a `Refundable` capability with a separate policy. Compose it with `Costed` only for products that satisfy both rules. Explain whether the calculation belongs in a protocol requirement or a constrained extension. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Protocols](https://docs.swift.org/latest/documentation/the-swift-programming-language/protocols/) — Protocol requirements, conformance and extensions.
- [The Swift Programming Language — Extensions](https://docs.swift.org/latest/documentation/the-swift-programming-language/extensions/) — Extensions and protocol conformance extensions.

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

- [Protocols — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Protocols.md) — Protocol requirements, conformance and protocol extensions.
- [Extensions — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md) — Extensions, computed properties, methods and conformance.
