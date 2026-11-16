# Optionals and safe unwrapping — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about optionals and safe unwrapping beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
A reviewer proposes replacing three `guard let` statements with one nil-coalescing expression. What semantic risk should be checked?

### Model answer
The reviewer must show that each fallback means the same thing as the original failure branch. A fallback may turn missing or invalid data into a plausible value and therefore hide a broken invariant. Preserve distinct diagnostics or errors where callers need to decide whether to retry, request input or stop processing.

## Code-reading exercise
```swift
struct MemberProfile {
    let displayName: String?
    let email: String?
}
let profile = MemberProfile(displayName: nil, email: "reader@example.test")
let greeting = profile.displayName ?? "Guest"
if let email = profile.email, email.contains("@") {
    print("Hello, \(greeting). Contact: \(email)")
} else {
    print("Hello, \(greeting). No valid contact is configured.")
}
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Force-unwrapping because a value was non-nil in one test; using `??` to bury a domain error; confusing `map` with `flatMap`; nesting multiple `if let` blocks where `guard` would state preconditions more clearly; and returning nil for unrelated failure causes without documenting the loss of information. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A profile service supplies an optional display name and optional contact address. A user without a display name can receive a fallback greeting, but the service should not silently convert a missing contact address into a valid address. The example keeps those decisions separate.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Change the profile model to include an optional organization with an optional support address. Return a typed result that differentiates no organization from an organization with no configured support address. Avoid force unwraps. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Optional types and optional binding.
- [The Swift Programming Language — Optional Chaining](https://docs.swift.org/latest/documentation/the-swift-programming-language/optionalchaining/) — Safe member access through optional values and nil propagation.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Optional types and absence of values.
- [Optional Chaining — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OptionalChaining.md) — Optional chaining and safe access through optional values.
