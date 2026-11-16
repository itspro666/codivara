# Unsafe operations, invariants and foreign-function interfaces — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Unsafe Rust permits operations whose safety cannot be fully checked by the compiler, including raw-pointer dereference, calling unsafe functions, accessing mutable statics and implementing unsafe traits. An `unsafe` block is a promise by the programmer that the operation’s preconditions are upheld; it does not disable all borrow checking or make undefined behavior acceptable. Keep unsafe blocks small and place a `// SAFETY:` explanation beside each one, stating pointer validity, alignment, initialization, aliasing, lifetime and thread-safety assumptions as relevant. FFI adds ABI, layout, ownership and error-conversion obligations. Use `#[repr(C)]` for C-compatible layout where required, exact matching types and calling convention, and explicit ownership rules for allocated memory. Never unwind across an ABI boundary unless the selected ABI and both sides explicitly support it. Validate pointers and lengths before constructing slices; a non-null pointer alone does not prove validity.

## Focused specimen
```rust
use std::ptr::NonNull;

// The caller must ensure the pointer remains valid and uniquely writable.
unsafe fn write_byte(destination: NonNull<u8>, value: u8) {
    // SAFETY: upheld by the documented caller contract; pointer is non-null.
    unsafe { destination.as_ptr().write(value); }
}

fn main() {
    let mut byte = 0_u8;
    let pointer = NonNull::from(&mut byte);
    // SAFETY: pointer refers to the live local byte and no competing access occurs.
    unsafe { write_byte(pointer, 7); }
    assert_eq!(byte, 7);
}
```

This deliberately narrow example demonstrates a raw write, not a complete FFI boundary. The unsafe function contract still requires the caller to guarantee that the pointer is valid for writing for the duration of the operation and that aliasing rules are respected. `NonNull` only encodes non-nullness; it does not prove allocation validity.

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
- [The Rust Programming Language — 20.1 Unsafe Rust](https://doc.rust-lang.org/stable/book/ch20-01-unsafe-rust.html) — Unsafe superpowers and unsafe blocks/functions.
- [The Rustonomicon — FFI](https://doc.rust-lang.org/nomicon/ffi.html) — Foreign-function interface and safety boundary obligations.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
