# Collections, records and iterables — Dart reference

## Scope and learning outcomes
Lists preserve order and allow indexed access; sets represent unique elements according to equality and hash-code behavior; maps associate keys with values. Generic arguments express the element/key/value contracts. Iterable transformations such as `where` and `map` are generally lazy: their callbacks run as the result is iterated, not necessarily when the chain is created. Records are fixed-size, structurally typed aggregates with positional or named fields; they are useful for returning a small group of values without declaring a nominal class.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Lists preserve order and allow indexed access; sets represent unique elements according to equality and hash-code behavior; maps associate keys with values. Generic arguments express the element/key/value contracts. Iterable transformations such as `where` and `map` are generally lazy: their callbacks run as the result is iterated, not necessarily when the chain is created. Records are fixed-size, structurally typed aggregates with positional or named fields; they are useful for returning a small group of values without declaring a nominal class.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Create a typed list of named score records. Derive a filtered iterable of passing learners, then materialize it once with `toList()`. Build a set of unique learner IDs and a map from ID to score. Add a duplicate ID and explain which collection semantics determine whether it remains.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Check empty and singleton collections, duplicate set values, map key replacement, stable list order, record field access, and the result before and after materialization. Use a counter in a `map` callback to demonstrate when lazy work occurs. Do not mutate a collection while iterating unless the API explicitly supports that operation.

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
- [Dart — Collections](https://dart.dev/language/collections) — List, Set, Map literals, spreads and collection control flow.
- [Dart — Records](https://dart.dev/language/records) — Structural record types, named/positional fields and destructuring.
- [Dart API — Iterable](https://api.dart.dev/dart-core/Iterable-class.html) — Lazy iterable transformations and iteration behavior.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Collections](https://dart.dev/language/collections) — List, Set, Map literals, spreads and collection control flow.
- [Dart — Records](https://dart.dev/language/records) — Structural record types, named/positional fields and destructuring.
- [Dart API — Iterable](https://api.dart.dev/dart-core/Iterable-class.html) — Lazy iterable transformations and iteration behavior.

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
