# Option, Result and explicit error propagation — Rust reference

Status: DRAFT
Publication: NOT_PUBLISHED

## Scope and learning contract
`Option<T>` models presence or absence; `Result<T, E>` models success or failure with an error value. They are enums, so callers must handle or deliberately propagate each branch. The `?` operator returns early from the enclosing function after converting the error where the function’s return type supports it. Use `map`, `and_then`, `ok_or` and `map_err` to transform values without deeply nested matches, but preserve useful error context. `unwrap` and `expect` panic and should be reserved for cases where the invariant is genuinely established or for focused examples/tests. Do not convert every failure into `None`: absence and operational failure are different domain events. At application boundaries, translate internal errors into stable user/API responses without leaking secrets or implementation details.

## Focused specimen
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

`parse` can fail because input is malformed or out of range; the explicit zero check enforces a domain rule not represented by the u16 type. The function returns a descriptive error and the caller chooses the presentation channel. A richer application may define an error enum and implement `Display`/`Error`.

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
- [The Rust Programming Language — 9.2 Recoverable Errors with Result](https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html) — Result, propagation and recovery.
- [The Rust Programming Language — 6.1 Defining an Enum](https://doc.rust-lang.org/stable/book/ch06-01-defining-an-enum.html) — Option enum and enum-based modeling.

The links are research starting points, not independent verification of every sentence. Reconcile each claim to the exact current source section, check edition/toolchain alignment and licensing, and obtain independent editorial approval before publication.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
