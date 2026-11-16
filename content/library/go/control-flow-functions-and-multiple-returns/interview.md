# Control flow, functions and multiple returns — Go interview

## Interview question
Why does Go commonly return `(value, error)`, and what ordering rule should callers follow?

## Short answer
Go functions can return multiple values, commonly a result and an error. Callers should check the error first and only use the result when the error is nil; this keeps expected failures explicit in the function signature.

## Detailed answer
Multiple results are ordinary values in Go, not exceptions. The `(T, error)` convention makes failure visible to callers and composes with wrapping and inspection via the errors package. The caller should branch on `err != nil` before using the result because the function may return a zero or partial value alongside an error. A good API documents whether a partial result is meaningful. Control flow should make every case explicit: empty inputs, overflow, cancellation and default switch branches need intentional behavior rather than assumptions about typical data.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Can a function return a useful partial result with a non-nil error?
2. Why should callers inspect `err` before using the result?
3. How would you test integer overflow in a total function?
4. When is a `switch` clearer than a chain of `if` statements?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Statements; Function declarations; Method declarations; Calls; Function literals; return statements.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
