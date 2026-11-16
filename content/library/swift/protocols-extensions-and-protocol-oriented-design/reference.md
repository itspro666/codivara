# Protocols, extensions and protocol-oriented design — Swift reference

## Scope and learning contract
Protocol requirements, conformance, protocol extensions, default implementations, composition, associated-type constraints and the distinction between generic and existential use. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
A protocol describes capabilities a conforming type promises to provide. An extension can add functionality to an existing type or provide default implementations for protocol requirements. Protocol-oriented design composes capabilities instead of requiring every concept to live in an inheritance tree. A protocol extension method that is not a protocol requirement can be statically selected in generic contexts; this matters when a caller expects a conformer-specific implementation to override a default.

## API and semantic contract
A protocol requirement forms part of the conformance contract. A default implementation can satisfy a requirement, while a same-named method that is not declared as a requirement does not create dynamic override behavior merely because the conforming type declares it. Constrained extensions make operations available only when their generic constraints hold. Protocol composition expresses that a value must satisfy multiple independent capabilities.

## Worked example
```swift
protocol Costed {
    var amountInCents: Int { get }
}
extension Costed {
    var displayAmount: String {
        "\(amountInCents / 100) dollars and \(amountInCents % 100) cents"
    }
}
struct Fare: Costed {
    let amountInCents: Int
}
let fare = Fare(amountInCents: 1275)
print(fare.displayAmount)
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A fare can report an amount in minor currency units. A `Costed` protocol captures the read-only capability, and an extension supplies a standard display string. Other types can conform without inheriting from a base class. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test calls through a concrete value, a generic constraint and an existential `any` value. Check which implementation is selected and whether associated types are hidden or bound. Do not add a protocol solely to rename one function; the abstraction should represent a meaningful capability or extension point. Test the conformance through the concrete type, a generic function and an existential value. Add a conformer that overrides a requirement and another that defines only an extension-only method; assert the intended dispatch behavior explicitly. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Treating protocol extensions as class inheritance; assuming every extension method dispatches dynamically; creating large protocols with unrelated requirements; using `any P` where a generic `T: P` is needed to preserve a concrete associated type; and assuming a default implementation is always the best behavior for every conformer. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Protocols](https://docs.swift.org/latest/documentation/the-swift-programming-language/protocols/) — Protocol requirements, conformance and extensions.
- [The Swift Programming Language — Extensions](https://docs.swift.org/latest/documentation/the-swift-programming-language/extensions/) — Extensions and protocol conformance extensions.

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

- [Protocols — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Protocols.md) — Protocol requirements, conformance and protocol extensions.
- [Extensions — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md) — Extensions, computed properties, methods and conformance.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
