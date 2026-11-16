# Properties, methods and access control — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for properties, methods and access control, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
A property is part of the type’s state or interface; it is not necessarily a stored memory location. A computed property derives a value from other state. A mutating method on a value type explicitly signals that it may change `self` or its stored properties. Access control expresses the intended visibility boundary of declarations, with `private`, `fileprivate`, `internal`, `package` and `public`/`open` serving different scopes. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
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

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: A thermostat stores a target in Celsius but exposes Fahrenheit as a computed property. The stored value remains the single source of truth. The setter converts units and the initializer validates the accepted range; callers cannot mutate the stored Celsius property directly. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Check unit conversion at exact rounding points, values below and above permitted ranges, initialization paths that bypass later setters, and observers that trigger recursive mutation or expensive work. Test external-module visibility by compiling a small client target: a declaration that is visible inside its own file may not be part of a public package API. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Duplicating the same state in Celsius and Fahrenheit stored fields; exposing `public var` for state that must be constrained; assuming a setter is invoked during initialization; using observers for critical validation; and making declarations public without considering whether their types are public too. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add a `setTarget(celsius:)` method that returns a typed validation result. Decide which members should be `private`, `internal` or `public` in a package and justify each boundary. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Properties](https://docs.swift.org/latest/documentation/the-swift-programming-language/properties/) — Stored/computed properties, observers and property wrappers where applicable.
- [The Swift Programming Language — Methods](https://docs.swift.org/latest/documentation/the-swift-programming-language/methods/) — Instance/type methods and mutating methods.
- [The Swift Programming Language — Access Control](https://docs.swift.org/latest/documentation/the-swift-programming-language/accesscontrol/) — Access levels and module boundaries.

Use the canonical source pages to verify terminology and language-version details. The links are research pointers only; exact claim-to-source and licensing checks remain open.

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

- [Properties — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Properties.md) — Stored and computed properties, observers and property wrappers.
- [Methods — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Methods.md) — Instance and type methods, mutating methods.
- [Access Control — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md) — Access levels and module boundaries.
