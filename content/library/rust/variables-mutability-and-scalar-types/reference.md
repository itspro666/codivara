# Bindings, mutability, shadowing and primitive types — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
A `let` binding is immutable unless declared `mut`; this is a property of the binding, not a claim that every value is deeply immutable. Shadowing creates a new binding with the same name and may change its type, while mutation changes the value behind a mutable binding. Rust has signed and unsigned integer widths, `isize`/`usize`, `f32`/`f64`, `bool`, and `char` (a Unicode scalar value, not a grapheme cluster). Tuple and array types are fixed-size compound values; arrays have a compile-time length. Integer inference and defaulting can hide assumptions, so annotate public interfaces and conversions. Checked arithmetic (`checked_add`) is preferable when overflow is an expected boundary; ordinary overflow behavior depends on build settings and operation context, so do not rely on debug-only panic behavior as a production validation strategy.

## Focused specimen
```rust
fn main() {
    let raw = "42";
    let parsed: u32 = raw.parse().expect("validated numeric input");
    let mut total = parsed;
    total = total.checked_add(8).expect("sum fits u32");
    let label = format!("total-{total}");
    println!("{label}");
}
```

Prefer explicit types at external boundaries. `parse::<T>()` returns `Result<T, _>`; it does not make untrusted input valid by itself. `usize` is appropriate for indexing and collection lengths, not a portable serialized integer width. `char` stores one Unicode scalar; user-perceived text operations generally need grapheme-aware libraries.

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
- [The Rust Programming Language — 3.1 Variables and Mutability](https://doc.rust-lang.org/stable/book/ch03-01-variables-and-mutability.html) — Bindings, mutability, shadowing and compiler checks.
- [The Rust Programming Language — 3.2 Data Types](https://doc.rust-lang.org/stable/book/ch03-02-data-types.html) — Scalar and compound data types.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
