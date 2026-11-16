# Testing, profiling and tooling — Go interview

## Interview question
How do Go unit tests, fuzzing, race detection and profiling complement each other?

## Short answer
Unit tests assert known behavior; fuzzing explores generated inputs; the race detector finds exercised data races; coverage measures executed code; benchmarks and profiles help explain performance. Each tool answers a different question and none alone proves correctness.

## Detailed answer
The `testing` package provides tests, benchmarks and fuzz targets. Table-driven tests make boundary cases explicit and reduce duplication. Fuzzing explores inputs beyond hand-written examples and can retain a failing input as a regression corpus. `-race` instruments executed paths for data races. Coverage reports which statements were executed, not whether assertions are sufficient. Benchmarks need stable, representative workloads and controlled environments; CPU and heap profiles should guide optimization rather than justify guesses. Record toolchain version, command, flags and environment so evidence can be reproduced.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Why is 100% statement coverage not a proof of correctness?
2. How does a fuzz failure become a regression test?
3. What does the race detector instrument?
4. When should CPU profiling precede an optimization?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [Add a test — Go tutorial](https://go.dev/doc/tutorial/add-a-test) — Testing package; _test.go naming; go test; valid and invalid test cases.
- [Diagnostics — Go documentation](https://go.dev/doc/diagnostics) — Profiling; tracing; debugging; runtime statistics and events.
- [Go Fuzzing — Go documentation](https://go.dev/doc/security/fuzz/) — Fuzz tests and generated inputs.
- [Coverage profiling support for integration tests](https://go.dev/doc/build-cover) — Coverage instrumentation and integration-test coverage.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
