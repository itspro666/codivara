# Classes, mixins, extensions and enums — Dart interview guide

## Core question
When would you choose a mixin over inheritance, and what guarantees does a constructor provide?

## Interview-ready answer
Use inheritance when a subtype relationship and substitutability are genuine parts of the API. Use a mixin to reuse a focused implementation across different class hierarchies, while respecting its `on` constraints and the members it expects. A constructor can establish an object’s initial invariant, but it cannot guarantee that later public mutation preserves that invariant; visibility, immutable fields and controlled methods matter. Extensions are compile-time API conveniences, not runtime polymorphic overrides. Enums are suitable when the alternatives are intentionally closed.

## Detailed discussion
Dart classes define object shape and behavior; constructors establish invariants, while fields and methods expose the intended API. Inheritance models an “is-a” relationship, whereas mixins compose reusable behavior across otherwise unrelated class hierarchies. Extensions add statically resolved members to existing types without changing the original type. Enums model a closed set of alternatives and can carry fields and methods in enhanced declarations.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
```dart
enum JobState { queued, running, complete }

mixin HasTraceId {
  String get traceId => 'trace-42';
}

class Job with HasTraceId {
  final String id;
  Job(this.id);
}

extension JobStateLabel on JobState {
  String get label => name.toUpperCase();
}

void main() {
  final job = Job('job-7');
  print('${job.id}:${job.traceId}');
  print(JobState.complete.label);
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
Use inheritance when a subtype relationship and substitutability are genuine parts of the API. Use a mixin to reuse a focused implementation across different class hierarchies, while respecting its `on` constraints and the members it expects. A constructor can establish an object’s initial invariant, but it cannot guarantee that later public mutation preserves that invariant; visibility, immutable fields and controlled methods matter. Extensions are compile-time API conveniences, not runtime polymorphic overrides. Enums are suitable when the alternatives are intentionally closed.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.



## Topic-specific source basis (review pending)
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
