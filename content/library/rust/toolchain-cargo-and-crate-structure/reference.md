# Cargo packages, crates and reproducible builds — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
Cargo project structure separates a package (manifest and related targets) from crates (compiler units). A package can contain library and binary targets; a workspace coordinates related packages and shares a lockfile and build directory. `Cargo.toml` declares package metadata, edition, targets and dependencies; `Cargo.lock` records a resolved dependency graph for applications and other lockfile-using workflows. `cargo check` type-checks without producing a final executable, `cargo test` compiles and runs test targets, and `cargo build --release` selects the release profile. The Rust edition is a per-package language compatibility setting, not a compiler version. Pinning a toolchain (for example with rust-toolchain.toml), recording target triples and reviewing lockfile changes are separate reproducibility controls.

## Focused specimen
```rust
use std::env;

fn main() {
    let profile = if cfg!(debug_assertions) { "debug" } else { "release" };
    println!("profile={profile}");
    println!("args={}", env::args().count());
}
```

Cargo.toml: [package] name/version/edition; [dependencies]; optional [workspace]. `src/main.rs` defines a binary crate; `src/lib.rs` defines a library crate. Cargo metadata and target discovery are inspectable with `cargo metadata --no-deps --format-version 1`. Use `cargo tree -d` to investigate duplicate dependency versions, not as a substitute for a vulnerability audit.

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
- [The Rust Programming Language — 1.3 Hello, Cargo!](https://doc.rust-lang.org/stable/book/ch01-03-hello-cargo.html) — Cargo project layout, build/run/check commands, dependencies and edition field.
- [The Cargo Book](https://doc.rust-lang.org/cargo/) — Cargo package manager and workspace reference.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
