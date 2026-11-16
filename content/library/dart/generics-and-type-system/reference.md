# Generics and type system — Dart reference

## Scope and learning outcomes
Generics parameterize classes, functions and interfaces over types. They let an API preserve the relationship between input and output types rather than falling back to `dynamic`. A generic function such as `T first<T>(Iterable<T>)` returns the same element type supplied by the caller. A bound such as `T extends num` restricts valid type arguments to a useful capability set. Dart uses reified generics, so type arguments are available at runtime in relevant type checks. Sound typing combines static analysis and runtime checks; inference can omit annotations without removing the static type contract. `dynamic` deliberately weakens checking at a boundary, while `Object?` keeps the value unknown but statically constrained.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Generics parameterize classes, functions and interfaces over types. They let an API preserve the relationship between input and output types rather than falling back to `dynamic`. A generic function such as `T first<T>(Iterable<T>)` returns the same element type supplied by the caller. A bound such as `T extends num` restricts valid type arguments to a useful capability set. Dart uses reified generics, so type arguments are available at runtime in relevant type checks. Sound typing combines static analysis and runtime checks; inference can omit annotations without removing the static type contract. `dynamic` deliberately weakens checking at a boundary, while `Object?` keeps the value unknown but statically constrained.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Implement a generic `Result<T>` wrapper and a generic selection function that returns a value of the same type as its inputs. Add a bounded numeric helper. Try valid and invalid type arguments and record analyzer diagnostics. Replace an unsafe `dynamic` parameter with `Object?` plus a type check, then compare the caller experience.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test several type arguments, empty and non-empty iterables, numeric bounds, nullability, inference and an invalid runtime cast. Add compile-time negative examples as separate analyzer fixtures rather than leaving them in the passing source. Confirm no API silently returns `dynamic` where a generic result type is intended.

Also consider resource limits, invalid external data, cleanup and compatibility when those concerns apply to the API. A successful happy-path run does not prove failure handling or portability.

## Review checklist
1. Does the implementation express the intended type and state contract?
2. Are invalid and boundary cases defined rather than left implicit?
3. Are errors propagated through a deliberate channel?
4. Are resource ownership and cleanup explicit where relevant?
5. Are SDK, language version, dependencies and target recorded?
6. Does each explanatory claim have a supporting official source section?
7. Are expected results labelled as expected until actually executed?

## Source basis
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.

The V75 author-side review has mapped the central factual claims in all 180 reference topics to topic-specific source sections. Exact page-body evidence is tracked per URL in the V75 review register; independent editorial review and final version/edition approval remain pending.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
