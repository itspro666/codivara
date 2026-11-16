# Generics and type system — Dart interview guide

## Core question
Why use a generic API instead of `dynamic`, and what does a type bound express?

## Interview-ready answer
A generic API preserves type relationships and lets callers receive static checking and useful inferred result types. `dynamic` permits operations with fewer compile-time guarantees and can defer failures to runtime. A bound such as `T extends num` limits type arguments to types that satisfy the required contract, enabling operations that are valid for that family. Sound typing is not the same as validating business rules in external data; parsing and domain validation are still required.

## Detailed discussion
Generics parameterize classes, functions and interfaces over types. They let an API preserve the relationship between input and output types rather than falling back to `dynamic`. A generic function such as `T first<T>(Iterable<T>)` returns the same element type supplied by the caller. A bound such as `T extends num` restricts valid type arguments to a useful capability set. Dart uses reified generics, so type arguments are available at runtime in relevant type checks. Sound typing combines static analysis and runtime checks; inference can omit annotations without removing the static type contract. `dynamic` deliberately weakens checking at a boundary, while `Object?` keeps the value unknown but statically constrained.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
```dart
class Result<T> {
  final T value;
  const Result(this.value);
}

T maximum<T extends num>(T left, T right) => left > right ? left : right;

T firstOr<T>(Iterable<T> values, T fallback) {
  return values.isEmpty ? fallback : values.first;
}

void main() {
  final result = Result<String>('ready');
  print(result.value.toUpperCase());
  print(maximum<int>(4, 9));
  print(firstOr<double>(const [], 0.0));
}

```

Ask the candidate to explain the code, identify assumptions and propose at least one invalid-input or boundary test. Ask them to describe which claims would require a compiler run or target-specific integration test.

## Follow-up questions
1. What problem does the central construct solve, and what alternative would you consider?
2. Which invariants should the public API guarantee?
3. What happens for an empty, invalid or boundary input?
4. Which failures should be handled locally and which should propagate?
5. What tests would detect a regression in this example?
6. Which behavior is guaranteed by Dart and which depends on the selected SDK, package or target?
7. How would you make the example reproducible in CI?

## Evaluation rubric
| Dimension | Strong evidence | Weak evidence |
|---|---|---|
| Language understanding | Explains the relevant contract accurately | Repeats syntax without semantics |
| API design | Identifies invariants and clear boundaries | Exposes accidental implementation details |
| Failure handling | Defines invalid and exceptional paths | Ignores errors or swallows them |
| Testing | Covers normal, boundary and negative cases | Tests only the happy path |
| Reproducibility | Pins SDK, dependencies and target | Claims universal behavior from one run |

## Interviewer intent
A generic API preserves type relationships and lets callers receive static checking and useful inferred result types. `dynamic` permits operations with fewer compile-time guarantees and can defer failures to runtime. A bound such as `T extends num` limits type arguments to types that satisfy the required contract, enabling operations that are valid for that family. Sound typing is not the same as validating business rules in external data; parsing and domain validation are still required.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.



## Topic-specific source basis (review pending)
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
