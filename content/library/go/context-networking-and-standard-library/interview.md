# Context, networking and standard library — Go interview

## Interview question
Why should context be passed explicitly, and how do cancellation and deadlines propagate?

## Short answer
A context carries cancellation, deadlines and request-scoped values across API boundaries. Pass it as the first parameter, propagate it to blocking operations and call cancel functions to release resources; do not store per-request contexts in long-lived structs.

## Detailed answer
Context provides a cancellation tree. A child is cancelled when its parent is cancelled or its own deadline expires; the Done channel closes and Err reports cancellation or deadline exceeded. Functions should accept context explicitly, conventionally as the first parameter, and pass it to database, HTTP and other blocking APIs. A context is not a general-purpose optional-parameter bag: values should be request-scoped metadata crossing API boundaries, not dependencies or configuration. Always call returned cancel functions to release timers/resources, and combine context deadlines with explicit client/server and downstream resource limits.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. What is the difference between context cancellation and a deadline?
2. Why should a context not be stored in a long-lived struct?
3. How do you distinguish timeout from a domain error?
4. Does context cancellation forcibly terminate arbitrary CPU-bound code?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [Go standard library: context](https://go.dev/src/context/context.go) — Context type; cancellation; deadlines; request-scoped values.
- [Go standard library: net](https://go.dev/src/net/net.go) — Dial, Listen, Conn, Listener, IP and host/network operations.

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

- [Go context package source](https://go.dev/src/context/context.go) — Context propagation, cancellation, deadlines and request-scoped values.
- [Go net package source](https://go.dev/src/net/net.go) — Network I/O, TCP/UDP, DNS and listener APIs.
