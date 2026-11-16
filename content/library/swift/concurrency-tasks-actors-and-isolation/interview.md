# Concurrency: tasks, actors and isolation — Swift interview preparation

## Interview objective
This guide prepares a candidate to reason about concurrency: tasks, actors and isolation beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.

## Core question
An actor method checks a balance, awaits a remote authorization call, and then debits the balance. Why can this still overspend?

### Model answer
The await suspends the actor method and allows other messages to run. Another withdrawal can observe the same balance and complete first. Revalidate the balance after resumption or represent the operation as a reservation/pending state machine. Actor isolation prevents simultaneous unsynchronized access; it does not make an arbitrarily long async transaction atomic.

## Code-reading exercise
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

Explain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.

## Follow-up questions
**1. What invariant should be documented at the API boundary?**

A good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.

**2. Which test would you write first?**

Choose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.

**3. What is the maintainability trade-off?**

Treating `await` as a thread switch; launching unstructured `Task` values without a lifetime owner; assuming cancellation interrupts CPU-bound loops; declaring `@unchecked Sendable` without synchronization; forgetting actor reentrancy at suspension points; and assuming every async function runs off the main actor in all Swift 6.2 configurations. The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.

## Production scenario
An inventory actor serializes reservation attempts for a named item. Two child tasks try to reserve the final unit. The actor method performs no suspension between checking the count and decrementing it, so the state transition is one actor-isolated operation. The demonstration illustrates serialization, not a general guarantee about every async workflow.

Propose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.

## Testing and review rubric
- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.
- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.
- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.
- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.
- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.

## Advanced extension prompt
Add an asynchronous supplier call between the availability check and reservation. Identify the reentrancy hazard and redesign the method by reserving a pending token or revalidating state after the await. Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.

## Topic-specific official source locations (review pending)
- [The Swift Programming Language — Concurrency](https://docs.swift.org/latest/documentation/the-swift-programming-language/concurrency/) — Tasks, async/await, actors and isolation concepts.
- [Apple Developer Documentation — Task](https://developer.apple.com/documentation/swift/task) — Task lifecycle, asynchronous work and cooperative cancellation.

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

- [Concurrency — official Swift book source](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Concurrency.md) — Tasks, async/await, actors, isolation and structured concurrency.
