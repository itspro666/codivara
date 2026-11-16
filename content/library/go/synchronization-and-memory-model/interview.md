# Synchronization and memory model — Go interview

## Interview question
What is a data race in Go, and how do synchronization operations establish visibility?

## Short answer
A data race is conflicting concurrent access to the same memory location without synchronization, where at least one access writes. Mutexes, channels, atomics and other synchronization operations establish ordering/visibility; use `go test -race` to detect many races in exercised paths.

## Detailed answer
The Go memory model defines when one goroutine’s writes are guaranteed to be visible to another. A data race occurs when concurrent accesses conflict and are not ordered by synchronization. A mutex unlock synchronizes before a later lock returns for the same mutex; channel operations and atomic operations also provide defined synchronization relationships. WaitGroup coordinates completion but does not protect arbitrary shared variables while goroutines are running. The race detector is dynamic: it finds races on executed paths, not all possible races. Correctness still requires an invariant-driven synchronization design and tests under representative concurrency.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Why does WaitGroup not replace a mutex for shared writes?
2. What ordering guarantee does a mutex provide?
3. What does a clean race-detector run fail to prove?
4. When are atomics appropriate, and when is a mutex clearer?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Memory Model](https://go.dev/ref/mem) — Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization.
- [Go standard library: sync](https://go.dev/src/sync/mutex.go) — Package sync types and synchronization primitives.
- [Go standard library: sync/atomic](https://go.dev/src/sync/mutex.go/atomic) — Package sync/atomic atomic operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## V75 Go 1.27 source additions (traceability only)

These version-aware Go project sources supplement the package links. Go 1.27.4 is current stable at the review date; some default pkg.go.dev pages resolved to go1.26.5 and warned they were not latest. These links are mirrored for traceability; tutorial/interview claim prose was not claim-reviewed in V75.

- [Go sync.Mutex source](https://go.dev/src/sync/mutex.go) — Mutex semantics, zero value, copying restrictions and synchronization-before relation.
- [Go sync/atomic package source](https://go.dev/src/sync/atomic/doc.go) — Atomic memory primitives and sequential consistency.
