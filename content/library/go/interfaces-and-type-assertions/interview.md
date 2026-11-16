# Interfaces and type assertions — Go interview

## Interview question
How does implicit interface implementation work in Go, and what is the typed-nil interface pitfall?

## Short answer
A concrete type implements an interface implicitly when its method set satisfies the interface. An interface value carries a dynamic type and dynamic value; an interface holding a typed nil pointer is not equal to nil because its dynamic type is present.

## Detailed answer
Go interfaces describe method sets. A type satisfies an interface without an `implements` declaration, which encourages small interfaces at the point of use. A type assertion checks the dynamic value’s concrete type; the comma-ok form avoids panic on mismatch. An interface value is nil only when both its dynamic type and dynamic value are absent. If it contains `(*T)(nil)`, the interface itself is non-nil, which can surprise error-returning APIs and nil checks. Design methods to handle nil receivers only when that behavior is intentional and documented.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Why are small interfaces usually easier to compose?
2. What does the comma-ok form of a type assertion return?
3. Why can an `error` interface containing a nil pointer be non-nil?
4. When should a type switch be preferred over repeated assertions?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Interface types; type sets; implementations; Type assertions; type switch statements.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
