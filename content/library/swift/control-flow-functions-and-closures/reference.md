# Control flow, functions and closures — Swift reference

## Scope and learning contract
Conditional execution, iteration, function signatures, argument labels, return values, early exits, closure expressions, higher-order collection operations and closure capture. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
Control flow describes which statements execute and in what order. A function packages behavior behind a typed input/output contract; external labels form part of the call-site API. A closure is a value containing executable behavior and, when necessary, captured context. `map` transforms each element, `filter` selects elements, and `reduce` combines them; choose these by intent rather than compressing code into a clever chain.

## API and semantic contract
A non-throwing function communicates failure only through its declared return shape or another documented effect. A throwing function adds an explicit error path. A closure parameter may be nonescaping by default; APIs that retain or schedule a closure need an escaping contract. Capture semantics matter when a closure outlives the current stack frame. Value captures snapshot selected values at closure creation, while reference captures can observe later mutation.

## Worked example
```swift
func billableMinutes(_ sessions: [Int], minimum: Int) -> Int {
    let billable = sessions.filter { $0 >= minimum }
    return billable.reduce(0, +)
}
let durations = [12, 4, 25, 18]
print("billable minutes: \(billableMinutes(durations, minimum: 10))")
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A billing routine receives session durations, excludes sessions below a billable threshold, and sums the remaining minutes. Its contract should specify whether negative durations are rejected, whether the threshold is inclusive, and whether the operation is pure. The example uses filter and reduce to keep selection and aggregation visible. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
For loops and collection transforms, test empty collections and one-element collections. For functions, test each branch, invalid inputs, repeated invocation and side-effect ordering. For closures, test whether the closure is stored, invoked synchronously, called more than once, or executed after the caller returns. Recursive functions also need depth and termination analysis. Use table-driven cases for empty input, all filtered out, all retained, threshold equality and mixed values. Test closure invocation count and capture behavior separately from the result of the collection algorithm. Check integer overflow policy if the aggregate can grow beyond Int.max. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Using `forEach` when early exit is needed; hiding complex control flow in deeply nested ternaries; forgetting external parameter labels; creating accidental retain cycles with escaping closures; assuming closure execution order from an API that does not promise it; and putting side effects inside a transform that is expected to be pure. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Control Flow](https://docs.swift.org/latest/documentation/the-swift-programming-language/controlflow/) — Conditional and loop control flow.
- [The Swift Programming Language — Functions](https://docs.swift.org/latest/documentation/the-swift-programming-language/functions/) — Function declarations, parameters and return types.
- [The Swift Programming Language — Closures](https://docs.swift.org/latest/documentation/the-swift-programming-language/closures/) — Closure expressions, capture lists and escaping closures.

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

- [Control Flow — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ControlFlow.md) — Branches, loops, early exits and defer.
- [Functions — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Functions.md) — Function declarations, parameters, return values and throwing functions.
- [Closures — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Closures.md) — Closure expressions, capture lists and escaping closures.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
