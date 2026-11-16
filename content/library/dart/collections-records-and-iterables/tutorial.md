# Practical lab — Collections, records and iterables (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of collections, records and iterables, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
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

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Create a typed list of named score records. Derive a filtered iterable of passing learners, then materialize it once with `toList()`. Build a set of unique learner IDs and a map from ID to score. Add a duplicate ID and explain which collection semantics determine whether it remains.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Check empty and singleton collections, duplicate set values, map key replacement, stable list order, record field access, and the result before and after materialization. Use a counter in a `map` callback to demonstrate when lazy work occurs. Do not mutate a collection while iterating unless the API explicitly supports that operation.

| Category | Probe | Evidence to capture |
|---|---|---|
| Normal | Representative valid input | Exact input, output and exit code |
| Boundary | Empty, minimum, maximum, duplicate or lifecycle boundary as relevant | Exact case and observed result |
| Invalid | Malformed value or forbidden operation | Error/diagnostic and cleanup result |
| Reproducibility | Clean checkout with pinned SDK and dependencies | Version, command, lockfile and hashes |

## Extension challenge
Add a second implementation that changes one design choice (for example eager versus lazy processing, inheritance versus composition, or a Future versus Stream API). Compare semantics and trade-offs. Do not claim a performance improvement without a repeatable profile.

## Safety and cleanup
Use bounded inputs and a temporary project. Remove only files created by this exercise after evidence capture. Do not disable analyzer, runtime or operating-system protections to make an example pass.

## Sources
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
