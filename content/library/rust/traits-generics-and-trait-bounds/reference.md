# Generic abstractions, traits and trait bounds — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Generics express algorithms over types while preserving static type information. A trait defines shared behavior; an implementation supplies that behavior for a concrete type. Trait bounds constrain which generic arguments are accepted, and `where` clauses can make complex bounds readable. Monomorphization commonly produces specialized code for generic uses, while `dyn Trait` uses dynamic dispatch through a trait object and requires object-safe methods. `impl Trait` can expose an opaque concrete return type or express argument bounds. Associated types connect a trait implementation to one selected type; generic trait parameters allow multiple implementations with different type arguments. Avoid designing traits before identifying the behavior boundary: a small capability trait is often easier to test and evolve than a broad “service” interface.

## Focused specimen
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

The generic `report` function is statically dispatched for each concrete `T` and requires only the Score capability. The implementation guards the zero-total boundary and uses saturating multiplication to avoid integer wraparound. That policy is illustrative; production scoring should also define whether correct may exceed total and whether integer rounding is acceptable.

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
- [The Rust Programming Language — 10.1 Generic Data Types](https://doc.rust-lang.org/stable/book/ch10-01-syntax.html) — Generic types, functions and methods.
- [The Rust Programming Language — 10.2 Traits](https://doc.rust-lang.org/stable/book/ch10-02-traits.html) — Trait definitions, implementations and trait bounds.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
