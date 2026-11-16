# Generics, associated types and opaque types — Swift reference

## Scope and learning contract
Generic functions and types, constraints, associated types, `some` opaque types, `any` existential types, and preserving type relationships in reusable APIs. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
Generics parameterize code over types while retaining a concrete type relationship at compile time. Constraints state the operations a generic algorithm may use. A protocol associated type lets each conformer choose a related type. An opaque result type (`some P`) hides the concrete type chosen by the implementation while preserving one underlying type identity for the declaration. An existential (`any P`) stores a value whose concrete conforming type can vary at runtime.

## API and semantic contract
A generic function can express relationships such as returning the same element type that it receives. Associated-type constraints can connect input and output types across a protocol. Opaque result declarations hide implementation details but must produce one underlying type for a given declaration and generic substitution. Existentials provide runtime flexibility but may erase relationships the caller needs; some protocols with associated types require primary associated-type constraints or another way to bind those relationships.

## Worked example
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

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A page source loads a page of items. The source chooses the item type, while a generic consumer retains that type in its result. This is a natural associated-type relationship: each source has an `Item`, and the generic function returns that exact associated item type. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test empty generic collections, multiple conforming types, incompatible associated-type pairs and APIs where a concrete type must be preserved across multiple calls. Check whether existential erasure is intentional and whether type erasure has performance or allocation implications for the specific design. Build multiple page sources with different item types. Confirm that the generic operation works for each without casts. Add compile-time negative examples for mismatched types, and separately test runtime behavior for empty pages and invalid page indexes. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Adding constraints that the algorithm does not need; using `Any` or broad existentials when a generic parameter expresses a relationship more clearly; expecting `some` to mean any type can be returned on each branch; and erasing associated-type information before the caller has finished using it. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Generics](https://docs.swift.org/latest/documentation/the-swift-programming-language/generics/) — Generic functions/types, constraints and associated types.
- [The Swift Programming Language — Opaque and Boxed Protocol Types](https://docs.swift.org/latest/documentation/the-swift-programming-language/opaquetypes/) — Opaque result types and boxed protocol types.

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

- [Generics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Generics.md) — Generic functions/types, constraints and associated types.
- [Opaque Types — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OpaqueTypes.md) — Opaque result types and type identity.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
