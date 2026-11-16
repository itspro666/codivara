# Cargo packages, crates and reproducible builds — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain cargo packages, crates and reproducible builds in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Cargo project structure separates a package (manifest and related targets) from crates (compiler units). A package can contain library and binary targets; a workspace coordinates related packages and shares a lockfile and build directory. `Cargo.toml` declares package metadata, edition, targets and dependencies; `Cargo.lock` records a resolved dependency graph for applications and other lockfile-using workflows. `cargo check` type-checks without producing a final executable, `cargo test` compiles and runs test targets, and `cargo build --release` selects the release profile. The Rust edition is a per-package language compatibility setting, not a compiler version. Pinning a toolchain (for example with rust-toolchain.toml), recording target triples and reviewing lockfile changes are separate reproducibility controls.

## Code to reason about
```rust
use std::env;

fn main() {
    let profile = if cfg!(debug_assertions) { "debug" } else { "release" };
    println!("profile={profile}");
    println!("args={}", env::args().count());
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
A CI build succeeds locally but fails on a clean agent because an undeclared generated file or unpinned dependency was present. Reproduce from a clean checkout, inspect manifest/lockfile/toolchain/target, run locked builds and tests, and make generation explicit. Do not commit credentials or machine-specific absolute paths.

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
- [The Rust Programming Language — 1.3 Hello, Cargo!](https://doc.rust-lang.org/stable/book/ch01-03-hello-cargo.html) — Cargo project layout, build/run/check commands, dependencies and edition field.
- [The Cargo Book](https://doc.rust-lang.org/cargo/) — Cargo package manager and workspace reference.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
