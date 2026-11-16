# Toolchain, packages and program structure — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about toolchain, packages and program structure beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
Why can a package manifest’s tools-version be lower than the compiler actually used in CI, and what should a release record capture?

### Model answer
The tools-version declares the minimum manifest compatibility and available package-description API level; it does not pin the compiler used for a build. A release record should capture the actual compiler/toolchain, language mode, package tools version, target triple, SDK/deployment target, resolved dependencies and build/test commands.

## Code-reading exercise
```swift
#if compiler(>=6.0)
let compilerFamily = "Swift 6 or newer"
#else
let compilerFamily = "Earlier than Swift 6"
#endif
#if os(Linux)
let hostPlatform = "Linux"
#elseif os(macOS)
let hostPlatform = "macOS"
#else
let hostPlatform = "Other platform"
#endif
print("\(compilerFamily) on \(hostPlatform)")
```

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Confusing the `swift-tools-version` declaration with the exact compiler version; assuming a successful build on Linux validates an Apple platform; checking in absolute paths; relying on transitive dependencies without declaring direct usage; and using compiler conditionals to conceal unsupported APIs without testing each branch. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A command-line tool reports which compiler family and operating system it was built with. Conditional compilation can select platform-specific implementation, but it does not establish that every deployment target supports every API used in that branch.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Create a command-line package with a reusable library target and unit tests. Add one conditional compilation branch for Linux and one for Darwin, then verify both with appropriate toolchains rather than assuming one host can validate both branches. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [Swift.org — The Swift Programming Language](https://www.swift.org/documentation/tspl/) — Authoritative book overview: A Swift Tour, language guide and language reference.
- [Swift Package Manager — Getting started](https://docs.swift.org/swiftpm/documentation/packagemanager/) — Package manifest, targets and dependency workflow; confirm the tool version in the project.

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

- [Swift Package Manager source repository](https://github.com/swiftlang/swift-package-manager) — Package manifest, package graph, targets and products.
- [Swift Book source repository](https://github.com/swiftlang/swift-book) — Official source repository for The Swift Programming Language book.
