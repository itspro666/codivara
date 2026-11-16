# Error handling and memory management — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about error handling and memory management beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
Why is `weak` usually appropriate for a delegate reference, and why is `unowned` not simply a faster version of weak?

### Model answer
A delegate is commonly an observer rather than an owner, so a weak reference avoids a cycle and tolerates the observer disappearing. Weak references become nil and must be handled. An unowned reference assumes a lifetime guarantee; violating it can trap. Choose based on the ownership invariant, not micro-optimization.

## Code-reading exercise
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

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Using `try?` when diagnostics are required; catching every error and pretending the operation succeeded; creating strong delegate cycles; using `unowned` for an object that may disappear earlier than expected; and treating ARC as proof that all resource lifetimes or concurrent memory accesses are safe. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A text importer parses lines into integer records and reports the line number that failed. A session can also notify an observer; the observer reference is weak because the session should not own the observer’s lifetime. This keeps parse failure and object ownership as two separately reasoned contracts.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a duplicate-record error case and decide whether parsing should stop at the first invalid line or collect all errors. Create a test observer, detach it, then verify session operation still succeeds with no observer. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Error Handling](https://docs.swift.org/latest/documentation/the-swift-programming-language/errorhandling/) — Throwing, catching and propagating errors.
- [The Swift Programming Language — Automatic Reference Counting](https://docs.swift.org/latest/documentation/the-swift-programming-language/automaticreferencecounting/) — Strong/weak/unowned references and reference cycles.
- [The Swift Programming Language — Memory Safety](https://docs.swift.org/latest/documentation/the-swift-programming-language/memorysafety/) — Memory access exclusivity and overlapping accesses.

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

- [Error Handling — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md) — Error values, throw/try/catch and propagation.
- [Automatic Reference Counting — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AutomaticReferenceCounting.md) — Reference counting, strong/weak/unowned references and cycles.
