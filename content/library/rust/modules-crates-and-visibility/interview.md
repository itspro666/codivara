# Packages, crates, modules and visibility — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain packages, crates, modules and visibility in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
A Cargo package is described by a manifest and can contain one or more crates/targets. A crate is a compilation unit and root of a module tree. Modules organize names and control privacy; items are private by default, and `pub` exposes an item subject to its containing module path. `pub(crate)`, `pub(super)` and `pub(in path)` express narrower visibility. `use` brings paths into scope but does not itself change visibility. Re-exporting with `pub use` deliberately creates a public facade and should be treated as API design. Keep implementation modules private where possible and expose stable domain operations rather than internal storage details. Circular module dependencies and broad visibility often signal unclear ownership of responsibilities.

## Code to reason about
```rust
mod billing {
    pub struct Invoice { amount_cents: u64 }

    impl Invoice {
        pub fn new(amount_cents: u64) -> Self { Self { amount_cents } }
        pub fn amount_cents(&self) -> u64 { self.amount_cents }
    }
}

fn main() {
    let invoice = billing::Invoice::new(1250);
    assert_eq!(invoice.amount_cents(), 1250);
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
A refactor moves an internal module and downstream crates break because implementation paths were public. Introduce a stable re-export facade, deprecate old paths deliberately and add compile-time API tests for supported imports.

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
- [The Rust Programming Language — 7.1 Packages and Crates](https://doc.rust-lang.org/stable/book/ch07-01-packages-and-crates.html) — Packages, crates and Cargo conventions.
- [The Rust Programming Language — 7.2 Modules](https://doc.rust-lang.org/stable/book/ch07-02-defining-modules-to-control-scope-and-privacy.html) — Module tree, scope and privacy.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
