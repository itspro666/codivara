# Generics, associated types and opaque types — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for generics, associated types and opaque types, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
Generics parameterize code over types while retaining a concrete type relationship at compile time. Constraints state the operations a generic algorithm may use. A protocol associated type lets each conformer choose a related type. An opaque result type (`some P`) hides the concrete type chosen by the implementation while preserving one underlying type identity for the declaration. An existential (`any P`) stores a value whose concrete conforming type can vary at runtime. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
```swift
protocol PageSource {
    associatedtype Item
    func loadPage(_ index: Int) -> [Item]
}
struct MemoryPageSource<Element>: PageSource {
    let pages: [[Element]]
    func loadPage(_ index: Int) -> [Element] {
        guard pages.indices.contains(index) else { return [] }
        return pages[index]
    }
}
func firstPage<S: PageSource>(from source: S) -> [S.Item] {
    source.loadPage(0)
}
let source = MemoryPageSource(pages: [["alpha", "beta"]])
print(firstPage(from: source))
```

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A page source loads a page of items. The source chooses the item type, while a generic consumer retains that type in its result. This is a natural associated-type relationship: each source has an `Item`, and the generic function returns that exact associated item type. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test empty generic collections, multiple conforming types, incompatible associated-type pairs and APIs where a concrete type must be preserved across multiple calls. Check whether existential erasure is intentional and whether type erasure has performance or allocation implications for the specific design. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Adding constraints that the algorithm does not need; using `Any` or broad existentials when a generic parameter expresses a relationship more clearly; expecting `some` to mean any type can be returned on each branch; and erasing associated-type information before the caller has finished using it. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add an associated `Cursor` type and a method that loads the next page. State which same-type constraints are required so a cursor from one source cannot accidentally be used with another source. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Generics](https://docs.swift.org/latest/documentation/the-swift-programming-language/generics/) — Generic functions/types, constraints and associated types.
- [The Swift Programming Language — Opaque and Boxed Protocol Types](https://docs.swift.org/latest/documentation/the-swift-programming-language/opaquetypes/) — Opaque result types and boxed protocol types.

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

- [Generics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Generics.md) — Generic functions/types, constraints and associated types.
- [Opaque Types — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OpaqueTypes.md) — Opaque result types and type identity.
