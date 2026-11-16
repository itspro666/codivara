# Collections, records and iterables — Dart interview guide

## Core question
What is the practical difference between `Iterable<T>` and `List<T>`, and when are records preferable to a class?

## Interview-ready answer
`Iterable<T>` promises iteration, not indexed access, mutability or eager storage. A transformation can remain lazy until consumed; materialize when repeated traversal or snapshot semantics are required. `List<T>` is an ordered collection with indexed operations. Records suit small fixed groups of values with structural typing; a class is preferable when the concept needs named behavior, invariants, identity, documentation or long-term API evolution.

## Detailed discussion
Lists preserve order and allow indexed access; sets represent unique elements according to equality and hash-code behavior; maps associate keys with values. Generic arguments express the element/key/value contracts. Iterable transformations such as `where` and `map` are generally lazy: their callbacks run as the result is iterated, not necessarily when the chain is created. Records are fixed-size, structurally typed aggregates with positional or named fields; they are useful for returning a small group of values without declaring a nominal class.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
```dart
typedef ScoreRow = ({String learner, int score});

void main() {
  final rows = <ScoreRow>[
    (learner: 'Asha', score: 91),
    (learner: 'Ravi', score: 68),
    (learner: 'Mina', score: 84),
  ];
  final passing = rows
      .where((row) => row.score >= 70)
      .map((row) => row.learner.toUpperCase());
  print(passing.join(','));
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
`Iterable<T>` promises iteration, not indexed access, mutability or eager storage. A transformation can remain lazy until consumed; materialize when repeated traversal or snapshot semantics are required. `List<T>` is an ordered collection with indexed operations. Records suit small fixed groups of values with structural typing; a class is preferable when the concept needs named behavior, invariants, identity, documentation or long-term API evolution.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
- [Dart — Collections](https://dart.dev/language/collections) — List, Set, Map literals, spreads and collection control flow.
- [Dart — Records](https://dart.dev/language/records) — Structural record types, named/positional fields and destructuring.
- [Dart API — Iterable](https://api.dart.dev/dart-core/Iterable-class.html) — Lazy iterable transformations and iteration behavior.



## Topic-specific source basis (review pending)
- [Dart — Collections](https://dart.dev/language/collections) — List, Set, Map literals, spreads and collection control flow.
- [Dart — Records](https://dart.dev/language/records) — Structural record types, named/positional fields and destructuring.
- [Dart API — Iterable](https://api.dart.dev/dart-core/Iterable-class.html) — Lazy iterable transformations and iteration behavior.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
