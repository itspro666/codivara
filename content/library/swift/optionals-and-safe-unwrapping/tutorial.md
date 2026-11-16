# Optionals and safe unwrapping — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for optionals and safe unwrapping, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
`T?` represents either a value of T or no value. It is not a nullable pointer in the C sense and it is not a promise that a value will eventually arrive. Pattern matching, `if let`, `guard let`, optional chaining and nil coalescing make absence visible at the point where it is handled. Keep absence distinct from invalid input and from a failed operation when those states have different meanings. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A profile service supplies an optional display name and optional contact address. A user without a display name can receive a fallback greeting, but the service should not silently convert a missing contact address into a valid address. The example keeps those decisions separate. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test nil, present-but-empty strings, malformed email-like text, whitespace-only content and nested optional results. Distinguish a missing profile field from a profile lookup that failed, and from a profile that exists but violates validation. Avoid `!` on data received from network, storage, JSON, UI state or a foreign-language boundary. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Force-unwrapping because a value was non-nil in one test; using `??` to bury a domain error; confusing `map` with `flatMap`; nesting multiple `if let` blocks where `guard` would state preconditions more clearly; and returning nil for unrelated failure causes without documenting the loss of information. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Change the profile model to include an optional organization with an optional support address. Return a typed result that differentiates no organization from an organization with no configured support address. Avoid force unwraps. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Optional types and optional binding.
- [The Swift Programming Language — Optional Chaining](https://docs.swift.org/latest/documentation/the-swift-programming-language/optionalchaining/) — Safe member access through optional values and nil propagation.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Optional types and absence of values.
- [Optional Chaining — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OptionalChaining.md) — Optional chaining and safe access through optional values.
