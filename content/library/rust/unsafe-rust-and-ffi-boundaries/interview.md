# Unsafe operations, invariants and foreign-function interfaces — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain unsafe operations, invariants and foreign-function interfaces in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Unsafe Rust permits operations whose safety cannot be fully checked by the compiler, including raw-pointer dereference, calling unsafe functions, accessing mutable statics and implementing unsafe traits. An `unsafe` block is a promise by the programmer that the operation’s preconditions are upheld; it does not disable all borrow checking or make undefined behavior acceptable. Keep unsafe blocks small and place a `// SAFETY:` explanation beside each one, stating pointer validity, alignment, initialization, aliasing, lifetime and thread-safety assumptions as relevant. FFI adds ABI, layout, ownership and error-conversion obligations. Use `#[repr(C)]` for C-compatible layout where required, exact matching types and calling convention, and explicit ownership rules for allocated memory. Never unwind across an ABI boundary unless the selected ABI and both sides explicitly support it. Validate pointers and lengths before constructing slices; a non-null pointer alone does not prove validity.

## Code to reason about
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

Discuss the type and ownership of every important expression. Identify what the compiler can prove, what is checked at runtime, and what the example does not establish. Do not claim that a specimen proves portability, race freedom, FFI correctness or performance.

## Deep-dive prompts
1. Which guarantees come from the language, which from the standard library, and which from the compiler, runtime or target?
2. What is the most important boundary condition, and how would you test it deterministically?
3. What failure channel is used, and how does the caller preserve useful context?
4. What are the allocation, time, space and concurrency costs?
5. How would you keep the public API stable while changing the implementation?
6. What evidence would you require before deploying this behavior to a different target or toolchain?

## Production scenario
A C library returns a pointer and length pair. Define who owns the allocation, how it is freed, whether length is bounded, whether the pointer may be null, and how errors are represented. Copy data into owned Rust values at the boundary when that simplifies lifetime and trust assumptions. Test ABI/layout with the actual target and C compiler.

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
- [The Rust Programming Language — 20.1 Unsafe Rust](https://doc.rust-lang.org/stable/book/ch20-01-unsafe-rust.html) — Unsafe superpowers and unsafe blocks/functions.
- [The Rustonomicon — FFI](https://doc.rust-lang.org/nomicon/ffi.html) — Foreign-function interface and safety boundary obligations.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
