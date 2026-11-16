# Declarations, types and zero values — Go interview

## Interview question
What is a Go zero value, and why does a nil map behave differently for reads and writes?

## Short answer
Every Go variable has a type and a zero value when no explicit initializer is supplied. A nil map can be read safely and returns the element zero value, but assignment to a nil map panics; initialize it with `make` or a map literal before writing.

## Detailed answer
Zero values are type-specific defaults: numeric values are zero, booleans false, strings empty, pointers/maps/slices/functions/channels/interfaces nil, and structs/arrays recursively contain their fields’ zero values. This makes many Go types useful without constructors, but zero-value usability must be designed intentionally. A nil map has no backing hash table: lookup is defined and returns the zero value (plus `ok=false` for comma-ok lookup), while assignment requires initialized storage and panics. A nil slice, by contrast, can be appended to because append may allocate a new backing array. Do not infer that all nil-capable types share identical operations.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Why is reading a nil map legal but writing to it not?
2. How does comma-ok lookup distinguish an absent key from a stored zero value?
3. When is a constructor still useful despite zero values?
4. What is the difference between a nil interface and a typed nil value inside an interface?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Declarations and scope; Types; Properties of types and values; zero values.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
