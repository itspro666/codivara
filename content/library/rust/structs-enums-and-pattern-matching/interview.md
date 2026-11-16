# Structs, enums and exhaustive pattern matching — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain structs, enums and exhaustive pattern matching in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Structs group named fields into a domain value; tuple structs and unit structs support different representation and intent. Enums model a value that is exactly one of several variants and can carry data per variant. Pattern matching with `match` is exhaustive, forcing code to account for every variant or use an explicit wildcard when that is genuinely appropriate. `if let` and `let ... else` are useful when one pattern is the primary path. Derive macros can implement common traits such as Debug, Clone, PartialEq and Eq when field types support them. Keep invariants in constructors or private fields when arbitrary combinations would represent invalid states. Avoid using a stringly typed status when an enum expresses the finite state space more safely.

## Code to reason about
```rust
#[derive(Debug, PartialEq)]
enum DeliveryState {
    Queued,
    InTransit { tracking_id: String },
    Delivered,
    Failed(String),
}

fn customer_message(state: &DeliveryState) -> &str {
    match state {
        DeliveryState::Queued => "Order queued",
        DeliveryState::InTransit { .. } => "Order in transit",
        DeliveryState::Delivered => "Delivered",
        DeliveryState::Failed(_) => "Delivery needs attention",
    }
}

fn main() {
    let state = DeliveryState::InTransit { tracking_id: "ZX-8".into() };
    assert_eq!(customer_message(&state), "Order in transit");
}
```

Discuss the type and ownership of every important expression. Identify what the compiler can prove, what is checked at runtime, and what the example does not establish. Do not claim that a specimen proves portability, race freedom, FFI correctness or performance.

## Deep-dive prompts
1. Which guarantees come from the language, which from the standard library, and which from the compiler, runtime or target?
2. What is the most important boundary condition, and how would you test it deterministically?
3. What failure channel is used, and how does the caller preserve useful context?
4. What are the allocation, time, space and concurrency costs?
5. How would you keep the public API stable while changing the implementation?
6. What evidence would you require before deploying this behavior to a different target or toolchain?

## Production scenario
A payment workflow uses booleans such as paid, refunded and failed, allowing contradictory states. Replace them with a state enum and define legal transitions explicitly; add tests for every variant and transition.

A strong answer identifies the invariant first, names the exact Rust/API mechanism, gives a focused example, distinguishes static from runtime guarantees, covers failure and resource limits, and proposes reproducible tests. For concurrent code, discuss Send/Sync, lock scope, cancellation and shutdown. For unsafe/FFI, state each safety precondition and ABI/ownership contract. For async, identify the executor and explain polling rather than equating async with parallel threads.

## Evaluation rubric
- 0–2: terminology and language/API contract are accurate.
- 0–2: ownership, types, visibility or execution model is explained correctly.
- 0–2: meaningful boundary and failure cases are identified.
- 0–2: tests and reproducibility evidence are specific.
- 0–2: security, performance and maintainability trade-offs are addressed.
A response with an unsupported claim about undefined behavior, FFI safety, thread safety or runtime execution cannot receive full credit.


## Compatibility and scope
This curriculum uses the Rust 2024 edition. The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12. These are documentation/release reference points, not evidence that this environment has either compiler. Pin the exact `rustc`, Cargo, target triple, edition and dependency lock state in any execution record. Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.

## Topic-specific official source locations (review pending)
- [The Rust Programming Language — 5.1 Defining and Instantiating Structs](https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html) — Struct data types and fields.
- [The Rust Programming Language — 6.2 The match Control Flow Construct](https://doc.rust-lang.org/stable/book/ch06-02-match.html) — Enum matching and exhaustive control flow.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
