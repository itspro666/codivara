# Errors, panic and recover — Go interview

## Interview question
When should Go code return an error, and where is `recover` effective?

## Short answer
Return errors for expected operational and validation failures; wrap with `%w` to preserve inspectable causes. `recover` only stops a panic when called by a deferred function in the same panicking goroutine, so use it only at a deliberate boundary.

## Detailed answer
Go’s error interface represents ordinary failure as a value. Add context with `fmt.Errorf("...: %w", err)` so callers can use `errors.Is` and `errors.As`. `defer` runs during normal return and panic unwinding, making it useful for cleanup. A panic indicates an unexpected condition or violated invariant; it should not replace normal input validation. `recover` is effective only inside a deferred function on the same goroutine that is panicking. A service may recover at a request/job boundary to prevent one faulty task from crashing a worker process, but must capture stack/context, mark the operation failed and avoid silently continuing with corrupted state.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Why use `%w` rather than `%v` when wrapping?
2. How do `errors.Is` and `errors.As` differ?
3. Can one goroutine recover a panic from another?
4. Why should a parser return an error instead of panicking for invalid user input?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Errors; Run-time panics.
- [Defer, Panic, and Recover — The Go Blog](https://go.dev/blog/defer-panic-and-recover) — Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
