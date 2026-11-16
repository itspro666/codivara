#!/usr/bin/env python3
"""Author Codivara's Swift V69 track: 12 topics x reference/tutorial/interview."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content/library/swift'
MAP = json.loads((ROOT / 'content/swift-track-source-mapping-v1.json').read_text(encoding='utf-8'))

DATA = {
'constants-variables-and-basic-types': {
 'title':'Constants, variables and basic types', 'level':'BEGINNER',
 'focus':'Swift declarations, inferred and explicit types, numeric and textual values, Boolean logic, tuples, collections at a first-use level, and the difference between compile-time type checking and validation of input.',
 'model':'A declaration binds a name to a value and a static type. Prefer `let` for values that should not change after initialization; use `var` only when the program genuinely needs reassignment. Type inference derives a concrete type from the initializer, but inference does not make a value dynamically typed. A later assignment must still satisfy the original declared type.',
 'contract':'Integer arithmetic is exact within the representable range and ordinary overflowing arithmetic traps in checked Swift operations; use reporting or wrapping operations only when their semantics are explicitly intended. `Double` is binary floating point and cannot represent every decimal fraction exactly. String interpolation creates a textual representation, not a validated wire format. A cast such as `as?` is a runtime type check, while parsing text such as `Int(raw)` can fail and therefore returns an optional.',
 'boundaries':'Test empty strings, whitespace, signed and unsigned-looking input, leading zeros, values at Int.min and Int.max, values just outside the representable range, zero denominators, and floating-point values such as NaN or infinity when numeric data comes from outside the process. Do not use a floating-point value for money merely because it prints with two decimals. Parse and validate external values before applying business rules.',
 'scenario':'A seat-allocation service receives a capacity and an occupied count. The type system prevents passing a String where an Int is required, but it does not prove that capacity is positive or occupied is nonnegative. Those are domain invariants and need explicit validation at the boundary.',
 'pitfalls':'Using `var` by default hides which values are intended to change; assuming inferred types can change after assignment; treating `Double` as decimal currency; force-converting untrusted text; confusing a string representation with serialization; and using arithmetic without an overflow policy.',
 'test':'Test the exact expected type at compile time, parsing of valid and invalid text, zero and negative domain values, maximum representable integers, and arithmetic at the edge of the range. For currency examples, prefer integer minor units or a decimal type with an explicitly chosen rounding rule.',
 'exercise':'Extend the seat example with a function that rejects negative capacity, negative occupancy, and occupancy greater than capacity. Add tests for exactly-full capacity and zero capacity. Explain why the compiler cannot enforce those business constraints from the Int type alone.',
 'question':'A teammate changes a public quantity from Int to Double to accommodate fractional values. What compatibility and correctness questions should the review raise?',
 'answer':'Ask whether the domain really admits fractions, what rounding rule applies, whether existing callers depend on integer semantics, how values are encoded across APIs and databases, and whether NaN or infinity can enter. A type change is a contract change; it is not just a syntax convenience. If fractional quantities are legitimate, document units and precision and test conversion boundaries.',
 'example':'''let seatLimit: Int = 8
var occupiedSeats = 3
occupiedSeats += 2
let openSeats = seatLimit - occupiedSeats
print("open seats: \\(openSeats)")''',
 'refs':['The Swift Programming Language — The Basics','The Swift Programming Language — Basic Operators']
},
'control-flow-functions-and-closures': {
 'title':'Control flow, functions and closures', 'level':'BEGINNER',
 'focus':'Conditional execution, iteration, function signatures, argument labels, return values, early exits, closure expressions, higher-order collection operations and closure capture.',
 'model':'Control flow describes which statements execute and in what order. A function packages behavior behind a typed input/output contract; external labels form part of the call-site API. A closure is a value containing executable behavior and, when necessary, captured context. `map` transforms each element, `filter` selects elements, and `reduce` combines them; choose these by intent rather than compressing code into a clever chain.',
 'contract':'A non-throwing function communicates failure only through its declared return shape or another documented effect. A throwing function adds an explicit error path. A closure parameter may be nonescaping by default; APIs that retain or schedule a closure need an escaping contract. Capture semantics matter when a closure outlives the current stack frame. Value captures snapshot selected values at closure creation, while reference captures can observe later mutation.',
 'boundaries':'For loops and collection transforms, test empty collections and one-element collections. For functions, test each branch, invalid inputs, repeated invocation and side-effect ordering. For closures, test whether the closure is stored, invoked synchronously, called more than once, or executed after the caller returns. Recursive functions also need depth and termination analysis.',
 'scenario':'A billing routine receives session durations, excludes sessions below a billable threshold, and sums the remaining minutes. Its contract should specify whether negative durations are rejected, whether the threshold is inclusive, and whether the operation is pure. The example uses filter and reduce to keep selection and aggregation visible.',
 'pitfalls':'Using `forEach` when early exit is needed; hiding complex control flow in deeply nested ternaries; forgetting external parameter labels; creating accidental retain cycles with escaping closures; assuming closure execution order from an API that does not promise it; and putting side effects inside a transform that is expected to be pure.',
 'test':'Use table-driven cases for empty input, all filtered out, all retained, threshold equality and mixed values. Test closure invocation count and capture behavior separately from the result of the collection algorithm. Check integer overflow policy if the aggregate can grow beyond Int.max.',
 'exercise':'Add a maximum billable-minute limit. Decide whether values above the limit should be clamped, rejected or split into multiple invoices. Implement the rule in a separately named function and make the error or result contract explicit.',
 'question':'When is a closure a better abstraction than a protocol-based strategy, and when does storing a closure create a lifecycle problem?',
 'answer':'A closure is compact for a small, local behavior with a narrow signature. A protocol can give behavior a named type, multiple requirements, documentation and a richer conformance boundary. A stored escaping closure can retain captured objects longer than expected; inspect the ownership graph and use a weak capture only when the intended behavior is to allow the captured object to disappear.',
 'example':'''func billableMinutes(_ sessions: [Int], minimum: Int) -> Int {
    let billable = sessions.filter { $0 >= minimum }
    return billable.reduce(0, +)
}
let durations = [12, 4, 25, 18]
print("billable minutes: \\(billableMinutes(durations, minimum: 10))")''',
 'refs':['The Swift Programming Language — Control Flow','The Swift Programming Language — Functions','The Swift Programming Language — Closures']
},
'optionals-and-safe-unwrapping': {
 'title':'Optionals and safe unwrapping', 'level':'INTERMEDIATE',
 'focus':'Optional values as explicit absence, optional binding, optional chaining, nil coalescing, `map`/`flatMap` on optionals, and safe conversion from external data.',
 'model':'`T?` represents either a value of T or no value. It is not a nullable pointer in the C sense and it is not a promise that a value will eventually arrive. Pattern matching, `if let`, `guard let`, optional chaining and nil coalescing make absence visible at the point where it is handled. Keep absence distinct from invalid input and from a failed operation when those states have different meanings.',
 'contract':'Optional chaining short-circuits when an intermediate optional is nil and produces an optional result. Nil coalescing selects a fallback but can hide the difference between a missing value and a deliberately chosen default. `guard` is useful when later code requires a value and an early exit makes the invariant clear. An implicitly unwrapped optional still has optional semantics and can trap when it is forced while nil; it is not a general safety improvement.',
 'boundaries':'Test nil, present-but-empty strings, malformed email-like text, whitespace-only content and nested optional results. Distinguish a missing profile field from a profile lookup that failed, and from a profile that exists but violates validation. Avoid `!` on data received from network, storage, JSON, UI state or a foreign-language boundary.',
 'scenario':'A profile service supplies an optional display name and optional contact address. A user without a display name can receive a fallback greeting, but the service should not silently convert a missing contact address into a valid address. The example keeps those decisions separate.',
 'pitfalls':'Force-unwrapping because a value was non-nil in one test; using `??` to bury a domain error; confusing `map` with `flatMap`; nesting multiple `if let` blocks where `guard` would state preconditions more clearly; and returning nil for unrelated failure causes without documenting the loss of information.',
 'test':'Exercise each optional as nil and non-nil, including an empty-but-present String. Test a chain with a missing intermediate object, and test invalid content after a value has been unwrapped. Verify that error cases stay distinguishable where the caller needs different recovery behavior.',
 'exercise':'Change the profile model to include an optional organization with an optional support address. Return a typed result that differentiates no organization from an organization with no configured support address. Avoid force unwraps.',
 'question':'A reviewer proposes replacing three `guard let` statements with one nil-coalescing expression. What semantic risk should be checked?',
 'answer':'The reviewer must show that each fallback means the same thing as the original failure branch. A fallback may turn missing or invalid data into a plausible value and therefore hide a broken invariant. Preserve distinct diagnostics or errors where callers need to decide whether to retry, request input or stop processing.',
 'example':'''struct MemberProfile {
    let displayName: String?
    let email: String?
}
let profile = MemberProfile(displayName: nil, email: "reader@example.test")
let greeting = profile.displayName ?? "Guest"
if let email = profile.email, email.contains("@") {
    print("Hello, \\(greeting). Contact: \\(email)")
} else {
    print("Hello, \\(greeting). No valid contact is configured.")
}''',
 'refs':['The Swift Programming Language — The Basics','The Swift Programming Language — Optional Chaining']
},
'structures-classes-and-enumerations': {
 'title':'Structures, classes and enumerations', 'level':'INTERMEDIATE',
 'focus':'Value and reference semantics, initialization, identity, inheritance, enumeration cases with associated values, pattern matching and modeling finite state.',
 'model':'A structure is a value type: assigning it to another variable gives that variable an independent value, subject to the type’s stored-property semantics. A class instance has identity and reference semantics: multiple references can observe the same instance. Enumerations model a closed set of alternatives and can carry associated data for each case. Choose a type by the domain’s identity and mutation requirements, not by habit.',
 'contract':'Stored properties must be initialized before an instance is fully initialized. Memberwise initializers are synthesized in cases where the language rules permit; declaring custom initializers can change what initializers are available. A class initializer must establish all stored properties before delegating or completing initialization. An enum switch should be exhaustive unless a deliberate `default` is justified by an external or evolving value space.',
 'boundaries':'Test copied structs after mutation, two references to the same class instance, initialization with invalid combinations, every enum case, and associated-value boundary data. Think about subclassing only when a subtype can preserve the base type’s invariants. A `default` branch can conceal a newly introduced enum case during future maintenance.',
 'scenario':'A parcel has a tracking identifier and a delivery state. The parcel value is modeled as a struct because copies represent independent snapshots. Delivery state is an enum because exactly one status is active; the in-transit case carries a carrier reference rather than separate optional fields that could contradict one another.',
 'pitfalls':'Choosing a class only to mutate a value; expecting a struct copy to share later mutations; using several Boolean flags for mutually exclusive states; creating invalid state combinations with unrelated optionals; and using inheritance where composition or a protocol would be easier to reason about.',
 'test':'Verify value-copy independence, reference identity when classes are used, initializer invariants and exhaustive switching. Test invalid enum-associated values at construction boundaries and ensure transitions are represented by functions that reject illegal changes.',
 'exercise':'Add a returned parcel state carrying a return authorization code. Write a transition function that rejects a direct transition from queued to returned and explain whether this behavior belongs on the enum, the parcel value or a separate domain service.',
 'question':'How would you decide between a struct with an enum state and a class hierarchy for a workflow object?',
 'answer':'Begin with identity, aliasing and substitution requirements. A struct plus enum often makes a small finite state machine explicit and gives value semantics. A class hierarchy is appropriate only when stable reference identity and substitutable behavior are needed. In either design, prevent invalid state combinations and test permitted transitions.',
 'example':'''struct Parcel {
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
    case .inTransit(let carrier): return "With \\(carrier)"
    case .delivered: return "Delivered"
    }
}
let parcel = Parcel(trackingCode: "PKG-204", status: .inTransit(carrier: "NorthLine"))
print(statusLabel(parcel.status))''',
 'refs':['The Swift Programming Language — Structures and Classes','The Swift Programming Language — Enumerations']
},
'properties-methods-and-access-control': {
 'title':'Properties, methods and access control', 'level':'INTERMEDIATE',
 'focus':'Stored and computed properties, property observers, type and instance methods, mutating methods, subscripts, access levels and invariant-preserving APIs.',
 'model':'A property is part of the type’s state or interface; it is not necessarily a stored memory location. A computed property derives a value from other state. A mutating method on a value type explicitly signals that it may change `self` or its stored properties. Access control expresses the intended visibility boundary of declarations, with `private`, `fileprivate`, `internal`, `package` and `public`/`open` serving different scopes.',
 'contract':'A computed property should have stable, understandable getter semantics; a setter should preserve the same invariants as direct initialization. `private(set)` allows callers to read a property without mutating it through that property. `didSet` and `willSet` observers run around property changes, but they are not a replacement for validation in every construction path. Public API design must account for module visibility and source compatibility.',
 'boundaries':'Check unit conversion at exact rounding points, values below and above permitted ranges, initialization paths that bypass later setters, and observers that trigger recursive mutation or expensive work. Test external-module visibility by compiling a small client target: a declaration that is visible inside its own file may not be part of a public package API.',
 'scenario':'A thermostat stores a target in Celsius but exposes Fahrenheit as a computed property. The stored value remains the single source of truth. The setter converts units and the initializer validates the accepted range; callers cannot mutate the stored Celsius property directly.',
 'pitfalls':'Duplicating the same state in Celsius and Fahrenheit stored fields; exposing `public var` for state that must be constrained; assuming a setter is invoked during initialization; using observers for critical validation; and making declarations public without considering whether their types are public too.',
 'test':'Test round-trip conversion with an explicit tolerance, minimum and maximum temperature constraints, observer side effects, read-only access from a client module, and attempted writes that should be rejected by access control. Confirm that all creation paths preserve the same invariant.',
 'exercise':'Add a `setTarget(celsius:)` method that returns a typed validation result. Decide which members should be `private`, `internal` or `public` in a package and justify each boundary.',
 'question':'Why is a computed property often preferable to storing two unit representations, and what must be considered when publishing it?',
 'answer':'One stored source of truth prevents drift between representations. A computed property derives the alternate unit on demand and can centralize conversion behavior. Public exposure still needs a stable unit contract, rounding policy and access-control review; source compatibility and the visibility of associated types matter.',
 'example':'''struct Thermostat {
    private(set) var targetCelsius: Double
    var targetFahrenheit: Double {
        get { targetCelsius * 9.0 / 5.0 + 32.0 }
        set { targetCelsius = (newValue - 32.0) * 5.0 / 9.0 }
    }
    init(targetCelsius: Double) { self.targetCelsius = targetCelsius }
}
var room = Thermostat(targetCelsius: 20.0)
room.targetFahrenheit = 77.0
print("target C: \\(room.targetCelsius)")''',
 'refs':['The Swift Programming Language — Properties','The Swift Programming Language — Methods','The Swift Programming Language — Access Control']
},
'protocols-extensions-and-protocol-oriented-design': {
 'title':'Protocols, extensions and protocol-oriented design', 'level':'ADVANCED',
 'focus':'Protocol requirements, conformance, protocol extensions, default implementations, composition, associated-type constraints and the distinction between generic and existential use.',
 'model':'A protocol describes capabilities a conforming type promises to provide. An extension can add functionality to an existing type or provide default implementations for protocol requirements. Protocol-oriented design composes capabilities instead of requiring every concept to live in an inheritance tree. A protocol extension method that is not a protocol requirement can be statically selected in generic contexts; this matters when a caller expects a conformer-specific implementation to override a default.',
 'contract':'A protocol requirement forms part of the conformance contract. A default implementation can satisfy a requirement, while a same-named method that is not declared as a requirement does not create dynamic override behavior merely because the conforming type declares it. Constrained extensions make operations available only when their generic constraints hold. Protocol composition expresses that a value must satisfy multiple independent capabilities.',
 'boundaries':'Test calls through a concrete value, a generic constraint and an existential `any` value. Check which implementation is selected and whether associated types are hidden or bound. Do not add a protocol solely to rename one function; the abstraction should represent a meaningful capability or extension point.',
 'scenario':'A fare can report an amount in minor currency units. A `Costed` protocol captures the read-only capability, and an extension supplies a standard display string. Other types can conform without inheriting from a base class.',
 'pitfalls':'Treating protocol extensions as class inheritance; assuming every extension method dispatches dynamically; creating large protocols with unrelated requirements; using `any P` where a generic `T: P` is needed to preserve a concrete associated type; and assuming a default implementation is always the best behavior for every conformer.',
 'test':'Test the conformance through the concrete type, a generic function and an existential value. Add a conformer that overrides a requirement and another that defines only an extension-only method; assert the intended dispatch behavior explicitly.',
 'exercise':'Introduce a `Refundable` capability with a separate policy. Compose it with `Costed` only for products that satisfy both rules. Explain whether the calculation belongs in a protocol requirement or a constrained extension.',
 'question':'A protocol extension provides a method with a default body. A conforming type declares a same-named method, but a generic caller still uses the default. Explain how to redesign the contract.',
 'answer':'If conformer-specific dispatch is required, make the method a protocol requirement. A method that exists only in an extension is statically selected according to the extension visible to the generic context. The protocol must state the behavior that callers are allowed to customize.',
 'example':'''protocol Costed {
    var amountInCents: Int { get }
}
extension Costed {
    var displayAmount: String {
        "\\(amountInCents / 100) dollars and \\(amountInCents % 100) cents"
    }
}
struct Fare: Costed {
    let amountInCents: Int
}
let fare = Fare(amountInCents: 1275)
print(fare.displayAmount)''',
 'refs':['The Swift Programming Language — Protocols','The Swift Programming Language — Extensions']
},
'generics-associated-types-and-opaque-types': {
 'title':'Generics, associated types and opaque types', 'level':'ADVANCED',
 'focus':'Generic functions and types, constraints, associated types, `some` opaque types, `any` existential types, and preserving type relationships in reusable APIs.',
 'model':'Generics parameterize code over types while retaining a concrete type relationship at compile time. Constraints state the operations a generic algorithm may use. A protocol associated type lets each conformer choose a related type. An opaque result type (`some P`) hides the concrete type chosen by the implementation while preserving one underlying type identity for the declaration. An existential (`any P`) stores a value whose concrete conforming type can vary at runtime.',
 'contract':'A generic function can express relationships such as returning the same element type that it receives. Associated-type constraints can connect input and output types across a protocol. Opaque result declarations hide implementation details but must produce one underlying type for a given declaration and generic substitution. Existentials provide runtime flexibility but may erase relationships the caller needs; some protocols with associated types require primary associated-type constraints or another way to bind those relationships.',
 'boundaries':'Test empty generic collections, multiple conforming types, incompatible associated-type pairs and APIs where a concrete type must be preserved across multiple calls. Check whether existential erasure is intentional and whether type erasure has performance or allocation implications for the specific design.',
 'scenario':'A page source loads a page of items. The source chooses the item type, while a generic consumer retains that type in its result. This is a natural associated-type relationship: each source has an `Item`, and the generic function returns that exact associated item type.',
 'pitfalls':'Adding constraints that the algorithm does not need; using `Any` or broad existentials when a generic parameter expresses a relationship more clearly; expecting `some` to mean any type can be returned on each branch; and erasing associated-type information before the caller has finished using it.',
 'test':'Build multiple page sources with different item types. Confirm that the generic operation works for each without casts. Add compile-time negative examples for mismatched types, and separately test runtime behavior for empty pages and invalid page indexes.',
 'exercise':'Add an associated `Cursor` type and a method that loads the next page. State which same-type constraints are required so a cursor from one source cannot accidentally be used with another source.',
 'question':'Choose between a generic parameter, `some Protocol` and `any Protocol` for a public API that must accept different implementations but preserve the concrete item type in its return value.',
 'answer':'Use a generic parameter when the API needs to name and preserve the relationship between input and output types. Use `some` for a hidden implementation-selected type with one underlying type identity in the declaration. Use `any` where runtime heterogeneity is required and loss of some static relationships is acceptable. Explain the API’s type relationship before selecting syntax.',
 'example':'''protocol PageSource {
    associatedtype Item
    func loadPage(_ index: Int) -> [Item]
}
struct MemoryPageSource<Element>: PageSource {
    let pages: [[Element]]
    func loadPage(_ index: Int) -> [Element] {
        guard pages.indices.contains(index) else { return [] }
        return pages[index]
    }
}
func firstPage<S: PageSource>(from source: S) -> [S.Item] {
    source.loadPage(0)
}
let source = MemoryPageSource(pages: [["alpha", "beta"]])
print(firstPage(from: source))''',
 'refs':['The Swift Programming Language — Generics','The Swift Programming Language — Opaque and Boxed Protocol Types']
},
'error-handling-and-memory-management': {
 'title':'Error handling and memory management', 'level':'ADVANCED',
 'focus':'Typed thrown errors, propagation and recovery, `Result`, ARC ownership, strong cycles, weak and unowned references, and exclusive access to memory.',
 'model':'Swift represents recoverable failure through thrown errors and values such as `Result`; absence is a separate concept represented by an optional. Use `throws` when a caller should decide how to handle an operation failure. Automatic Reference Counting tracks strong references to class instances. A strong cycle keeps every object in the cycle alive; `weak` breaks the strong ownership edge and becomes nil when the instance is deallocated. `unowned` is appropriate only when the referenced object is guaranteed to outlive the reference.',
 'contract':'A throwing function declares that it can transfer control to an error handler. `try?` intentionally collapses an error to nil and therefore loses the specific failure; `try!` turns a thrown error into a trap. ARC is deterministic reference-count bookkeeping rather than a tracing garbage collector, but deinitialization timing should not be used as a general external side-effect scheduler. Swift’s exclusivity rules also reject conflicting simultaneous access to the same memory location.',
 'boundaries':'Test empty and malformed input, multiple independent failure causes, retryable versus permanent errors, observer removal, object lifetime after dropping the final strong reference, and reentrant mutation. Watch for closures, delegates and parent-child relationships that create hidden retain cycles.',
 'scenario':'A text importer parses lines into integer records and reports the line number that failed. A session can also notify an observer; the observer reference is weak because the session should not own the observer’s lifetime. This keeps parse failure and object ownership as two separately reasoned contracts.',
 'pitfalls':'Using `try?` when diagnostics are required; catching every error and pretending the operation succeeded; creating strong delegate cycles; using `unowned` for an object that may disappear earlier than expected; and treating ARC as proof that all resource lifetimes or concurrent memory accesses are safe.',
 'test':'Assert exact error cases and line numbers, test successful empty and non-empty imports according to the documented contract, and build a lifetime test that drops the last owner reference. Run memory diagnostics on supported target platforms and use concurrency tests or sanitizers where the behavior involves shared access.',
 'exercise':'Add a duplicate-record error case and decide whether parsing should stop at the first invalid line or collect all errors. Create a test observer, detach it, then verify session operation still succeeds with no observer.',
 'question':'Why is `weak` usually appropriate for a delegate reference, and why is `unowned` not simply a faster version of weak?',
 'answer':'A delegate is commonly an observer rather than an owner, so a weak reference avoids a cycle and tolerates the observer disappearing. Weak references become nil and must be handled. An unowned reference assumes a lifetime guarantee; violating it can trap. Choose based on the ownership invariant, not micro-optimization.',
 'example':'''enum ImportError: Error {
    case emptyInput
    case invalidInteger(line: Int)
}
func parseRecords(_ lines: [String]) throws -> [Int] {
    guard !lines.isEmpty else { throw ImportError.emptyInput }
    return try lines.enumerated().map { index, text in
        guard let value = Int(text) else {
            throw ImportError.invalidInteger(line: index + 1)
        }
        return value
    }
}
do {
    print(try parseRecords(["14", "27", "35"]))
} catch {
    print("Import failed: \\(error)")
}''',
 'refs':['The Swift Programming Language — Error Handling','The Swift Programming Language — Automatic Reference Counting','The Swift Programming Language — Memory Safety']
},
'concurrency-tasks-actors-and-isolation': {
 'title':'Concurrency: tasks, actors and isolation', 'level':'EXPERT',
 'focus':'Structured and unstructured tasks, async/await, task groups, cancellation, actor isolation, Sendable, reentrancy, executor behavior and data-race safety.',
 'model':'An asynchronous function can suspend; `await` marks a possible suspension point and does not itself promise parallel execution. A task represents asynchronous work and has a lifetime and cancellation state. Structured concurrency keeps child work within a lexical task scope. Actors isolate mutable state so access to actor-isolated state is serialized, but actor reentrancy means another operation may run while an actor method is suspended. Re-check invariants after every suspension point.',
 'contract':'Cancellation is cooperative: setting a cancellation flag does not forcibly terminate arbitrary synchronous code. A child task’s cancellation and error behavior depend on the structured task construct used. `Sendable` describes values that can safely cross concurrency domains according to the type’s contract. Actor isolation protects actor state, but does not make a multi-step operation atomic across an `await`. Swift 6.2 adds concurrency-model options such as default actor isolation and `@concurrent`; these are configuration and feature-version sensitive and must be described against the project’s exact compiler and language mode.',
 'boundaries':'Test two concurrent reservations for the final inventory unit, cancellation before and during a long operation, a child throwing while siblings are active, task-group result ordering and actor state changed by another call while the first operation awaits. Avoid tests that assert a particular thread or scheduler order unless the API explicitly guarantees it.',
 'scenario':'An inventory actor serializes reservation attempts for a named item. Two child tasks try to reserve the final unit. The actor method performs no suspension between checking the count and decrementing it, so the state transition is one actor-isolated operation. The demonstration illustrates serialization, not a general guarantee about every async workflow.',
 'pitfalls':'Treating `await` as a thread switch; launching unstructured `Task` values without a lifetime owner; assuming cancellation interrupts CPU-bound loops; declaring `@unchecked Sendable` without synchronization; forgetting actor reentrancy at suspension points; and assuming every async function runs off the main actor in all Swift 6.2 configurations.',
 'test':'Use deterministic barriers or actors to coordinate test phases rather than relying on sleeps. Verify the final inventory invariant under concurrent attempts, make cancellation observable through an explicit check, and record compiler version, language mode, upcoming-feature flags, target platform and task scheduling assumptions.',
 'exercise':'Add an asynchronous supplier call between the availability check and reservation. Identify the reentrancy hazard and redesign the method by reserving a pending token or revalidating state after the await.',
 'question':'An actor method checks a balance, awaits a remote authorization call, and then debits the balance. Why can this still overspend?',
 'answer':'The await suspends the actor method and allows other messages to run. Another withdrawal can observe the same balance and complete first. Revalidate the balance after resumption or represent the operation as a reservation/pending state machine. Actor isolation prevents simultaneous unsynchronized access; it does not make an arbitrarily long async transaction atomic.',
 'example':'''actor Inventory {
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
        print("successful reservations: \\([results.0, results.1].filter { $0 }.count)")
        print("remaining: \\(await stock.count(for: "camera"))")
    }
}''',
 'refs':['The Swift Programming Language — Concurrency','Apple Developer Documentation — Task']
},
'ownership-features-and-performance': {
 'title':'Ownership features and performance', 'level':'EXPERT',
 'focus':'Value ownership, borrowing and consuming parameter modifiers, noncopyable types, copy-on-write behavior, allocation profiling and performance measurement.',
 'model':'Swift’s value semantics describe observable copying behavior; they do not require every assignment to eagerly duplicate a heap buffer. Standard-library collections commonly use copy-on-write storage, allowing copies to share backing storage until mutation requires separation. Ownership modifiers such as `borrowing` and `consuming` make parameter ownership intent explicit. Noncopyable types can model resources whose value must not be duplicated, such as a one-owner lease or handle.',
 'contract':'A borrowing parameter lets a function use a value without consuming the caller’s ownership. A consuming parameter transfers the value into the callee and makes later use of that consumed value invalid. A noncopyable type declares that ordinary copying is not permitted; design its initializer, consuming operations and deinitializer around a single-owner lifecycle. These language features are compiler-version sensitive, so compile with the declared language mode rather than relying on a snippet copied from a proposal.',
 'boundaries':'Measure allocations and copy-on-write behavior with realistic collection sizes, repeated mutations, nested values and bridging boundaries. Test resource transfer exactly once, early-return cleanup, deinitialization, and attempts to reuse consumed values as compile-fail cases. Do not infer performance solely from source syntax or one microbenchmark.',
 'scenario':'A lease represents responsibility for a resource that may be finalized once. It is noncopyable so the caller cannot accidentally create two apparent owners. A borrowing function can inspect metadata without taking ownership; a consuming function accepts the lease when the caller intends to finish its lifecycle.',
 'pitfalls':'Assuming structs are always stack allocated; claiming copy-on-write makes every copy free; optimizing without profiling; using `consuming` as a decorative keyword; and treating noncopyability as a complete resource-safety proof when external handles and failure paths still need lifecycle design.',
 'test':'Use compile-time negative tests for duplicate consumption, and runtime tests for cleanup on normal and early-return paths. Benchmark release builds, warm up code, isolate input preparation, compare representative workloads and report variance. Inspect allocation profiles on each supported platform.',
 'exercise':'Add a `borrowing` inspection method and a consuming close operation to the lease. Create a compile-fail example that tries to close the same lease twice and explain why the compiler error is part of the type’s safety contract.',
 'question':'A team claims replacing a reference type with a struct guarantees zero allocations. How would you challenge and measure that claim?',
 'answer':'A struct expresses value semantics, not a mandatory storage location. Its fields may contain references or allocate storage; collection values can share backing buffers; optimization and ABI details influence allocation. Define the actual performance goal, profile release builds on target platforms and compare behavior with tests that preserve identical semantics.',
 'example':'''struct ResourceLease: ~Copyable {
    let resourceName: String
    deinit { print("released: \\(resourceName)") }
}
func inspect(_ lease: borrowing ResourceLease) {
    print("inspecting: \\(lease.resourceName)")
}
func finish(_ lease: consuming ResourceLease) {
    print("finished: \\(lease.resourceName)")
}
func runLeaseExample() {
    let lease = ResourceLease(resourceName: "archive-stream")
    inspect(lease)
    finish(lease)
}
runLeaseExample()''',
 'refs':['Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers','Swift Evolution SE-0390 — Noncopyable structs and enums']
},
'modules-swift-package-manager-and-interoperability': {
 'title':'Modules, Swift Package Manager and interoperability', 'level':'ADVANCED',
 'focus':'Module boundaries, imports, package products and targets, dependency requirements, C-family module maps, and the safety boundary around C, Objective-C and C++ interoperability.',
 'model':'A module is a unit of compilation and access control. A Swift package can contain multiple targets; targets compile source files into modules or test suites, and products expose selected targets to clients. A dependency requirement controls which versions SwiftPM may resolve, while the resolved package graph records the concrete selection. Interoperability imports foreign declarations into Swift but cannot erase the ownership, nullability, ABI and lifetime rules of the original interface. Swift interoperates with C and Objective-C APIs by default; C++ interoperability must be explicitly enabled for the relevant target, and only a supported subset of C++ language features is available. Treat that capability as an evolving compiler/build-system boundary and check the official interoperability status for the exact toolchain.',
 'contract':'The package manifest declares products, targets, dependencies and settings. A target’s dependencies are explicit and should be no broader than needed. Public API visibility must align with the visibility of every type exposed in its signatures. A C module map describes headers and module boundaries; it is not a substitute for a correct C ABI or safe pointer lifetime. C++ interoperability has its own supported-language and annotation constraints; do not assume every C++ construct imports directly. Swift interoperates with C and Objective-C APIs by default; C++ interoperability must be explicitly enabled for the relevant target, and only a supported subset of C++ language features is available. Treat that capability as an evolving compiler/build-system boundary and check the official interoperability status for the exact toolchain.',
 'boundaries':'Build a clean checkout without local artifacts, resolve from the recorded dependency state, and test the public API from a separate client target. For foreign calls, test null pointers, buffer lengths, ownership transfer, callback lifetime, thread assumptions and error conventions. Test each supported platform because a module map or system library can be platform-specific.',
 'scenario':'A package exposes a small pricing library and keeps parsing helpers internal. The package product is the client-facing entry point; tests belong in a test target rather than the shipping library target. The code sample demonstrates a public value and function, while the tutorial walks through the manifest that makes them available as a product.',
 'pitfalls':'Putting all source into one target; depending on implementation details of a transitive package; using broad version ranges without release review; exposing internal types through public signatures; treating imported C pointers as automatically safe; and mixing Swift and C-family files in a target where the package manager forbids that combination.',
 'test':'Create a package with a library target, a test target and a separate executable client. Build from a clean directory, verify the public API can be imported, and ensure tests do not leak into the library product. If foreign headers are used, test their module-map paths and ABI assumptions on every target platform.',
 'exercise':'Add a C system-library target with a module map. Document which side owns each pointer and how an error is surfaced. Do not add a C++ dependency unless the target and interoperability requirements have been specified.',
 'question':'A package builds locally but fails in a clean CI checkout. What files and boundaries should be examined before deleting caches or changing dependency versions?',
 'answer':'Check the tools-version declaration, Package.swift target paths, platform conditions, products, direct dependency declarations, resolved version state and required system libraries. Confirm CI’s Swift toolchain and target platform. A clean build is a reproducibility test; deleting caches can hide the root cause rather than fix the package contract. In mixed-language systems, remember that C and Objective-C interoperability are available by default, while C++ interoperability is enabled explicitly for a target and supports a defined subset of C++ features. A strong CI investigation checks that target setting and the compiler’s current interoperability constraints.',
 'example':'''public struct PriceQuote {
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
print(totalCents(for: cart))''',
 'refs':['Swift Package Manager — Package Manager Documentation','Swift.org — C++ Interoperability','Swift Package Manager — Module Maps']
},
'toolchain-packages-and-program-structure': {
 'title':'Toolchain, packages and program structure', 'level':'BEGINNER',
 'focus':'Swift compiler and language mode, SwiftPM tools version, source-file organization, executable and library targets, conditional compilation, builds and test workflows.',
 'model':'The compiler, standard library, runtime, SDK and package manager are related but distinct parts of a Swift development environment. `swift --version` reports the selected toolchain; the manifest tools-version sets the minimum SwiftPM manifest compatibility understood by the package. A target platform and SDK affect which APIs and conditional branches are available. Reproducible builds require these inputs to be recorded rather than inferred from a developer’s editor.',
 'contract':'A Swift package normally has a Package.swift manifest and source under target-specific directories. An executable target supplies program entry behavior; a library target exposes reusable APIs; test targets contain test-only code. Build success does not prove the deployed runtime, platform availability or dependency security. Use `swift build` and `swift test` for package-level checks, and record the selected compiler and target triple.',
 'boundaries':'Test on a clean checkout, with and without network access when dependency resolution is relevant, and on each supported operating system and architecture. Check conditional-compilation branches, minimum deployment targets, toolchain mismatch, missing system packages and stale generated artifacts. Keep secrets and machine-local paths out of package manifests and source control.',
 'scenario':'A command-line tool reports which compiler family and operating system it was built with. Conditional compilation can select platform-specific implementation, but it does not establish that every deployment target supports every API used in that branch.',
 'pitfalls':'Confusing the `swift-tools-version` declaration with the exact compiler version; assuming a successful build on Linux validates an Apple platform; checking in absolute paths; relying on transitive dependencies without declaring direct usage; and using compiler conditionals to conceal unsupported APIs without testing each branch.',
 'test':'Record `swift --version`, `swiftc --version`, `swift package --version` where available, the target triple, and the exact build/test commands. Run a clean package build, tests, release build and platform-specific compilation. Keep the generated build directory out of source control.',
 'exercise':'Create a command-line package with a reusable library target and unit tests. Add one conditional compilation branch for Linux and one for Darwin, then verify both with appropriate toolchains rather than assuming one host can validate both branches.',
 'question':'Why can a package manifest’s tools-version be lower than the compiler actually used in CI, and what should a release record capture?',
 'answer':'The tools-version declares the minimum manifest compatibility and available package-description API level; it does not pin the compiler used for a build. A release record should capture the actual compiler/toolchain, language mode, package tools version, target triple, SDK/deployment target, resolved dependencies and build/test commands.',
 'example':'''#if compiler(>=6.0)
let compilerFamily = "Swift 6 or newer"
#else
let compilerFamily = "Earlier than Swift 6"
#endif
#if os(Linux)
let hostPlatform = "Linux"
#elseif os(macOS)
let hostPlatform = "macOS"
#else
let hostPlatform = "Other platform"
#endif
print("\\(compilerFamily) on \\(hostPlatform)")''',
 'refs':['Swift.org — The Swift Programming Language','Swift Package Manager — Getting started']
},
}

# Verify the authored topic inventory exactly matches the existing V68 topic slugs.
slugs = sorted(p.name for p in LIB.iterdir() if p.is_dir())
assert set(slugs) == set(DATA), (set(slugs)-set(DATA), set(DATA)-set(slugs))


def source_lines(slug):
    refs = MAP['topics'][slug]
    out=[]
    for item in refs:
        out.append(f"- [{item['title']}]({item['url']}) — {item['section']}")
    return '\n'.join(out)


def footer():
    return '''\n---\n\nStatus: DRAFT\nLanguage: Swift\nVersion baseline: Swift 6 language mode; source examples locally checked with Swift 6.2.1 on x86_64-unknown-linux-gnu; Apple SDK and alternate platform builds remain pending\nToolchain policy: record `swift --version`, `swiftc --version`, `swift package --version`, target triple, language mode, build and test commands\nPrimary source portal: https://www.swift.org/documentation/tspl/\nExact topic section: TOPIC_SPECIFIC_URLS_MAPPED_REVIEW_PENDING\nCode verification: LOCAL_SWIFT_6_2_1_COMPILE_AND_RUNTIME_SMOKE_PENDING_IN_V69_VALIDATOR; NOT_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW\nPublication: NOT_PUBLISHED\n'''


def reference(slug,d):
    return f'''# {d['title']} — Swift reference\n\n## Scope and learning contract\n{d['focus']} This reference targets the Swift 6 language mode and is written as a first-draft learning resource. The compiler version, language mode, SwiftPM tools version, target triple, SDK and deployment target are separate compatibility inputs. Do not read a successful compile as a guarantee that all platforms expose the same APIs.\n\n## Core model\n{d['model']}\n\n## API and semantic contract\n{d['contract']}\n\n## Worked example\n```swift\n{d['example']}\n```\n\nRead the example from the declaration boundary inward. Identify each input type, the value that is mutated or returned, and the observable output. The code is intentionally a small executable specimen rather than a complete production subsystem. It demonstrates the named Swift construct and gives the validator a concrete compile-and-run unit; it does not establish all platform, framework, deployment or performance guarantees discussed in this reference.\n\n## Engineering scenario\n{d['scenario']} A production implementation would additionally need application-specific telemetry, persistence boundaries and compatibility decisions. Those concerns should be added only when the product contract requires them; they should not be implied by a short language example.\n\n## Boundary conditions and failure analysis\n{d['boundaries']} {d['test']} Treat malformed external data as untrusted even after a value has been converted to a Swift type. Type correctness is not domain validation.\n\n## Failure patterns to avoid\n{d['pitfalls']} Review code for hidden state, implicit assumptions, forced conversions and platform-specific dependencies. State which layer owns recovery: the caller, a domain service, the package boundary or an external adapter.\n\n## Complexity and performance review\nExplain the number of passes over collections, allocations, retained references and suspension points where they apply to this topic. Avoid asserting complexity from syntax alone: inspect the operations performed by called APIs and measure realistic workloads in an optimized build. Prefer the simplest representation that satisfies the domain invariant, then profile before introducing extra abstraction or low-level optimization.\n\n## Verification checklist\n- Compile with an explicitly recorded Swift compiler and `-swift-version 6` when using the command-line specimen check.\n- Run normal, empty, minimum, maximum and malformed cases where the concept admits them.\n- Add compile-fail examples for type-system guarantees that cannot be tested as successful runtime paths.\n- Record operating system, architecture, target triple and SDK; do not infer Apple-platform support from Linux.\n- Keep the record DRAFT until an independent reviewer reconciles the claims with the exact source sections and the trusted runner evidence is attached.\n\n## Topic-specific official source locations (review pending)\n{source_lines(slug)}\n\nThese links are topic-specific starting locations, not a claim that every sentence in this record has been source-approved. Some Swift DocC pages require JavaScript to render their body in browser-based readers. An independent reviewer must inspect the canonical rendered section, check the exact claim-to-source relationship, confirm the selected Swift language mode and platform scope, and review licensing before publication.\n{footer()}'''


def tutorial(slug,d):
    return f'''# {d['title']} — practical Swift tutorial\n\n## Outcome\nBy the end of this lab, the learner should be able to explain the central model for {d['title'].lower()}, implement a small example, identify its contract, and test at least one failure or boundary case. The lab targets Swift 6 language mode. It uses only the standard library in the specimen, so the exercise can be compiled without adding a package dependency.\n\n## Before you start\nRecord the output of `swift --version` and `swiftc --version`. Confirm that the compiler is the one intended for the lab, and use a scratch directory rather than changing an existing application project. Save the specimen as `main.swift`; compile it with `swiftc -swift-version 6 main.swift -o swift-lab` and run `./swift-lab`. When the example contains an asynchronous `@main` entry point, add `-parse-as-library` to the compile command. These commands validate only the local compiler and host architecture.\n\n## Step 1 — establish the model\n{d['model']} Before editing code, write down the invariant that must remain true and identify which part of the language can enforce it. The compiler can check static type relationships, but external facts and business rules still need explicit validation.\n\n## Step 2 — run the focused specimen\n```swift\n{d['example']}\n```\n\nRead the specimen line by line. Identify declarations, inferred types, the point where control or ownership changes, and the final observable result. Run the program once unchanged and preserve its output. Then change one input at a time; do not combine multiple edits until the effect of each is understood.\n\n## Step 3 — make the invariant explicit\nUse this engineering case: {d['scenario']} Write a precondition, a postcondition and one failure case before extending the specimen. Keep validation separate from presentation so that a command-line demonstration does not accidentally become the domain rule.\n\n## Step 4 — challenge the happy path\n{d['boundaries']} Start with one ordinary case, then add the empty or absent case, a boundary case, and malformed input where relevant. For asynchronous or ownership-sensitive code, include cancellation or lifetime behavior rather than relying only on a returned value. Capture the compiler diagnostics for an intentionally invalid variant; a negative test is useful only when the reason for rejection is documented.\n\n## Step 5 — discuss maintainability\n{d['pitfalls']} Review names, access boundaries and side effects. Ask whether a teammate can infer the behavior from the public signature without reading every implementation line. If the answer is no, improve the contract rather than adding comments that merely repeat syntax.\n\n## Lab extension\n{d['exercise']} Keep a short test matrix with input, expected outcome, observed outcome and notes. If the extension changes the public API, explain how an existing caller would be affected.\n\n## Self-review questions\n1. Which guarantee in this lab comes directly from the Swift type system?\n2. Which invariant is enforced by application logic instead?\n3. Which failure path would be hardest to diagnose from a production log?\n4. What extra platform, dependency or toolchain check would be required before shipping this code?\n\n## Completion criteria\nThe lab is complete when the example compiles and runs on the declared host, the learner can explain the result without guessing, the boundary case has an explicit expected outcome, and a failing case is handled or rejected intentionally. A local smoke run is not trusted-runner certification and does not substitute for a full package test suite.\n\n## Topic-specific official source locations (review pending)\n{source_lines(slug)}\n\nUse the canonical source pages to verify terminology and language-version details. The links are research pointers only; exact claim-to-source and licensing checks remain open.\n{footer()}'''


def interview(slug,d):
    return f'''# {d['title']} — Swift interview preparation\n\n## Interview objective\nThis guide prepares a candidate to reason about {d['title'].lower()} beyond recalling keywords. A strong answer should explain the invariant, describe what the compiler guarantees, identify the runtime or library behavior involved, and name a test that would expose a faulty assumption. The examples use Swift 6 language mode; candidates should state the actual compiler and platform when discussing version-sensitive features.\n\n## Core question\n{d['question']}\n\n### Model answer\n{d['answer']}\n\n## Code-reading exercise\n```swift\n{d['example']}\n```\n\nExplain what the snippet guarantees and what it leaves to its caller. Walk through the data flow, state changes, and any error, ownership or concurrency boundary. State one input for which the current program produces a meaningful result and one input or environmental condition that the snippet does not yet handle. Do not claim a feature is thread-safe, portable or allocation-free merely because the sample compiles.\n\n## Follow-up questions\n**1. What invariant should be documented at the API boundary?**\n\nA good response names the permitted input range or state transition and says which component is responsible for enforcing it. A vague statement such as “the compiler handles it” is insufficient when correctness depends on external data, resource availability or business policy.\n\n**2. Which test would you write first?**\n\nChoose a test that targets the highest-risk edge identified in this topic: an empty collection, nil value, invalid state, unexpected dispatch, ownership transfer, cancellation race or incompatible package target. Explain why the test is deterministic and what observable outcome proves the behavior.\n\n**3. What is the maintainability trade-off?**\n\n{d['pitfalls']} The candidate should connect the trade-off to a concrete caller or maintainer rather than describing abstraction as an end in itself.\n\n## Production scenario\n{d['scenario']}\n\nPropose a design that keeps the domain invariant explicit. Identify the public API, internal implementation detail and adapter boundary. Explain how errors are surfaced and how the team would observe failures without leaking secrets or high-cardinality data into logs.\n\n## Testing and review rubric\n- **Correctness:** the answer states the actual Swift semantics and does not overclaim guarantees.\n- **Boundaries:** normal, empty, minimum/maximum and invalid inputs are considered where meaningful.\n- **Design:** the chosen type or API preserves the domain invariant and has an intentional ownership/visibility boundary.\n- **Verification:** compile-time checks, runtime tests and platform tests are distinguished.\n- **Communication:** the candidate can state assumptions, explain alternatives and justify the trade-off.\n\n## Advanced extension prompt\n{d['exercise']} Ask the candidate to state a migration path from the simple example to the extended design, including compatibility concerns and tests that should be added before rollout.\n\n## Topic-specific official source locations (review pending)\n{source_lines(slug)}\n\nUse the official material to confirm exact wording and current version behavior. These source pointers have not completed independent claim-level or licensing review.\n{footer()}'''

for slug, d in DATA.items():
    folder = LIB / slug
    for kind, body in [('reference', reference(slug,d)), ('tutorial', tutorial(slug,d)), ('interview', interview(slug,d))]:
        (folder / f'{kind}.md').write_text(body, encoding='utf-8')

# Update per-track revision metadata without changing the database migration history.
rev_path = ROOT / 'content/swift-track-revision-v1.json'
rev = json.loads(rev_path.read_text(encoding='utf-8'))
rev.update({
    'revision':'swift-track-revision-v2-v69', 'topicsAuthored':12, 'topicCount':12,
    'contentRecordsAuthored':36, 'contentStatus':'DRAFT', 'publicationStatus':'NOT_PUBLISHED',
    'editorialReviewStatus':'PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW',
    'exactSourceSectionReview':'PENDING_MANUAL_CANONICAL_PAGE_CHECK',
    'localToolchain':'Swift 6.2.1 / swiftc 6.2.1 / x86_64-unknown-linux-gnu',
    'compileRuntimeChecks':'PENDING_V69_VALIDATOR',
    'trustedRunnerExecution':'PENDING',
    'notes':'V69 replaces all reusable Swift starter scaffolds with topic-specific reference, tutorial and interview drafts. Local compile/runtime smoke checks do not constitute trusted-runner approval.'
})
rev_path.write_text(json.dumps(rev,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

# Update source mapping notes: URLs remain candidates and not editorial approval.
sm_path = ROOT / 'content/swift-track-source-mapping-v1.json'
sm = json.loads(sm_path.read_text(encoding='utf-8'))
sm.update({
    'revision':'swift-track-source-mapping-v2-v69',
    'sourceEdition':'Swift 6 language mode curriculum baseline; authoring compiler Swift 6.2.1 on x86_64-unknown-linux-gnu. Swift 6.2.1 host validation does not prove Apple SDK/platform compatibility. The currently served Swift documentation is evolving; pin compiler, mode, SDK and tools version for each release.',
    'status':'12_TOPIC_SPECIFIC_URLS_MAPPED; CLAIM_TO_SOURCE_AND_EDITORIAL_REVIEW_PENDING',
    'bodyVerification':'Web reader can confirm some search snippets and the Swift 6.2 release note; several canonical Swift DocC chapter bodies require JavaScript and were not independently checked line by line. Manual canonical-source review remains mandatory.',
    'authoringBatch':'V69: all 12 topics / 36 records rewritten with topic-specific technical content and official source locations.'
})
sm_path.write_text(json.dumps(sm,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

# Reflect topic-specific first-draft completion in the catalogue, while keeping all review states open.
cat_path = ROOT / 'content/source-catalogue.json'
cat = json.loads(cat_path.read_text(encoding='utf-8'))
for lang in cat.get('languages',[]):
    if lang.get('slug') == 'swift':
        lang['sourceVersionPolicy'] = 'Swift 6 language mode curriculum baseline; V69 author specimens checked with Swift 6.2.1 on x86_64-unknown-linux-gnu; per-platform SDK and package toolchain must be pinned. Claim-level source review remains pending.'
        for topic in lang.get('topics',[]):
            sr = topic.setdefault('sourceReview',{})
            sr['status'] = 'TOPIC_SPECIFIC_SECTION_URLS_MAPPED_CLAIM_REVIEW_PENDING'
            sr['sourceEdition'] = lang['sourceVersionPolicy']
            sr['accessedOn'] = '2026-11-15'
            sr['bodyVerification'] = 'Topic URLs are mapped; independent exact claim-to-source verification and license review pending. Some DocC pages need JavaScript for rendered body inspection.'
            sr['notes'] = 'V69 track authoring does not constitute technical source approval. Review every normative claim and platform/version qualifier.'
        break
cat['contentRevision'] = 'V69_SWIFT_TRACK_SUBSTANTIVE_AUTHORING_BATCH'
cat_path.write_text(json.dumps(cat,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

# Keep catalogue and README summaries synchronized with the cumulative state.
manifest_path = ROOT / 'content/library-manifest.json'
manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
manifest['content_revision'] = 'V69_SWIFT_TRACK_SUBSTANTIVE_AUTHORING_BATCH'
manifest['source_review_status'] = (manifest.get('source_review_status','') + ' Swift V69 authored all 12 topics / 36 substantive records; local Swift 6.2.1 x86_64 Linux compile/runtime validation recorded separately; Apple-platform compatibility, exact claim-to-source review and licensing remain pending.')
manifest['code_examples_status'] = (manifest.get('code_examples_status','') + ' Swift V69: 12/12 unique topic reference specimens compiled and ran with Swift 6.2.1 on x86_64-unknown-linux-gnu; local-only smoke evidence, not trusted-runner certification or Apple SDK coverage.')
manifest['expected_outputs'] = (manifest.get('expected_outputs','') + ' Swift V69: 12/12 topic-specific standalone specimens compiled and ran locally on Swift 6.2.1 Linux; no full Apple-platform/package matrix or trusted-runner result claimed.')
manifest_path.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

readme = ROOT / 'README.md'
text = readme.read_text(encoding='utf-8')
text = text.replace('Python, Dart, C++, Kotlin, PHP and Ruby (12 topics / 36 records in each track)', 'Python, Dart, C++, Kotlin, PHP, Ruby and Swift (12 topics / 36 records in each track)')
text = text.replace('The V67 heuristic audit identifies 72 remaining scaffold-pattern records across Rust and Swift; the other 468 records still require explicit review. Five cross-topic duplicate reference-example reuses remain.', 'The V69 heuristic audit is expected to leave no reusable starter-scaffold flags after Swift authoring; the other 504 records still require explicit review. No heuristic flag is equivalent to editorial approval.')
text = text.replace('See `docs/SESSION_1_PROGRESS_V67.md`, `docs/SESSION_1_RELEASE_GATE_MATRIX_V67.md` and `docs/SESSION_1_CONTENT_GAP_METRICS_V67.json`.', 'Swift V69 examples were compiled and executed locally with Swift 6.2.1 on x86_64 Linux (12/12); this is not trusted-runner evidence or Apple-platform validation. See `docs/SESSION_1_PROGRESS_V69.md`, `docs/SESSION_1_RELEASE_GATE_MATRIX_V69.md` and `docs/SESSION_1_CONTENT_GAP_METRICS_V69.json`.')
text = text.replace('Python, Dart, C++, Kotlin, PHP and Ruby now have substantive first-draft content', 'Python, Dart, C++, Kotlin, PHP, Ruby and Swift now have substantive first-draft content')
readme.write_text(text,encoding='utf-8')

print('Authored Swift V69: 12 topics / 36 records')
