# Constants, variables and basic types — Swift reference

## Scope and learning contract
Swift declarations, inferred and explicit types, numeric and textual values, Boolean logic, tuples, collections at a first-use level, and the difference between compile-time type checking and validation of input. This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.

## Core model
A declaration binds a name to a value and a static type. Prefer `let` for values that should not change after initialization; use `var` only when the program genuinely needs reassignment. Type inference derives a concrete type from the initializer, but inference does not make a value dynamically typed. A later assignment must still satisfy the original declared type.

## API and semantic contract
Integer arithmetic is exact within the representable range and ordinary overflowing arithmetic traps in checked Swift operations; use reporting or wrapping operations only when their semantics are explicitly intended. `Double` is binary floating point and cannot represent every decimal fraction exactly. String interpolation creates a textual representation, not a validated wire format. A cast such as `as?` is a runtime type check, while parsing text such as `Int(raw)` can fail and therefore returns an optional.

## Worked example
```swift
let seatLimit: Int = 8
var occupiedSeats = 3
occupiedSeats += 2
let openSeats = seatLimit - occupiedSeats
print("open seats: \(openSeats)")
```

Read the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.

## Engineering scenario
A seat-allocation service receives a capacity and an occupied count. The type system prevents passing a String where an Int is required, but it does not prove that capacity is positive or occupied is nonnegative. Those are domain invariants and need explicit validation at the boundary. A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.

## Boundary conditions and failure analysis
Test empty strings, whitespace, signed and unsigned-looking input, leading zeros, values at Int.min and Int.max, values just outside the representable range, zero denominators, and floating-point values such as NaN or infinity when numeric data comes from outside the process. Do not use a floating-point value for money merely because it prints with two decimals. Parse and validate external values before applying business rules. Test the exact expected type at compile time, parsing of valid and invalid text, zero and negative domain values, maximum representable integers, and arithmetic at the edge of the range. For currency examples, prefer integer minor units or a decimal type with an explicitly chosen rounding rule. Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.

## Failure patterns to avoid
Using `var` by default hides which values are intended to change; assuming inferred types can change after assignment; treating `Double` as decimal currency; force-converting untrusted text; confusing a string representation with serialization; and using arithmetic without an overflow policy. Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.

## Complexity and performance review
Explain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.

## Verification checklist
- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.
- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.
- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.
- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.
- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Swift Programming Language — The Basics](https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/) — Constants, variables, type inference, basic types and optionals.
- [The Swift Programming Language — Basic Operators](https://docs.swift.org/latest/documentation/the-swift-programming-language/basicoperators/) — Arithmetic, comparison, logical and overflow operators.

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

- [The Basics — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md) — Constants, variables, built-in types, type safety and inference.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
