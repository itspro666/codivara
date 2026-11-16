# References, slices and lifetime relationships — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain references, slices and lifetime relationships in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
A reference is a borrow whose validity is constrained by the lifetime of the referenced value. Lifetime annotations describe relationships between input and output references; they do not extend an object lifetime or perform runtime management. A slice (`&[T]` or `&str`) is a borrowed view over a contiguous region and carries a length, so APIs can accept a range without owning a whole collection. A function returning a reference must make its source relationship expressible in its signature. When multiple input references exist, elision rules apply only in defined cases; explicit annotations clarify otherwise ambiguous relationships. Prefer slices over references to concrete growable containers for read-only APIs. Avoid storing references in long-lived structs unless the lifetime relationship is part of the design and easy to maintain.

## Code to reason about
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

Discuss the type and ownership of every important expression. Identify what the compiler can prove, what is checked at runtime, and what the example does not establish. Do not claim that a specimen proves portability, race freedom, FFI correctness or performance.

## Deep-dive prompts
1. Which guarantees come from the language, which from the standard library, and which from the compiler, runtime or target?
2. What is the most important boundary condition, and how would you test it deterministically?
3. What failure channel is used, and how does the caller preserve useful context?
4. What are the allocation, time, space and concurrency costs?
5. How would you keep the public API stable while changing the implementation?
6. What evidence would you require before deploying this behavior to a different target or toolchain?

## Production scenario
A service tries to return `&str` into a temporary local String. The correct repair is usually to return an owned String or borrow from an input whose lifetime is represented in the function signature—not to add `static` or use unsafe pointers.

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
- [The Rust Programming Language — 4.2 References and Borrowing](https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html) — References and borrow checker constraints.
- [The Rust Programming Language — 4.3 The Slice Type](https://doc.rust-lang.org/stable/book/ch04-03-slices.html) — String and collection slices.
- [The Rust Programming Language — 10.3 Validating References with Lifetimes](https://doc.rust-lang.org/stable/book/ch10-03-lifetime-syntax.html) — Lifetime annotations and reference validity.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
