# Concurrency: tasks, actors and isolation — practical Swift tutorial

## Outcome
By the end of this lab, the learner should be able to explain the central model for concurrency: tasks, actors and isolation, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.

## Before you start
Record the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.

## Step 1 — establish the model
An asynchronous function can suspend; `await` marks a possible suspension point and does not itself promise parallel execution. A task represents asynchronous work and has a lifetime and cancellation state. Structured concurrency keeps child work within a lexical task scope. Actors isolate mutable state so access to actor-isolated state is serialized, but actor reentrancy means another operation may run while an actor method is suspended. Re-check invariants after every suspension point. Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.

## Step 2 — run the focused specimen
```swift
actor Inventory {
    private var remaining: [String: Int]
    init(stock: [String: Int]) { remaining = stock }
    func reserve(_ item: String) -> Bool {
        guard let count = remaining[item], count > 0 else { return false }
        remaining[item] = count - 1
        return true
    }
    func count(for item: String) -> Int { remaining[item, default: 0] }
}
@main struct ReservationDemo {
    static func main() async {
        let stock = Inventory(stock: ["camera": 1])
        async let first = stock.reserve("camera")
        async let second = stock.reserve("camera")
        let results = await (first, second)
        print("successful reservations: \([results.0, results.1].filter { $0 }.count)")
        print("remaining: \(await stock.count(for: "camera"))")
    }
}
```

Read the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.

## Step 3 — make the invariant explicit
Use this engineering case: An inventory actor serializes reservation attempts for a named item. Two child tasks try to reserve the final unit. The actor method performs no suspension between checking the count and decrementing it, so the state transition is one actor-isolated operation. The demonstration illustrates serialization, not a general guarantee about every async workflow. Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.

## Step 4 — challenge the happy path
Test two concurrent reservations for the final inventory unit, cancellation before and during a long operation, a child throwing while siblings are active, task-group result ordering and actor state changed by another call while the first operation awaits. Avoid tests that assert a particular thread or scheduler order unless the API explicitly guarantees it. Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.

## Step 5 — discuss maintainability
Treating `await` as a thread switch; launching unstructured `Task` values without a lifetime owner; assuming cancellation interrupts CPU-bound loops; declaring `@unchecked Sendable` without synchronization; forgetting actor reentrancy at suspension points; and assuming every async function runs off the main actor in all Swift 6.2 configurations. Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.

## Lab extension
Add an asynchronous supplier call between the availability check and reservation. Identify the reentrancy hazard and redesign the method by reserving a pending token or revalidating state after the await. Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.

## Self-review questions
1. Which guarantee in this lab comes directly from the Swift type system?
2. Which invariant is enforced by application logic instead?
3. Which failure path would be hardest to diagnose from a production log?
4. What extra platform, dependency or toolchain check would be required before shipping this code?

## Completion criteria
The lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Concurrency](https://docs.swift.org/latest/documentation/the-swift-programming-language/concurrency/) — Tasks, async/await, actors and isolation concepts.
- [Apple Developer Documentation — Task](https://developer.apple.com/documentation/swift/task) — Task lifecycle, asynchronous work and cooperative cancellation.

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

- [Concurrency — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Concurrency.md) — Tasks, async/await, actors, isolation and structured concurrency.
