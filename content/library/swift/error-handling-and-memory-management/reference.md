# Error handling and memory management — Swift reference

## Scope and learning contract
Typed thrown errors, propagation and recovery, `Result`, ARC ownership, strong cycles, weak and unowned references, and exclusive access to memory. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
Swift represents recoverable failure through thrown errors and values such as `Result`; absence is a separate concept represented by an optional. Use `throws` when a caller should decide how to handle an operation failure. Automatic Reference Counting tracks strong references to class instances. A strong cycle keeps every object in the cycle alive; `weak` breaks the strong ownership edge and becomes nil when the instance is deallocated. `unowned` is appropriate only when the referenced object is guaranteed to outlive the reference.

## API and semantic contract
A throwing function declares that it can transfer control to an error handler. `try?` intentionally collapses an error to nil and therefore loses the specific failure; `try!` turns a thrown error into a trap. ARC is deterministic reference-count bookkeeping rather than a tracing garbage collector, but deinitialization timing should not be used as a general external side-effect scheduler. Swift’s exclusivity rules also reject conflicting simultaneous access to the same memory location.

## Worked example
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

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A text importer parses lines into integer records and reports the line number that failed. A session can also notify an observer; the observer reference is weak because the session should not own the observer’s lifetime. This keeps parse failure and object ownership as two separately reasoned contracts. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test empty and malformed input, multiple independent failure causes, retryable versus permanent errors, observer removal, object lifetime after dropping the final strong reference, and reentrant mutation. Watch for closures, delegates and parent-child relationships that create hidden retain cycles. Assert exact error cases and line numbers, test successful empty and non-empty imports according to the documented contract, and build a lifetime test that drops the last owner reference. Run memory diagnostics on supported target platforms and use concurrency tests or sanitizers where the behavior involves shared access. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Using `try?` when diagnostics are required; catching every error and pretending the operation succeeded; creating strong delegate cycles; using `unowned` for an object that may disappear earlier than expected; and treating ARC as proof that all resource lifetimes or concurrent memory accesses are safe. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Error Handling](https://docs.swift.org/latest/documentation/the-swift-programming-language/errorhandling/) — Throwing, catching and propagating errors.
- [The Swift Programming Language — Automatic Reference Counting](https://docs.swift.org/latest/documentation/the-swift-programming-language/automaticreferencecounting/) — Strong/weak/unowned references and reference cycles.
- [The Swift Programming Language — Memory Safety](https://docs.swift.org/latest/documentation/the-swift-programming-language/memorysafety/) — Memory access exclusivity and overlapping accesses.

These links are topic-specific starting locations, not a claim that every sentence in this record has been source-approved. Some Swift DocC pages require JavaScript to render their body in browser-based readers. An independent reviewer must inspect the canonical rendered section, check the exact claim-to-source relationship, confirm the selected Swift language mode and platform scope, and review licensing before publication.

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


## V75 official source mirror

The Swift book pages are published through Swift-DocC and their source is maintained by the official `swiftlang/swift-book` repository. The documentation reader could not render several DocC pages, so these source files are added as readable primary-source mirrors. The repository `main` branch currently identifies the book as Swift 6.4; the local specimen toolchain used by this project was Swift 6.2.1, so version-sensitive features must be reconciled before publication.

- [Error Handling — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md) — Error values, throw/try/catch and propagation.
- [Automatic Reference Counting — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AutomaticReferenceCounting.md) — Reference counting, strong/weak/unowned references and cycles.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
