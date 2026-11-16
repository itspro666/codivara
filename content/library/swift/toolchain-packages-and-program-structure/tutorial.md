# Toolchain, packages and program structure — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for toolchain, packages and program structure, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
The compiler, standard library, runtime, SDK and package manager are related but distinct parts of a Swift development environment. `swift --version` reports the selected toolchain; the manifest tools-version sets the minimum SwiftPM manifest compatibility understood by the package. A target platform and SDK affect which APIs and conditional branches are available. Reproducible builds require these inputs to be recorded rather than inferred from a developer’s editor. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A command-line tool reports which compiler family and operating system it was built with. Conditional compilation can select platform-specific implementation, but it does not establish that every deployment target supports every API used in that branch. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test on a clean checkout, with and without network access when dependency resolution is relevant, and on each supported operating system and architecture. Check conditional-compilation branches, minimum deployment targets, toolchain mismatch, missing system packages and stale generated artifacts. Keep secrets and machine-local paths out of package manifests and source control. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Confusing the `swift-tools-version` declaration with the exact compiler version; assuming a successful build on Linux validates an Apple platform; checking in absolute paths; relying on transitive dependencies without declaring direct usage; and using compiler conditionals to conceal unsupported APIs without testing each branch. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Create a command-line package with a reusable library target and unit tests. Add one conditional compilation branch for Linux and one for Darwin, then verify both with appropriate toolchains rather than assuming one host can validate both branches. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [Swift.org — The Swift Programming Language](https://www.swift.org/documentation/tspl/) — Authoritative book overview: A Swift Tour, language guide and language reference.
- [Swift Package Manager — Getting started](https://docs.swift.org/swiftpm/documentation/packagemanager/) — Package manifest, targets and dependency workflow; confirm the tool version in the project.

Use the canonical source pages to verify terminology and language-version details. The links are research pointers only; exact claim-to-source and licensing checks remain open.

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
