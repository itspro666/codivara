# References, slices and lifetime relationships — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
A reference is a borrow whose validity is constrained by the lifetime of the referenced value. Lifetime annotations describe relationships between input and output references; they do not extend an object lifetime or perform runtime management. A slice (`&[T]` or `&str`) is a borrowed view over a contiguous region and carries a length, so APIs can accept a range without owning a whole collection. A function returning a reference must make its source relationship expressible in its signature. When multiple input references exist, elision rules apply only in defined cases; explicit annotations clarify otherwise ambiguous relationships. Prefer slices over references to concrete growable containers for read-only APIs. Avoid storing references in long-lived structs unless the lifetime relationship is part of the design and easy to maintain.

## Focused specimen
```rust
fn longest<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() >= right.len() { left } else { right }
}

fn sum_window(values: &[i32], start: usize, end: usize) -> Option<i32> {
    let window = values.get(start..end)?;
    Some(window.iter().sum())
}

fn main() {
    let words = ["borrow", "safely"];
    println!("{}", longest(words[0], words[1]));
    assert_eq!(sum_window(&[2, 3, 5, 7], 1, 3), Some(8));
}
```

The shared lifetime 'a means the returned reference is valid for no longer than the shorter of the two input borrows. It does not promise that both inputs have identical physical storage or that the result is static. `get` returns `Option` for an out-of-range slice rather than panicking. Range endpoints must form a valid range.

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
- [The Rust Programming Language — 4.2 References and Borrowing](https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html) — References and borrow checker constraints.
- [The Rust Programming Language — 4.3 The Slice Type](https://doc.rust-lang.org/stable/book/ch04-03-slices.html) — String and collection slices.
- [The Rust Programming Language — 10.3 Validating References with Lifetimes](https://doc.rust-lang.org/stable/book/ch10-03-lifetime-syntax.html) — Lifetime annotations and reference validity.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
