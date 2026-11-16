# Ownership, moves, Copy and borrowing — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Each Rust value has one owner at a time; when the owner leaves scope, its value is dropped unless ownership was moved elsewhere. Assignment and function calls move non-Copy values such as `String`; Copy types such as small integers are copied according to their Copy implementation. Borrowing lets a function use a value without taking ownership. At a given point, safe Rust enforces either multiple shared references or one exclusive mutable reference to a value, subject to lifetime and aliasing rules. A mutable binding is not the same as a mutable reference. Clone is an explicit potentially allocating duplication operation, not an automatic replacement for understanding ownership. Design APIs to take `&T` when they only inspect, `&mut T` when they mutate, and `T` when they need to consume or own the value.

## Focused specimen
```rust
fn byte_count(text: &str) -> usize { text.len() }

fn append_suffix(text: &mut String, suffix: &str) {
    text.push_str(suffix);
}

fn main() {
    let mut message = String::from("rust");
    let before = byte_count(&message);
    append_suffix(&mut message, "acean");
    println!("{before} -> {message}");
}
```

The example borrows the String immutably for inspection and mutably for mutation. `String` owns a heap buffer; `&str` is a borrowed string slice. A move transfers ownership and invalidates the old binding for further use. `Drop` runs when an owned value is dropped; borrowing does not transfer that responsibility.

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
- [The Rust Programming Language — 4.1 What Is Ownership?](https://doc.rust-lang.org/stable/book/ch04-01-what-is-ownership.html) — Ownership, moves, copying and drop scope.
- [The Rust Programming Language — 4.2 References and Borrowing](https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html) — Borrow rules and mutable/immutable references.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
