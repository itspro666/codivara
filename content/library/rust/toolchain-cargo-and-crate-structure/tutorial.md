# Practical lab — Cargo packages, crates and reproducible builds

Status: DRAFT
Publication: NOT_PUBLISHED

## Measurable outcomes
After this lab, a learner should be able to explain the topic's core contract, modify a focused Rust specimen, identify at least two failure modes and design repeatable tests. Completion requires evidence from the stated compiler and target, not merely reading the source.

## Prerequisites and safe setup
- Install Rust with rustup; record `rustc --version`, `cargo --version` and `rustc -vV`.
- Create a disposable package with `cargo new rust-topic-lab`; set `edition = "2024"` in Cargo.toml.
- Keep experiments isolated from production data and credentials. Do not add dependencies unless the lab requires them; commit Cargo.lock for an application-style reproducible exercise.

## Starter specimen
```rust
use std::env;

fn main() {
    let profile = if cfg!(debug_assertions) { "debug" } else { "release" };
    println!("profile={profile}");
    println!("args={}", env::args().count());
}
```

## Guided investigation
1. Explain each type, binding, ownership transfer, trait bound, module boundary or execution step relevant to the specimen.
2. Predict compiler behavior before running it. Record whether the program compiles and distinguish compiler diagnostics from runtime failures.
3. Run `cargo fmt --check`, `cargo check --locked` and `cargo test --locked`; record exact commands, versions and exit codes. If the project has no lockfile or dependencies, state that fact rather than implying dependency resolution was tested.
4. Add a normal assertion that captures the expected contract.
5. Add a topic-specific boundary case: zero/empty values, an absent variant, an out-of-range slice, duplicate keys, a poisoned lock or a malformed FFI input as appropriate.
6. Add a failure-path test. Prefer `Result`/`Option` assertions and deterministic synchronization over sleeps or timing assumptions.
7. Change one assumption (input size, target, edition, dependency feature or concurrency schedule) and record the observable difference without generalizing beyond the tested environment.
8. Review allocation, cleanup, panic behavior, cancellation and security exposure where relevant.

## Design challenge
A CI build succeeds locally but fails on a clean agent because an undeclared generated file or unpinned dependency was present. Reproduce from a clean checkout, inspect manifest/lockfile/toolchain/target, run locked builds and tests, and make generation explicit. Do not commit credentials or machine-specific absolute paths.

Deliver a small implementation, public contract, tests and a short decision record explaining trade-offs. For unsafe or FFI work, do not execute untrusted pointers or unreviewed native code; require a separate sandbox and ABI review. For async work, name the executor and demonstrate that the future is actually polled before claiming runtime behavior.

## Evidence table
| Probe | Required evidence | Result in this checkpoint |
|---|---|---|
| Source/content | Topic-specific concepts, example and boundary guidance | Authored; static review only |
| Rust compiler | `rustc --version`, target, compile diagnostics | NOT RUN — rustc unavailable |
| Cargo | `cargo check/test --locked`, dependency graph | NOT RUN — cargo unavailable |
| Runtime | Assertions, output, exit code | NOT RUN — no Rust toolchain |
| Independent review | Claim-source mapping, security/editorial sign-off | PENDING |

## Completion criteria
Do not mark this lab verified until the evidence rows are populated by a trusted runner using the pinned toolchain. Keep the record DRAFT and NOT_PUBLISHED until independent review and release gates pass.


## Compatibility and scope
This curriculum uses the Rust 2024 edition. The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12. These are documentation/release reference points, not evidence that this environment has either compiler. Pin the exact `rustc`, Cargo, target triple, edition and dependency lock state in any execution record. Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.

## Topic-specific official source locations (review pending)
- [The Rust Programming Language — 1.3 Hello, Cargo!](https://doc.rust-lang.org/stable/book/ch01-03-hello-cargo.html) — Cargo project layout, build/run/check commands, dependencies and edition field.
- [The Cargo Book](https://doc.rust-lang.org/cargo/) — Cargo package manager and workspace reference.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
