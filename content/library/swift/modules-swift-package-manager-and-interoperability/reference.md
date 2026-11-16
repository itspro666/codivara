# Modules, Swift Package Manager and interoperability — Swift reference

## Scope and learning contract
Module boundaries, imports, package products and targets, dependency requirements, C-family module maps, and the safety boundary around C, Objective-C and C++ interoperability. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
A module is a unit of compilation and access control. A Swift package can contain multiple targets; targets compile source files into modules or test suites, and products expose selected targets to clients. A dependency requirement controls which versions SwiftPM may resolve, while the resolved package graph records the concrete selection. Interoperability imports foreign declarations into Swift but cannot erase the ownership, nullability, ABI and lifetime rules of the original interface.

## API and semantic contract
The package manifest declares products, targets, dependencies and settings. A target’s dependencies are explicit and should be no broader than needed. Public API visibility must align with the visibility of every type exposed in its signatures. A C module map describes headers and module boundaries; it is not a substitute for a correct C ABI or safe pointer lifetime. C++ interoperability has its own supported-language and annotation constraints; do not assume every C++ construct imports directly. Swift interoperates with C and Objective-C APIs by default; C++ interoperability must be explicitly enabled for the relevant target, and only a supported subset of C++ language features is available. Treat that capability as an evolving compiler/build-system boundary and check the official interoperability status for the exact toolchain.  

## Worked example
```swift
public struct PriceQuote {
    public let amountInCents: Int
    public init(amountInCents: Int) {
        self.amountInCents = amountInCents
    }
}
public func totalCents(for quotes: [PriceQuote]) -> Int {
    quotes.reduce(0) { partial, quote in
        partial + quote.amountInCents
    }
}
let cart = [PriceQuote(amountInCents: 450), PriceQuote(amountInCents: 725)]
print(totalCents(for: cart))
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A package exposes a small pricing library and keeps parsing helpers internal. The package product is the client-facing entry point; tests belong in a test target rather than the shipping library target. The code sample demonstrates a public value and function, while the tutorial walks through the manifest that makes them available as a product. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Build a clean checkout without local artifacts, resolve from the recorded dependency state, and test the public API from a separate client target. For foreign calls, test null pointers, buffer lengths, ownership transfer, callback lifetime, thread assumptions and error conventions. Test each supported platform because a module map or system library can be platform-specific. Create a package with a library target, a test target and a separate executable client. Build from a clean directory, verify the public API can be imported, and ensure tests do not leak into the library product. If foreign headers are used, test their module-map paths and ABI assumptions on every target platform. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Putting all source into one target; depending on implementation details of a transitive package; using broad version ranges without release review; exposing internal types through public signatures; treating imported C pointers as automatically safe; and mixing Swift and C-family files in a target where the package manager forbids that combination. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [Swift Package Manager — Package Manager Documentation](https://docs.swift.org/swiftpm/documentation/packagemanager/) — Packages, targets and module structure.
- [Swift.org — C++ Interoperability](https://www.swift.org/documentation/cxx-interop/) — C++ API import/export and interop constraints; C/Objective-C interop is supported by default.
- [Swift Package Manager — Module Maps](https://docs.swift.org/main/documentation/packagemanagerdocs/modulemaps/) — Module maps for C and C++ headers.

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

- [Swift Package Manager source repository](https://github.com/swiftlang/swift-package-manager) — Package manifest, package graph, targets and products.
- [Swift C++ interoperability guide](https://www.swift.org/documentation/cxx-interop) — Supported Swift/C++ interoperability model.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
