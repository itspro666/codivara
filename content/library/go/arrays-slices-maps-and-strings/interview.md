# Arrays, slices, maps and strings — Go interview

## Interview question
What is the difference between an array and a slice, and why is `len(string)` not a character count?

## Short answer
Arrays have a fixed length and are values; assigning one copies all elements. A slice is a descriptor over an underlying array, so subslices can share storage. Go strings are immutable byte sequences, normally UTF-8; `len` counts bytes, not Unicode code points or grapheme clusters.

## Detailed answer
An array’s length is part of its type and assignment copies the entire array. A slice contains a pointer to an underlying array plus length and capacity; copying a slice copies that descriptor, not the backing elements. This creates aliasing between slices until append allocates new storage. Map lookup’s comma-ok form separates an absent key from a present key whose value is the zero value. A string stores bytes; UTF-8 decoding yields runes (Unicode code points), while user-perceived graphemes may combine multiple runes. Never use byte length as a UI character count.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. When can append cause slices to stop sharing storage?
2. Why is a map lookup with comma-ok important?
3. How can a string contain fewer runes than bytes?
4. Why is rune count still not the same as grapheme count?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — String types; Array types; Slice types; Map types; indexing and slice expressions.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
