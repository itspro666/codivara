# Threads, shared state, Send and Sync — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain threads, shared state, send and sync in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
Rust concurrency combines ownership transfer, message passing and synchronized shared state. `Send` indicates a value may be transferred safely between threads; `Sync` indicates shared references to a value may be sent safely between threads. These are auto traits for many types, but not every type is Send or Sync (for example, `Rc<T>` is not thread-safe). `Arc<T>` provides atomic reference counting, not interior mutability; combine it with a synchronization primitive such as `Mutex<T>` when shared mutation is required. A mutex guard must be held for the shortest practical scope, and lock ordering must be consistent to avoid deadlocks. Thread panics and poisoned locks require explicit policy. Async tasks are not synonymous with OS threads; executor and runtime semantics must be considered separately.

## Code to reason about
```rust
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let total = Arc::new(Mutex::new(0_u64));
    let mut workers = Vec::new();
    for _ in 0..4 {
        let shared = Arc::clone(&total);
        workers.push(thread::spawn(move || {
            let mut guard = shared.lock().expect("counter mutex poisoned");
            *guard += 25;
        }));
    }
    for worker in workers { worker.join().expect("worker panicked"); }
    assert_eq!(*total.lock().expect("counter mutex poisoned"), 100);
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
A worker pool deadlocks under load after two locks are acquired in opposite orders. Define a global lock order, reduce critical sections, avoid blocking I/O while holding locks and add stress tests with timeouts. Document what happens when a worker panics.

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
- [The Rust Programming Language — 16 Fearless Concurrency](https://doc.rust-lang.org/stable/book/ch16-00-concurrency.html) — Threads, message passing and shared-state concurrency.
- [The Rust Programming Language — 16.4 Send and Sync](https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-sync-and-send.html) — Send and Sync marker traits; exact subsection listed in the official Book TOC.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
