# Threads, shared state, Send and Sync — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Rust concurrency combines ownership transfer, message passing and synchronized shared state. `Send` indicates a value may be transferred safely between threads; `Sync` indicates shared references to a value may be sent safely between threads. These are auto traits for many types, but not every type is Send or Sync (for example, `Rc<T>` is not thread-safe). `Arc<T>` provides atomic reference counting, not interior mutability; combine it with a synchronization primitive such as `Mutex<T>` when shared mutation is required. A mutex guard must be held for the shortest practical scope, and lock ordering must be consistent to avoid deadlocks. Thread panics and poisoned locks require explicit policy. Async tasks are not synonymous with OS threads; executor and runtime semantics must be considered separately.

## Focused specimen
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

Arc shares ownership across threads; Mutex serializes access to the counter. `join` observes worker completion and propagates a panic as a Result. The example uses a single lock and therefore avoids lock-order cycles, but production code must define poison recovery, timeout/cancellation behavior, contention and shutdown policy.

## Engineering invariants
- State the inputs, outputs, ownership and mutation behavior of each public operation.
- Identify which assumptions are enforced statically and which require runtime validation.
- Define failure behavior explicitly; do not silently discard errors.
- Bound memory, CPU, recursion, concurrency and external input sizes where relevant.
- Preserve deterministic behavior where ordering is part of the product contract.

## Boundary and failure analysis
Consider empty and minimum inputs, maximum representable values, malformed external data, repeated calls, resource exhaustion and cleanup. Select cases relevant to this topic rather than mechanically applying every case. For unsafe/FFI code, include invalid pointer, alignment, lifetime, ABI and ownership assumptions. For concurrency, include panic, cancellation, contention and shutdown.

## Review checklist
- [ ] Exact Rust edition, compiler version, target and dependency state recorded.
- [ ] Example compiled on the pinned toolchain; warnings reviewed.
- [ ] Normal, boundary and failure behavior tested.
- [ ] Claims mapped to exact official source sections.
- [ ] Security, resource and compatibility implications reviewed.
- [ ] Independent editorial approval and trusted-runner evidence attached.


## Compatibility and scope
This curriculum uses the Rust 2024 edition. The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12. These are documentation/release reference points, not evidence that this environment has either compiler. Pin the exact `rustc`, Cargo, target triple, edition and dependency lock state in any execution record. Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.

## Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending)
- [The Rust Programming Language — 16 Fearless Concurrency](https://doc.rust-lang.org/stable/book/ch16-00-concurrency.html) — Threads, message passing and shared-state concurrency.
- [The Rust Programming Language — 16.4 Send and Sync](https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-sync-and-send.html) — Send and Sync marker traits; exact subsection listed in the official Book TOC.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
