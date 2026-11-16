# Constants, variables and basic types — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for constants, variables and basic types, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
A declaration binds a name to a value and a static type. Prefer `let` for values that should not change after initialization; use `var` only when the program genuinely needs reassignment. Type inference derives a concrete type from the initializer, but inference does not make a value dynamically typed. A later assignment must still satisfy the original declared type. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
```swift
let seatLimit: Int = 8
var occupiedSeats = 3
occupiedSeats += 2
let openSeats = seatLimit - occupiedSeats
print("open seats: \(openSeats)")
```

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A seat-allocation service receives a capacity and an occupied count. The type system prevents passing a String where an Int is required, but it does not prove that capacity is positive or occupied is nonnegative. Those are domain invariants and need explicit validation at the boundary. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test empty strings, whitespace, signed and unsigned-looking input, leading zeros, values at Int.min and Int.max, values just outside the representable range, zero denominators, and floating-point values such as NaN or infinity when numeric data comes from outside the process. Do not use a floating-point value for money merely because it prints with two decimals. Parse and validate external values before applying business rules. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Using `var` by default hides which values are intended to change; assuming inferred types can change after assignment; treating `Double` as decimal currency; force-converting untrusted text; confusing a string representation with serialization; and using arithmetic without an overflow policy. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Extend the seat example with a function that rejects negative capacity, negative occupancy, and occupancy greater than capacity. Add tests for exactly-full capacity and zero capacity. Explain why the compiler cannot enforce those business constraints from the Int type alone. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Constants, variables, type inference, basic types and optionals.
- [The Swift Programming Language — Basic Operators](https://docs.swift.org/latest/documentation/the-swift-programming-language/basicoperators/) — Arithmetic, comparison, logical and overflow operators.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Constants, variables, built-in types, type safety and inference.
