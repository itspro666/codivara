# Control flow, functions and closures — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about control flow, functions and closures beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
When is a closure a better abstraction than a protocol-based strategy, and when does storing a closure create a lifecycle problem?

### Model answer
A closure is compact for a small, local behavior with a narrow signature. A protocol can give behavior a named type, multiple requirements, documentation and a richer conformance boundary. A stored escaping closure can retain captured objects longer than expected; inspect the ownership graph and use a weak capture only when the intended behavior is to allow the captured object to disappear.

## Code-reading exercise
```swift
func billableMinutes(_ sessions: [Int], minimum: Int) -> Int {
    let billable = sessions.filter { $0 >= minimum }
    return billable.reduce(0, +)
}
let durations = [12, 4, 25, 18]
print("billable minutes: \(billableMinutes(durations, minimum: 10))")
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Using `forEach` when early exit is needed; hiding complex control flow in deeply nested ternaries; forgetting external parameter labels; creating accidental retain cycles with escaping closures; assuming closure execution order from an API that does not promise it; and putting side effects inside a transform that is expected to be pure. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A billing routine receives session durations, excludes sessions below a billable threshold, and sums the remaining minutes. Its contract should specify whether negative durations are rejected, whether the threshold is inclusive, and whether the operation is pure. The example uses filter and reduce to keep selection and aggregation visible.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a maximum billable-minute limit. Decide whether values above the limit should be clamped, rejected or split into multiple invoices. Implement the rule in a separately named function and make the error or result contract explicit. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Control Flow](https://docs.swift.org/latest/documentation/the-swift-programming-language/controlflow/) — Conditional and loop control flow.
- [The Swift Programming Language — Functions](https://docs.swift.org/latest/documentation/the-swift-programming-language/functions/) — Function declarations, parameters and return types.
- [The Swift Programming Language — Closures](https://docs.swift.org/latest/documentation/the-swift-programming-language/closures/) — Closure expressions, capture lists and escaping closures.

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

- [Control Flow — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ControlFlow.md) — Branches, loops, early exits and defer.
- [Functions — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Functions.md) — Function declarations, parameters, return values and throwing functions.
- [Closures — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Closures.md) — Closure expressions, capture lists and escaping closures.
