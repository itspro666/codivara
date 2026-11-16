# Error handling and memory management — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for error handling and memory management, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
Swift represents recoverable failure through thrown errors and values such as `Result`; absence is a separate concept represented by an optional. Use `throws` when a caller should decide how to handle an operation failure. Automatic Reference Counting tracks strong references to class instances. A strong cycle keeps every object in the cycle alive; `weak` breaks the strong ownership edge and becomes nil when the instance is deallocated. `unowned` is appropriate only when the referenced object is guaranteed to outlive the reference. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
```swift
enum ImportError: Error {
    case emptyInput
    case invalidInteger(line: Int)
}
func parseRecords(_ lines: [String]) throws -> [Int] {
    guard !lines.isEmpty else { throw ImportError.emptyInput }
    return try lines.enumerated().map { index, text in
        guard let value = Int(text) else {
            throw ImportError.invalidInteger(line: index + 1)
        }
        return value
    }
}
do {
    print(try parseRecords(["14", "27", "35"]))
} catch {
    print("Import failed: \(error)")
}
```

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A text importer parses lines into integer records and reports the line number that failed. A session can also notify an observer; the observer reference is weak because the session should not own the observer’s lifetime. This keeps parse failure and object ownership as two separately reasoned contracts. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test empty and malformed input, multiple independent failure causes, retryable versus permanent errors, observer removal, object lifetime after dropping the final strong reference, and reentrant mutation. Watch for closures, delegates and parent-child relationships that create hidden retain cycles. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Using `try?` when diagnostics are required; catching every error and pretending the operation succeeded; creating strong delegate cycles; using `unowned` for an object that may disappear earlier than expected; and treating ARC as proof that all resource lifetimes or concurrent memory accesses are safe. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add a duplicate-record error case and decide whether parsing should stop at the first invalid line or collect all errors. Create a test observer, detach it, then verify session operation still succeeds with no observer. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Error Handling](https://docs.swift.org/latest/documentation/the-swift-programming-language/errorhandling/) — Throwing, catching and propagating errors.
- [The Swift Programming Language — Automatic Reference Counting](https://docs.swift.org/latest/documentation/the-swift-programming-language/automaticreferencecounting/) — Strong/weak/unowned references and reference cycles.
- [The Swift Programming Language — Memory Safety](https://docs.swift.org/latest/documentation/the-swift-programming-language/memorysafety/) — Memory access exclusivity and overlapping accesses.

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

- [Error Handling — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md) — Error values, throw/try/catch and propagation.
- [Automatic Reference Counting — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AutomaticReferenceCounting.md) — Reference counting, strong/weak/unowned references and cycles.
