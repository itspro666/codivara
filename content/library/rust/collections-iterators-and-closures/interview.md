# Vectors, maps, iterators and closure capture — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain vectors, maps, iterators and closure capture in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Choose `Vec<T>` for contiguous growable sequences, `VecDeque<T>` for efficient operations at both ends, `HashMap<K,V>` for key lookup without a stable iteration order guarantee, and `BTreeMap<K,V>` when sorted key order is part of the contract. Iterators are lazy: adapters such as `map`, `filter` and `take` describe a pipeline; a consumer such as `collect`, `sum` or `for_each` drives it. Closures capture environment values by shared borrow, mutable borrow or move depending on usage and capture mode. `move` transfers or copies captured values into the closure; it does not automatically make references safe or make the closure thread-safe. Prefer iterator pipelines when they make transformations clear, and use loops when early exits, mutation or debugging are clearer.

## Code to reason about
```rust
use std::collections::BTreeMap;

fn main() {
    let scores = [ ("ada", 91), ("linus", 88), ("grace", 97) ];
    let mut by_name = BTreeMap::new();
    for (name, score) in scores { by_name.insert(name, score); }
    let passed: Vec<_> = by_name.iter()
        .filter(|(_, score)| **score >= 90)
        .map(|(name, score)| (name.to_string(), *score))
        .collect();
    assert_eq!(passed.len(), 2);
    println!("{passed:?}");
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
A report differs between runs because it assumes HashMap iteration order. Decide whether order is semantically relevant; use an explicitly ordered structure or sort at the presentation boundary. Test empty input, duplicate keys and large collections.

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
- [The Rust Programming Language — 8.1 Vectors](https://doc.rust-lang.org/stable/book/ch08-01-vectors.html) — Vector collection and ownership behavior.
- [The Rust Programming Language — 13.2 Iterators](https://doc.rust-lang.org/stable/book/ch13-02-iterators.html) — Iterator adapters and consumption.
- [The Rust Programming Language — 13.1 Closures](https://doc.rust-lang.org/stable/book/ch13-01-closures.html) — Closures and capture behavior.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
