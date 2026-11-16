# Vectors, maps, iterators and closure capture — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Choose `Vec<T>` for contiguous growable sequences, `VecDeque<T>` for efficient operations at both ends, `HashMap<K,V>` for key lookup without a stable iteration order guarantee, and `BTreeMap<K,V>` when sorted key order is part of the contract. Iterators are lazy: adapters such as `map`, `filter` and `take` describe a pipeline; a consumer such as `collect`, `sum` or `for_each` drives it. Closures capture environment values by shared borrow, mutable borrow or move depending on usage and capture mode. `move` transfers or copies captured values into the closure; it does not automatically make references safe or make the closure thread-safe. Prefer iterator pipelines when they make transformations clear, and use loops when early exits, mutation or debugging are clearer.

## Focused specimen
```rust
use std::collections::BTreeMap;

fn main() {
    let scores = [ ("ada", 91), ("linus", 88), ("grace", 97) ];
    let mut by_name = BTreeMap::new();
    for (name, score) in scores { by_name.insert(name, score); }
    let passed: Vec<_> = by_name.iter()
        .filter(|(_, score)| **score >= 90)
        .map(|(name, score)| (name.to_string(), *score))
        .collect();
    assert_eq!(passed.len(), 2);
    println!("{passed:?}");
}
```

This uses BTreeMap because ordered keys are useful for deterministic output. The iterator borrows map entries; collecting owned names creates a separate result. `HashMap` iteration order is not a stable API contract. Mutation while references into a collection are live is constrained by borrowing rules; restructure the operation or collect keys/values first when appropriate.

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
- [The Rust Programming Language — 8.1 Vectors](https://doc.rust-lang.org/stable/book/ch08-01-vectors.html) — Vector collection and ownership behavior.
- [The Rust Programming Language — 13.2 Iterators](https://doc.rust-lang.org/stable/book/ch13-02-iterators.html) — Iterator adapters and consumption.
- [The Rust Programming Language — 13.1 Closures](https://doc.rust-lang.org/stable/book/ch13-01-closures.html) — Closures and capture behavior.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
