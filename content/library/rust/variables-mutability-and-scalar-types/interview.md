# Bindings, mutability, shadowing and primitive types — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain bindings, mutability, shadowing and primitive types in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
A `let` binding is immutable unless declared `mut`; this is a property of the binding, not a claim that every value is deeply immutable. Shadowing creates a new binding with the same name and may change its type, while mutation changes the value behind a mutable binding. Rust has signed and unsigned integer widths, `isize`/`usize`, `f32`/`f64`, `bool`, and `char` (a Unicode scalar value, not a grapheme cluster). Tuple and array types are fixed-size compound values; arrays have a compile-time length. Integer inference and defaulting can hide assumptions, so annotate public interfaces and conversions. Checked arithmetic (`checked_add`) is preferable when overflow is an expected boundary; ordinary overflow behavior depends on build settings and operation context, so do not rely on debug-only panic behavior as a production validation strategy.

## Code to reason about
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

Discuss the type and ownership of every important expression. Identify what the compiler can prove, what is checked at runtime, and what the example does not establish. Do not claim that a specimen proves portability, race freedom, FFI correctness or performance.

## Deep-dive prompts
1. Which guarantees come from the language, which from the standard library, and which from the compiler, runtime or target?
2. What is the most important boundary condition, and how would you test it deterministically?
3. What failure channel is used, and how does the caller preserve useful context?
4. What are the allocation, time, space and concurrency costs?
5. How would you keep the public API stable while changing the implementation?
6. What evidence would you require before deploying this behavior to a different target or toolchain?

## Production scenario
A request parameter parses as an integer but a later addition overflows or a negative value is cast to a huge unsigned number. Validate sign and range before conversion, use checked arithmetic, and test zero, maximum, malformed and out-of-range values.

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
- [The Rust Programming Language — 3.1 Variables and Mutability](https://doc.rust-lang.org/stable/book/ch03-01-variables-and-mutability.html) — Bindings, mutability, shadowing and compiler checks.
- [The Rust Programming Language — 3.2 Data Types](https://doc.rust-lang.org/stable/book/ch03-02-data-types.html) — Scalar and compound data types.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
