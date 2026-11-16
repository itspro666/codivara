# Protocols, extensions and protocol-oriented design — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for protocols, extensions and protocol-oriented design, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
A protocol describes capabilities a conforming type promises to provide. An extension can add functionality to an existing type or provide default implementations for protocol requirements. Protocol-oriented design composes capabilities instead of requiring every concept to live in an inheritance tree. A protocol extension method that is not a protocol requirement can be statically selected in generic contexts; this matters when a caller expects a conformer-specific implementation to override a default. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A fare can report an amount in minor currency units. A `Costed` protocol captures the read-only capability, and an extension supplies a standard display string. Other types can conform without inheriting from a base class. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test calls through a concrete value, a generic constraint and an existential `any` value. Check which implementation is selected and whether associated types are hidden or bound. Do not add a protocol solely to rename one function; the abstraction should represent a meaningful capability or extension point. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Treating protocol extensions as class inheritance; assuming every extension method dispatches dynamically; creating large protocols with unrelated requirements; using `any P` where a generic `T: P` is needed to preserve a concrete associated type; and assuming a default implementation is always the best behavior for every conformer. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Introduce a `Refundable` capability with a separate policy. Compose it with `Costed` only for products that satisfy both rules. Explain whether the calculation belongs in a protocol requirement or a constrained extension. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Protocols](https://docs.swift.org/latest/documentation/the-swift-programming-language/protocols/) — Protocol requirements, conformance and extensions.
- [The Swift Programming Language — Extensions](https://docs.swift.org/latest/documentation/the-swift-programming-language/extensions/) — Extensions and protocol conformance extensions.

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

- [Protocols — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Protocols.md) — Protocol requirements, conformance and protocol extensions.
- [Extensions — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md) — Extensions, computed properties, methods and conformance.
