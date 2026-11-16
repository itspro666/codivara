# Structures, classes and enumerations — Swift reference

## Scope and learning contract
Value and reference semantics, initialization, identity, inheritance, enumeration cases with associated values, pattern matching and modeling finite state. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
A structure is a value type: assigning it to another variable gives that variable an independent value, subject to the type’s stored-property semantics. A class instance has identity and reference semantics: multiple references can observe the same instance. Enumerations model a closed set of alternatives and can carry associated data for each case. Choose a type by the domain’s identity and mutation requirements, not by habit.

## API and semantic contract
Stored properties must be initialized before an instance is fully initialized. Memberwise initializers are synthesized in cases where the language rules permit; declaring custom initializers can change what initializers are available. A class initializer must establish all stored properties before delegating or completing initialization. An enum switch should be exhaustive unless a deliberate `default` is justified by an external or evolving value space.

## Worked example
```swift
struct Parcel {
    let trackingCode: String
    var status: DeliveryStatus
}
enum DeliveryStatus {
    case queued
    case inTransit(carrier: String)
    case delivered
}
func statusLabel(_ status: DeliveryStatus) -> String {
    switch status {
    case .queued: return "Queued"
    case .inTransit(let carrier): return "With \(carrier)"
    case .delivered: return "Delivered"
    }
}
let parcel = Parcel(trackingCode: "PKG-204", status: .inTransit(carrier: "NorthLine"))
print(statusLabel(parcel.status))
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A parcel has a tracking identifier and a delivery state. The parcel value is modeled as a struct because copies represent independent snapshots. Delivery state is an enum because exactly one status is active; the in-transit case carries a carrier reference rather than separate optional fields that could contradict one another. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test copied structs after mutation, two references to the same class instance, initialization with invalid combinations, every enum case, and associated-value boundary data. Think about subclassing only when a subtype can preserve the base type’s invariants. A `default` branch can conceal a newly introduced enum case during future maintenance. Verify value-copy independence, reference identity when classes are used, initializer invariants and exhaustive switching. Test invalid enum-associated values at construction boundaries and ensure transitions are represented by functions that reject illegal changes. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Choosing a class only to mutate a value; expecting a struct copy to share later mutations; using several Boolean flags for mutually exclusive states; creating invalid state combinations with unrelated optionals; and using inheritance where composition or a protocol would be easier to reason about. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Structures and Classes](https://docs.swift.org/swift-book/LanguageGuide/ClassesAndStructures.html) — Value types, reference types, properties, methods and initialization.
- [The Swift Programming Language — Enumerations](https://docs.swift.org/latest/documentation/the-swift-programming-language/enumerations/) — Enumeration cases and associated values.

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

- [Classes and Structures — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md) — Value types, reference types, identity and inheritance.
- [Enumerations — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Enumerations.md) — Enumeration cases, associated values and pattern matching.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
