# Declarative macros, futures and performance profiles — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain declarative macros, futures and performance profiles in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Declarative `macro_rules!` macros expand syntax at compile time and can accept repeated or structured token patterns. They should be narrowly scoped, hygienic in their identifiers and documented for expansion behavior; macros are not a substitute for ordinary functions when a function expresses the behavior. An `async fn` returns a Future; it does not run the work by itself. A runtime/executor polls futures and supplies facilities such as timers and I/O, so examples using Tokio or async-std must pin and explain that dependency. `await` suspends the current future until the awaited future can make progress; it does not inherently create a new thread. Cargo profiles control optimization/debug settings, but benchmark conclusions require representative workloads, warmup, repeatability and measurement of allocations/latency. Optimize measured bottlenecks, not code appearance.

## Code to reason about
```rust
macro_rules! make_pair {
    ($name:ident, $left:ty, $right:ty) => {
        struct $name { left: $left, right: $right }
    };
}

make_pair!(Coordinates, i32, i32);

async fn double_after_ready(value: u32) -> u32 {
    value * 2
}

fn main() {
    let point = Coordinates { left: 3, right: 4 };
    assert_eq!(point.left + point.right, 7);
    // Constructing a future is synchronous; polling requires an executor.
    let _future = double_after_ready(21);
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
A team introduces async for CPU-heavy image processing and expects parallelism. Explain that async primarily models cooperative suspension; CPU-bound parallel work needs an appropriate thread pool or parallel algorithm, bounded concurrency and backpressure. Benchmark before choosing an executor or profile settings.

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
- [The Rust Programming Language — 20.5 Macros](https://doc.rust-lang.org/stable/book/ch20-05-macros.html) — Declarative and procedural macro concepts as covered in the Book.
- [The Rust Programming Language — 17.1 Futures and Async Syntax](https://doc.rust-lang.org/stable/book/ch17-01-futures-and-syntax.html) — Futures, async/await and executor distinction; exact subsection appears in the current Book TOC.
- [The Rust Programming Language — 14.1 Release Profiles](https://doc.rust-lang.org/stable/book/ch14-01-release-profiles.html) — Cargo build profiles and optimization settings.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
