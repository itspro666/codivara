# Ownership features and performance — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for ownership features and performance, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
Swift’s value semantics describe observable copying behavior; they do not require every assignment to eagerly duplicate a heap buffer. Standard-library collections commonly use copy-on-write storage, allowing copies to share backing storage until mutation requires separation. Ownership modifiers such as `borrowing` and `consuming` make parameter ownership intent explicit. Noncopyable types can model resources whose value must not be duplicated, such as a one-owner lease or handle. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A lease represents responsibility for a resource that may be finalized once. It is noncopyable so the caller cannot accidentally create two apparent owners. A borrowing function can inspect metadata without taking ownership; a consuming function accepts the lease when the caller intends to finish its lifecycle. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Measure allocations and copy-on-write behavior with realistic collection sizes, repeated mutations, nested values and bridging boundaries. Test resource transfer exactly once, early-return cleanup, deinitialization, and attempts to reuse consumed values as compile-fail cases. Do not infer performance solely from source syntax or one microbenchmark. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Assuming structs are always stack allocated; claiming copy-on-write makes every copy free; optimizing without profiling; using `consuming` as a decorative keyword; and treating noncopyability as a complete resource-safety proof when external handles and failure paths still need lifecycle design. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add a `borrowing` inspection method and a consuming close operation to the lease. Create a compile-fail example that tries to close the same lease twice and explain why the compiler error is part of the type’s safety contract. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Implemented proposal; parameter ownership modifiers and ABI/source compatibility.
- [Swift Evolution SE-0390 — Noncopyable structs and enums](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable values, borrowing/consuming operations and destruction semantics.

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

- [Memory Safety — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/MemorySafety.md) — Memory access exclusivity and memory safety.
- [Swift Evolution SE-0377](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Parameter ownership modifiers.
- [Swift Evolution SE-0390](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable structs and enums.
