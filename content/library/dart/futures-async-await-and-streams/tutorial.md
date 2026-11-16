# Practical lab — Futures, async/await and streams (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of futures, async/await and streams, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
Future<int> fetchScore(int id) async {
  await Future<void>.delayed(Duration.zero);
  if (id < 0) throw ArgumentError.value(id, 'id');
  return id * 10;
}

Stream<int> scoreUpdates(Iterable<int> values) async* {
  for (final value in values) {
    await Future<void>.delayed(Duration.zero);
    yield value;
  }
}

Future<void> main() async {
  final scores = await Future.wait([fetchScore(2), fetchScore(3)]);
  print(scores);
  try {
    await for (final value in scoreUpdates([4, 5])) {
      print(value);
    }
  } catch (error) {
    print('stream failed: $error');
  }
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Build a small score service with two independent Future operations and a finite stream of updates. Start independent Future work together with `Future.wait` rather than awaiting each sequentially. Consume the stream with `await for`; then create a separate subscription and cancel it after a known event. Add an error path and document whether the stream closes after the error.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test completion values, Future errors, ordering where ordering is part of the contract, concurrent start versus sequential await, stream data, stream error, completion and subscription cancellation. Include a timeout at the caller boundary for a deliberately non-completing test fixture; do not imply `await` automatically cancels timed-out work.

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
- [Dart — Asynchronous programming](https://dart.dev/language/async) — Future, async/await, Stream and asynchronous loops.
- [Dart — Async/await tutorial](https://dart.dev/libraries/async/async-await) — Execution order and async error handling.
- [Dart — Streams](https://dart.dev/libraries/async/using-streams) — Single-subscription and broadcast stream behavior.
- [Dart API — Future](https://api.dart.dev/dart-async/Future-class.html) — Future completion and composition.



## Topic-specific source basis (review pending)
- [Dart — Asynchronous programming](https://dart.dev/language/async) — Future, async/await, Stream and asynchronous loops.
- [Dart — Async/await tutorial](https://dart.dev/libraries/async/async-await) — Execution order and async error handling.
- [Dart — Streams](https://dart.dev/libraries/async/using-streams) — Single-subscription and broadcast stream behavior.
- [Dart API — Future](https://api.dart.dev/dart-async/Future-class.html) — Future completion and composition.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
