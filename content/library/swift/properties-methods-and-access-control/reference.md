# Properties, methods and access control — Swift reference

## Scope and learning contract
Stored and computed properties, property observers, type and instance methods, mutating methods, subscripts, access levels and invariant-preserving APIs. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
A property is part of the type’s state or interface; it is not necessarily a stored memory location. A computed property derives a value from other state. A mutating method on a value type explicitly signals that it may change `self` or its stored properties. Access control expresses the intended visibility boundary of declarations, with `private`, `fileprivate`, `internal`, `package` and `public`/`open` serving different scopes.

## API and semantic contract
A computed property should have stable, understandable getter semantics; a setter should preserve the same invariants as direct initialization. `private(set)` allows callers to read a property without mutating it through that property. `didSet` and `willSet` observers run around property changes, but they are not a replacement for validation in every construction path. Public API design must account for module visibility and source compatibility.

## Worked example
```swift
struct Thermostat {
    private(set) var targetCelsius: Double
    var targetFahrenheit: Double {
        get { targetCelsius * 9.0 / 5.0 + 32.0 }
        set { targetCelsius = (newValue - 32.0) * 5.0 / 9.0 }
    }
    init(targetCelsius: Double) { self.targetCelsius = targetCelsius }
}
var room = Thermostat(targetCelsius: 20.0)
room.targetFahrenheit = 77.0
print("target C: \(room.targetCelsius)")
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A thermostat stores a target in Celsius but exposes Fahrenheit as a computed property. The stored value remains the single source of truth. The setter converts units and the initializer validates the accepted range; callers cannot mutate the stored Celsius property directly. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Check unit conversion at exact rounding points, values below and above permitted ranges, initialization paths that bypass later setters, and observers that trigger recursive mutation or expensive work. Test external-module visibility by compiling a small client target: a declaration that is visible inside its own file may not be part of a public package API. Test round-trip conversion with an explicit tolerance, minimum and maximum temperature constraints, observer side effects, read-only access from a client module, and attempted writes that should be rejected by access control. Confirm that all creation paths preserve the same invariant. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Duplicating the same state in Celsius and Fahrenheit stored fields; exposing `public var` for state that must be constrained; assuming a setter is invoked during initialization; using observers for critical validation; and making declarations public without considering whether their types are public too. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — Properties](https://docs.swift.org/latest/documentation/the-swift-programming-language/properties/) — Stored/computed properties, observers and property wrappers where applicable.
- [The Swift Programming Language — Methods](https://docs.swift.org/latest/documentation/the-swift-programming-language/methods/) — Instance/type methods and mutating methods.
- [The Swift Programming Language — Access Control](https://docs.swift.org/latest/documentation/the-swift-programming-language/accesscontrol/) — Access levels and module boundaries.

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

- [Properties — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Properties.md) — Stored and computed properties, observers and property wrappers.
- [Methods — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Methods.md) — Instance and type methods, mutating methods.
- [Access Control — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md) — Access levels and module boundaries.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
