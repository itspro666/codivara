# Option, Result and explicit error propagation — Rust interview guide

Status: DRAFT
Publication: NOT_PUBLISHED

## Core question
Explain option, result and explicit error propagation in Rust and describe the correctness, performance and maintainability trade-offs that matter in production.

## Concise answer
`Option<T>` models presence or absence; `Result<T, E>` models success or failure with an error value. They are enums, so callers must handle or deliberately propagate each branch. The `?` operator returns early from the enclosing function after converting the error where the function’s return type supports it. Use `map`, `and_then`, `ok_or` and `map_err` to transform values without deeply nested matches, but preserve useful error context. `unwrap` and `expect` panic and should be reserved for cases where the invariant is genuinely established or for focused examples/tests. Do not convert every failure into `None`: absence and operational failure are different domain events. At application boundaries, translate internal errors into stable user/API responses without leaking secrets or implementation details.

## Code to reason about
```rust
fn parse_port(input: &str) -> Result<u16, String> {
    let value: u16 = input.parse().map_err(|_| "port must be an integer".to_string())?;
    if value == 0 { return Err("port must be between 1 and 65535".into()); }
    Ok(value)
}

fn main() {
    match parse_port("8080") {
        Ok(port) => println!("listening port: {port}"),
        Err(message) => eprintln!("configuration error: {message}"),
    }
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
A database lookup returns no row, while a database connection fails. Model the first as `Option<Row>` inside a successful query result and the second as `Err(DatabaseError)`. Avoid collapsing both into a single “not found” response.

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
- [The Rust Programming Language — 9.2 Recoverable Errors with Result](https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html) — Result, propagation and recovery.
- [The Rust Programming Language — 6.1 Defining an Enum](https://doc.rust-lang.org/stable/book/ch06-01-defining-an-enum.html) — Option enum and enum-based modeling.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.
