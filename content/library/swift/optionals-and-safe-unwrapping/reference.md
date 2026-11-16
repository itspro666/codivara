# Optionals and safe unwrapping — Swift reference

## Scope and learning contract
Optional values as explicit absence, optional binding, optional chaining, nil coalescing, `map`/`flatMap` on optionals, and safe conversion from external data. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
`T?` represents either a value of T or no value. It is not a nullable pointer in the C sense and it is not a promise that a value will eventually arrive. Pattern matching, `if let`, `guard let`, optional chaining and nil coalescing make absence visible at the point where it is handled. Keep absence distinct from invalid input and from a failed operation when those states have different meanings.

## API and semantic contract
Optional chaining short-circuits when an intermediate optional is nil and produces an optional result. Nil coalescing selects a fallback but can hide the difference between a missing value and a deliberately chosen default. `guard` is useful when later code requires a value and an early exit makes the invariant clear. An implicitly unwrapped optional still has optional semantics and can trap when it is forced while nil; it is not a general safety improvement.

## Worked example
```swift
struct MemberProfile {
    let displayName: String?
    let email: String?
}
let profile = MemberProfile(displayName: nil, email: "reader@example.test")
let greeting = profile.displayName ?? "Guest"
if let email = profile.email, email.contains("@") {
    print("Hello, \(greeting). Contact: \(email)")
} else {
    print("Hello, \(greeting). No valid contact is configured.")
}
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A profile service supplies an optional display name and optional contact address. A user without a display name can receive a fallback greeting, but the service should not silently convert a missing contact address into a valid address. The example keeps those decisions separate. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test nil, present-but-empty strings, malformed email-like text, whitespace-only content and nested optional results. Distinguish a missing profile field from a profile lookup that failed, and from a profile that exists but violates validation. Avoid `!` on data received from network, storage, JSON, UI state or a foreign-language boundary. Exercise each optional as nil and non-nil, including an empty-but-present String. Test a chain with a missing intermediate object, and test invalid content after a value has been unwrapped. Verify that error cases stay distinguishable where the caller needs different recovery behavior. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Force-unwrapping because a value was non-nil in one test; using `??` to bury a domain error; confusing `map` with `flatMap`; nesting multiple `if let` blocks where `guard` would state preconditions more clearly; and returning nil for unrelated failure causes without documenting the loss of information. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Optional types and optional binding.
- [The Swift Programming Language — Optional Chaining](https://docs.swift.org/latest/documentation/the-swift-programming-language/optionalchaining/) — Safe member access through optional values and nil propagation.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Optional types and absence of values.
- [Optional Chaining — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OptionalChaining.md) — Optional chaining and safe access through optional values.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
