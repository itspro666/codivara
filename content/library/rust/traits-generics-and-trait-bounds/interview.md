# Generic abstractions, traits and trait bounds — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain generic abstractions, traits and trait bounds in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Generics express algorithms over types while preserving static type information. A trait defines shared behavior; an implementation supplies that behavior for a concrete type. Trait bounds constrain which generic arguments are accepted, and `where` clauses can make complex bounds readable. Monomorphization commonly produces specialized code for generic uses, while `dyn Trait` uses dynamic dispatch through a trait object and requires object-safe methods. `impl Trait` can expose an opaque concrete return type or express argument bounds. Associated types connect a trait implementation to one selected type; generic trait parameters allow multiple implementations with different type arguments. Avoid designing traits before identifying the behavior boundary: a small capability trait is often easier to test and evolve than a broad “service” interface.

## Code to reason about
```rust
trait Score {
    fn score(&self) -> u32;
}

struct Quiz { correct: u32, total: u32 }
impl Score for Quiz {
    fn score(&self) -> u32 {
        if self.total == 0 { 0 } else { self.correct.saturating_mul(100) / self.total }
    }
}

fn report<T: Score>(item: &T) -> String {
    format!("score={}", item.score())
}

fn main() {
    let quiz = Quiz { correct: 8, total: 10 };
    assert_eq!(report(&quiz), "score=80");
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
A library wants plugins with runtime-selected implementations. Explain when `Box<dyn Trait>` is appropriate, which trait methods must be object-safe, and what dynamic dispatch and ownership costs are acceptable. Do not erase types merely to avoid learning generic bounds.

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
- [The Rust Programming Language — 10.1 Generic Data Types](https://doc.rust-lang.org/stable/book/ch10-01-syntax.html) — Generic types, functions and methods.
- [The Rust Programming Language — 10.2 Traits](https://doc.rust-lang.org/stable/book/ch10-02-traits.html) — Trait definitions, implementations and trait bounds.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
