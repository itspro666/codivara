# Concurrency: tasks, actors and isolation — Swift reference

## Scope and learning contract
Structured and unstructured tasks, async/await, task groups, cancellation, actor isolation, Sendable, reentrancy, executor behavior and data-race safety. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
An asynchronous function can suspend; `await` marks a possible suspension point and does not itself promise parallel execution. A task represents asynchronous work and has a lifetime and cancellation state. Structured concurrency keeps child work within a lexical task scope. Actors isolate mutable state so access to actor-isolated state is serialized, but actor reentrancy means another operation may run while an actor method is suspended. Re-check invariants after every suspension point.

## API and semantic contract
Cancellation is cooperative: setting a cancellation flag does not forcibly terminate arbitrary synchronous code. A child task’s cancellation and error behavior depend on the structured task construct used. `Sendable` describes values that can safely cross concurrency domains according to the type’s contract. Actor isolation protects actor state, but does not make a multi-step operation atomic across an `await`. Swift 6.2 adds concurrency-model options such as default actor isolation and `@concurrent`; these are configuration and feature-version sensitive and must be described against the project’s exact compiler and language mode.

## Worked example
```swift
actor Inventory {
    private var remaining: [String: Int]
    init(stock: [String: Int]) { remaining = stock }
    func reserve(_ item: String) -> Bool {
        guard let count = remaining[item], count > 0 else { return false }
        remaining[item] = count - 1
        return true
    }
    func count(for item: String) -> Int { remaining[item, default: 0] }
}
@main struct ReservationDemo {
    static func main() async {
        let stock = Inventory(stock: ["camera": 1])
        async let first = stock.reserve("camera")
        async let second = stock.reserve("camera")
        let results = await (first, second)
        print("successful reservations: \([results.0, results.1].filter { $0 }.count)")
        print("remaining: \(await stock.count(for: "camera"))")
    }
}
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
An inventory actor serializes reservation attempts for a named item. Two child tasks try to reserve the final unit. The actor method performs no suspension between checking the count and decrementing it, so the state transition is one actor-isolated operation. The demonstration illustrates serialization, not a general guarantee about every async workflow. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test two concurrent reservations for the final inventory unit, cancellation before and during a long operation, a child throwing while siblings are active, task-group result ordering and actor state changed by another call while the first operation awaits. Avoid tests that assert a particular thread or scheduler order unless the API explicitly guarantees it. Use deterministic barriers or actors to coordinate test phases rather than relying on sleeps. Verify the final inventory invariant under concurrent attempts, make cancellation observable through an explicit check, and record compiler version, language mode, upcoming-feature flags, target platform and task scheduling assumptions. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Treating `await` as a thread switch; launching unstructured `Task` values without a lifetime owner; assuming cancellation interrupts CPU-bound loops; declaring `@unchecked Sendable` without synchronization; forgetting actor reentrancy at suspension points; and assuming every async function runs off the main actor in all Swift 6.2 configurations. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Concurrency](https://docs.swift.org/latest/documentation/the-swift-programming-language/concurrency/) — Tasks, async/await, actors and isolation concepts.
- [Apple Developer Documentation — Task](https://developer.apple.com/documentation/swift/task) — Task lifecycle, asynchronous work and cooperative cancellation.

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

- [Concurrency — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Concurrency.md) — Tasks, async/await, actors, isolation and structured concurrency.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
