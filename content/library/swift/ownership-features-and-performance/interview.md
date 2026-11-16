# Ownership features and performance — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about ownership features and performance beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
A team claims replacing a reference type with a struct guarantees zero allocations. How would you challenge and measure that claim?

### Model answer
A struct expresses value semantics, not a mandatory storage location. Its fields may contain references or allocate storage; collection values can share backing buffers; optimization and ABI details influence allocation. Define the actual performance goal, profile release builds on target platforms and compare behavior with tests that preserve identical semantics.

## Code-reading exercise
```swift
struct ResourceLease: ~Copyable {
    let resourceName: String
    deinit { print("released: \(resourceName)") }
}
func inspect(_ lease: borrowing ResourceLease) {
    print("inspecting: \(lease.resourceName)")
}
func finish(_ lease: consuming ResourceLease) {
    print("finished: \(lease.resourceName)")
}
func runLeaseExample() {
    let lease = ResourceLease(resourceName: "archive-stream")
    inspect(lease)
    finish(lease)
}
runLeaseExample()
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Assuming structs are always stack allocated; claiming copy-on-write makes every copy free; optimizing without profiling; using `consuming` as a decorative keyword; and treating noncopyability as a complete resource-safety proof when external handles and failure paths still need lifecycle design. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A lease represents responsibility for a resource that may be finalized once. It is noncopyable so the caller cannot accidentally create two apparent owners. A borrowing function can inspect metadata without taking ownership; a consuming function accepts the lease when the caller intends to finish its lifecycle.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a `borrowing` inspection method and a consuming close operation to the lease. Create a compile-fail example that tries to close the same lease twice and explain why the compiler error is part of the type’s safety contract. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Implemented proposal; parameter ownership modifiers and ABI/source compatibility.
- [Swift Evolution SE-0390 — Noncopyable structs and enums](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable values, borrowing/consuming operations and destruction semantics.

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

- [Memory Safety — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/MemorySafety.md) — Memory access exclusivity and memory safety.
- [Swift Evolution SE-0377](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Parameter ownership modifiers.
- [Swift Evolution SE-0390](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable structs and enums.
