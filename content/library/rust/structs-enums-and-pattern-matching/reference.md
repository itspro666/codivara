# Structs, enums and exhaustive pattern matching — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Structs group named fields into a domain value; tuple structs and unit structs support different representation and intent. Enums model a value that is exactly one of several variants and can carry data per variant. Pattern matching with `match` is exhaustive, forcing code to account for every variant or use an explicit wildcard when that is genuinely appropriate. `if let` and `let ... else` are useful when one pattern is the primary path. Derive macros can implement common traits such as Debug, Clone, PartialEq and Eq when field types support them. Keep invariants in constructors or private fields when arbitrary combinations would represent invalid states. Avoid using a stringly typed status when an enum expresses the finite state space more safely.

## Focused specimen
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

The enum makes impossible combinations harder to represent: a tracking identifier exists only for the InTransit variant, and a failure reason exists only for Failed. Matching on `&DeliveryState` borrows the value; matching by value may move fields depending on the pattern.

## Engineering invariants
- State the inputs, outputs, ownership and mutation behavior of each public operation.
- Identify which assumptions are enforced statically and which require runtime validation.
- Define failure behavior explicitly; do not silently discard errors.
- Bound memory, CPU, recursion, concurrency and external input sizes where relevant.
- Preserve deterministic behavior where ordering is part of the product contract.

## Boundary and failure analysis
Consider empty and minimum inputs, maximum representable values, malformed external data, repeated calls, resource exhaustion and cleanup. Select cases relevant to this topic rather than mechanically applying every case. For unsafe/FFI code, include invalid pointer, alignment, lifetime, ABI and ownership assumptions. For concurrency, include panic, cancellation, contention and shutdown.

## Review checklist
- [ ] Exact Rust edition, compiler version, target and dependency state recorded.
- [ ] Example compiled on the pinned toolchain; warnings reviewed.
- [ ] Normal, boundary and failure behavior tested.
- [ ] Claims mapped to exact official source sections.
- [ ] Security, resource and compatibility implications reviewed.
- [ ] Independent editorial approval and trusted-runner evidence attached.


## Compatibility and scope
This curriculum uses the Rust 2024 edition. The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12. These are documentation/release reference points, not evidence that this environment has either compiler. Pin the exact `rustc`, Cargo, target triple, edition and dependency lock state in any execution record. Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Rust Programming Language — 5.1 Defining and Instantiating Structs](https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html) — Struct data types and fields.
- [The Rust Programming Language — 6.2 The match Control Flow Construct](https://doc.rust-lang.org/stable/book/ch06-02-match.html) — Enum matching and exhaustive control flow.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
