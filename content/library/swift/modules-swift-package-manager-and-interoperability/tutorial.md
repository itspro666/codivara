# Modules, Swift Package Manager and interoperability — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for modules, swift package manager and interoperability, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
A module is a unit of compilation and access control. A Swift package can contain multiple targets; targets compile source files into modules or test suites, and products expose selected targets to clients. A dependency requirement controls which versions SwiftPM may resolve, while the resolved package graph records the concrete selection. Interoperability imports foreign declarations into Swift but cannot erase the ownership, nullability, ABI and lifetime rules of the original interface. Swift interoperates with C and Objective-C APIs by default; C++ interoperability must be explicitly enabled for the relevant target, and only a supported subset of C++ language features is available. Treat that capability as an evolving compiler/build-system boundary and check the official interoperability status for the exact toolchain. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
```swift
public struct PriceQuote {
    public let amountInCents: Int
    public init(amountInCents: Int) {
        self.amountInCents = amountInCents
    }
}
public func totalCents(for quotes: [PriceQuote]) -> Int {
    quotes.reduce(0) { partial, quote in
        partial + quote.amountInCents
    }
}
let cart = [PriceQuote(amountInCents: 450), PriceQuote(amountInCents: 725)]
print(totalCents(for: cart))
```

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A package exposes a small pricing library and keeps parsing helpers internal. The package product is the client-facing entry point; tests belong in a test target rather than the shipping library target. The code sample demonstrates a public value and function, while the tutorial walks through the manifest that makes them available as a product. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Build a clean checkout without local artifacts, resolve from the recorded dependency state, and test the public API from a separate client target. For foreign calls, test null pointers, buffer lengths, ownership transfer, callback lifetime, thread assumptions and error conventions. Test each supported platform because a module map or system library can be platform-specific. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Putting all source into one target; depending on implementation details of a transitive package; using broad version ranges without release review; exposing internal types through public signatures; treating imported C pointers as automatically safe; and mixing Swift and C-family files in a target where the package manager forbids that combination. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add a C system-library target with a module map. Document which side owns each pointer and how an error is surfaced. Do not add a C++ dependency unless the target and interoperability requirements have been specified. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [Swift Package Manager — Package Manager Documentation](https://docs.swift.org/swiftpm/documentation/packagemanager/) — Packages, targets and module structure.
- [Swift.org — C++ Interoperability](https://www.swift.org/documentation/cxx-interop/) — C++ API import/export and interop constraints; C/Objective-C interop is supported by default.
- [Swift Package Manager — Module Maps](https://docs.swift.org/main/documentation/packagemanagerdocs/modulemaps/) — Module maps for C and C++ headers.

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
- [Swift C++ interoperability guide](https://www.swift.org/documentation/cxx-interop) — Supported Swift/C++ interoperability model.
