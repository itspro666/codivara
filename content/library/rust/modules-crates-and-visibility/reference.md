# Packages, crates, modules and visibility — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
A Cargo package is described by a manifest and can contain one or more crates/targets. A crate is a compilation unit and root of a module tree. Modules organize names and control privacy; items are private by default, and `pub` exposes an item subject to its containing module path. `pub(crate)`, `pub(super)` and `pub(in path)` express narrower visibility. `use` brings paths into scope but does not itself change visibility. Re-exporting with `pub use` deliberately creates a public facade and should be treated as API design. Keep implementation modules private where possible and expose stable domain operations rather than internal storage details. Circular module dependencies and broad visibility often signal unclear ownership of responsibilities.

## Focused specimen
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

The field remains private even though the type and methods are public. Callers must use the constructor and accessor, allowing the module to add validation later without exposing representation. In a multi-file crate, `mod billing;` declares a module whose source is placed in the corresponding file or directory.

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
- [The Rust Programming Language — 7.1 Packages and Crates](https://doc.rust-lang.org/stable/book/ch07-01-packages-and-crates.html) — Packages, crates and Cargo conventions.
- [The Rust Programming Language — 7.2 Modules](https://doc.rust-lang.org/stable/book/ch07-02-defining-modules-to-control-scope-and-privacy.html) — Module tree, scope and privacy.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
