# Goroutines, channels and select — Go interview

## Interview question
What problem do channels and select solve, and how do you prevent goroutine leaks?

## Short answer
Goroutines run functions concurrently; channels communicate values and establish synchronization; select waits on multiple channel operations. Prevent leaks by defining cancellation, channel ownership, bounded work and a guaranteed receive/send completion path.

## Detailed answer
A goroutine is a lightweight concurrent execution unit managed by the Go runtime. Channels let goroutines communicate and synchronize; unbuffered sends and receives rendezvous, while buffered channels allow a limited number of queued values. `select` chooses among ready communications and can include a cancellation channel or timer. A goroutine leak occurs when a goroutine remains blocked after its work is no longer needed. Use context cancellation, bounded worker pools, clear channel-closing ownership and tests for early consumer exit. Do not assume select provides fairness or that a buffered channel is a substitute for back-pressure.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Who should close a channel?
2. What is the difference between buffered and unbuffered channels?
3. How does context cancellation stop a blocked worker?
4. Why is a fixed worker pool a form of back-pressure?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Channel types; Go statements; Select statements; send and receive operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
