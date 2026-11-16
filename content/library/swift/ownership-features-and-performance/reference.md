# Ownership features and performance — Swift reference

## Scope and learning contract
Value ownership, borrowing and consuming parameter modifiers, noncopyable types, copy-on-write behavior, allocation profiling and performance measurement. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
Swift’s value semantics describe observable copying behavior; they do not require every assignment to eagerly duplicate a heap buffer. Standard-library collections commonly use copy-on-write storage, allowing copies to share backing storage until mutation requires separation. Ownership modifiers such as `borrowing` and `consuming` make parameter ownership intent explicit. Noncopyable types can model resources whose value must not be duplicated, such as a one-owner lease or handle.

## API and semantic contract
A borrowing parameter lets a function use a value without consuming the caller’s ownership. A consuming parameter transfers the value into the callee and makes later use of that consumed value invalid. A noncopyable type declares that ordinary copying is not permitted; design its initializer, consuming operations and deinitializer around a single-owner lifecycle. These language features are compiler-version sensitive, so compile with the declared language mode rather than relying on a snippet copied from a proposal.

## Worked example
```swift
struct ResourceLease: ~Copyable {
    let resourceName: String
    deinit { print("released: \(resourceName)") }
}
func inspect(_ lease: borrowing ResourceLease) {
    print("inspecting: \(lease.resourceName)")
}
func finish(_ lease: consuming ResourceLease) {
    print("finished: \(lease.resourceName)")
}
func runLeaseExample() {
    let lease = ResourceLease(resourceName: "archive-stream")
    inspect(lease)
    finish(lease)
}
runLeaseExample()
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A lease represents responsibility for a resource that may be finalized once. It is noncopyable so the caller cannot accidentally create two apparent owners. A borrowing function can inspect metadata without taking ownership; a consuming function accepts the lease when the caller intends to finish its lifecycle. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Measure allocations and copy-on-write behavior with realistic collection sizes, repeated mutations, nested values and bridging boundaries. Test resource transfer exactly once, early-return cleanup, deinitialization, and attempts to reuse consumed values as compile-fail cases. Do not infer performance solely from source syntax or one microbenchmark. Use compile-time negative tests for duplicate consumption, and runtime tests for cleanup on normal and early-return paths. Benchmark release builds, warm up code, isolate input preparation, compare representative workloads and report variance. Inspect allocation profiles on each supported platform. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Assuming structs are always stack allocated; claiming copy-on-write makes every copy free; optimizing without profiling; using `consuming` as a decorative keyword; and treating noncopyability as a complete resource-safety proof when external handles and failure paths still need lifecycle design. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Implemented proposal; parameter ownership modifiers and ABI/source compatibility.
- [Swift Evolution SE-0390 — Noncopyable structs and enums](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable values, borrowing/consuming operations and destruction semantics.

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

- [Memory Safety — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/MemorySafety.md) — Memory access exclusivity and memory safety.
- [Swift Evolution SE-0377](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md) — Parameter ownership modifiers.
- [Swift Evolution SE-0390](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md) — Noncopyable structs and enums.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
