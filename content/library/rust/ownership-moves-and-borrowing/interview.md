# Ownership, moves, Copy and borrowing — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain ownership, moves, copy and borrowing in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Each Rust value has one owner at a time; when the owner leaves scope, its value is dropped unless ownership was moved elsewhere. Assignment and function calls move non-Copy values such as `String`; Copy types such as small integers are copied according to their Copy implementation. Borrowing lets a function use a value without taking ownership. At a given point, safe Rust enforces either multiple shared references or one exclusive mutable reference to a value, subject to lifetime and aliasing rules. A mutable binding is not the same as a mutable reference. Clone is an explicit potentially allocating duplication operation, not an automatic replacement for understanding ownership. Design APIs to take `&T` when they only inspect, `&mut T` when they mutate, and `T` when they need to consume or own the value.

## Code to reason about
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

Discuss the type and ownership of every important expression. Identify what the compiler can prove, what is checked at runtime, and what the example does not establish. Do not claim that a specimen proves portability, race freedom, FFI correctness or performance.

## Deep-dive prompts
1. Which guarantees come from the language, which from the standard library, and which from the compiler, runtime or target?
2. What is the most important boundary condition, and how would you test it deterministically?
3. What failure channel is used, and how does the caller preserve useful context?
4. What are the allocation, time, space and concurrency costs?
5. How would you keep the public API stable while changing the implementation?
6. What evidence would you require before deploying this behavior to a different target or toolchain?

## Production scenario
A cache API clones large payloads on every read to avoid borrow-checker errors. Revisit ownership and lifetimes first: return a borrowed view only when the cache lifetime can support it, or use an explicit shared ownership type when cross-task ownership is truly required. Measure allocation costs.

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
- [The Rust Programming Language — 4.1 What Is Ownership?](https://doc.rust-lang.org/stable/book/ch04-01-what-is-ownership.html) — Ownership, moves, copying and drop scope.
- [The Rust Programming Language — 4.2 References and Borrowing](https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html) — Borrow rules and mutable/immutable references.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
