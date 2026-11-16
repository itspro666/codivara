# Modules, Swift Package Manager and interoperability — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about modules, swift package manager and interoperability beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
A package builds locally but fails in a clean CI checkout. What files and boundaries should be examined before deleting caches or changing dependency versions?

### Model answer
Check the tools-version declaration, Package.swift target paths, platform conditions, products, direct dependency declarations, resolved version state and required system libraries. Confirm CI’s Swift toolchain and target platform. A clean build is a reproducibility test; deleting caches can hide the root cause rather than fix the package contract. In mixed-language systems, remember that C and Objective-C interoperability are available by default, while C++ interoperability is enabled explicitly for a target and supports a defined subset of C++ features. A strong CI investigation checks that target setting and the compiler’s current interoperability constraints.

## Code-reading exercise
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

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Putting all source into one target; depending on implementation details of a transitive package; using broad version ranges without release review; exposing internal types through public signatures; treating imported C pointers as automatically safe; and mixing Swift and C-family files in a target where the package manager forbids that combination. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
A package exposes a small pricing library and keeps parsing helpers internal. The package product is the client-facing entry point; tests belong in a test target rather than the shipping library target. The code sample demonstrates a public value and function, while the tutorial walks through the manifest that makes them available as a product.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add a C system-library target with a module map. Document which side owns each pointer and how an error is surfaced. Do not add a C++ dependency unless the target and interoperability requirements have been specified. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [Swift Package Manager — Package Manager Documentation](https://docs.swift.org/swiftpm/documentation/packagemanager/) — Packages, targets and module structure.
- [Swift.org — C++ Interoperability](https://www.swift.org/documentation/cxx-interop/) — C++ API import/export and interop constraints; C/Objective-C interop is supported by default.
- [Swift Package Manager — Module Maps](https://docs.swift.org/main/documentation/packagemanagerdocs/modulemaps/) — Module maps for C and C++ headers.

Use the official material to confirm exact wording and current version behavior. These source pointers have not completed independent claim-level or licensing review.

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


## V75 official source mirror (traceability only)

These official source links are mirrored from the corresponding reference record to preserve the library-wide source-link invariant. The tutorial/interview claims themselves were not claim-reviewed in V75. The Swift book source repository currently identifies TSPL 6.4; local specimens were checked with Swift 6.2.1, so version-sensitive material needs manual review.

- [Swift Package Manager source repository](https://github.com/swiftlang/swift-package-manager) — Package manifest, package graph, targets and products.
- [Swift C++ interoperability guide](https://www.swift.org/documentation/cxx-interop) — Supported Swift/C++ interoperability model.
