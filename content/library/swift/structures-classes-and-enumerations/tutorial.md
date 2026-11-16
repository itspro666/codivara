# Structures, classes and enumerations — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for structures, classes and enumerations, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
A structure is a value type: assigning it to another variable gives that variable an independent value, subject to the type’s stored-property semantics. A class instance has identity and reference semantics: multiple references can observe the same instance. Enumerations model a closed set of alternatives and can carry associated data for each case. Choose a type by the domain’s identity and mutation requirements, not by habit. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A parcel has a tracking identifier and a delivery state. The parcel value is modeled as a struct because copies represent independent snapshots. Delivery state is an enum because exactly one status is active; the in-transit case carries a carrier reference rather than separate optional fields that could contradict one another. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test copied structs after mutation, two references to the same class instance, initialization with invalid combinations, every enum case, and associated-value boundary data. Think about subclassing only when a subtype can preserve the base type’s invariants. A `default` branch can conceal a newly introduced enum case during future maintenance. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Choosing a class only to mutate a value; expecting a struct copy to share later mutations; using several Boolean flags for mutually exclusive states; creating invalid state combinations with unrelated optionals; and using inheritance where composition or a protocol would be easier to reason about. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add a returned parcel state carrying a return authorization code. Write a transition function that rejects a direct transition from queued to returned and explain whether this behavior belongs on the enum, the parcel value or a separate domain service. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Structures and Classes](https://docs.swift.org/swift-book/LanguageGuide/ClassesAndStructures.html) — Value types, reference types, properties, methods and initialization.
- [The Swift Programming Language — Enumerations](https://docs.swift.org/latest/documentation/the-swift-programming-language/enumerations/) — Enumeration cases and associated values.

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

- [Classes and Structures — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md) — Value types, reference types, identity and inheritance.
- [Enumerations — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Enumerations.md) — Enumeration cases, associated values and pattern matching.
