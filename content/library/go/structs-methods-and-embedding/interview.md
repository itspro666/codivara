# Structs, methods and embedding — Go interview

## Interview question
What does Go embedding do, and when should a method use a pointer receiver?

## Short answer
Embedding promotes selected fields and methods into the outer type’s selector set; it is composition, not inheritance. Use a pointer receiver when the method mutates the receiver, avoids copying a large value or needs consistent method-set behavior.

## Detailed answer
A struct is a product type whose fields form its data layout. An embedded field is declared without an explicit field name and may promote selectors, which can make composition convenient. It does not create a superclass relationship or automatic virtual dispatch. Method sets differ for `T` and `*T`; a pointer receiver is appropriate for mutation, large structs, or methods that should operate on one shared instance. The address-taking convenience for an addressable value is syntax sugar, not a reason to ignore method-set rules when satisfying interfaces.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. How do method sets differ for `T` and `*T`?
2. Does embedding make the outer type a subtype of the embedded type?
3. When can a value receiver accidentally copy too much state?
4. How can promoted field-name collisions affect selector resolution?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Struct types; embedded fields; Method declarations; method sets.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
