# Futures, async/await and streams — Dart reference

## Scope and learning outcomes
A `Future<T>` represents one eventual result or error. An `async` function returns a Future; `await` suspends that function until the awaited Future completes, while the event loop can continue processing other work. `Future.wait` coordinates multiple Futures but does not itself make CPU-bound synchronous work parallel. A `Stream<T>` represents a sequence of asynchronous events, including data, errors and completion. Streams can be single-subscription or broadcast; the choice affects listener lifecycle and whether events are replayed (ordinary streams do not automatically replay past events). Use `await for` for finite streams and manage a `StreamSubscription` explicitly when cancellation or a long-lived listener matters.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
A `Future<T>` represents one eventual result or error. An `async` function returns a Future; `await` suspends that function until the awaited Future completes, while the event loop can continue processing other work. `Future.wait` coordinates multiple Futures but does not itself make CPU-bound synchronous work parallel. A `Stream<T>` represents a sequence of asynchronous events, including data, errors and completion. Streams can be single-subscription or broadcast; the choice affects listener lifecycle and whether events are replayed (ordinary streams do not automatically replay past events). Use `await for` for finite streams and manage a `StreamSubscription` explicitly when cancellation or a long-lived listener matters.

## Worked example
```dart
Stream<int> runningTotals(Iterable<int> values) async* {
  var total = 0;
  for (final value in values) {
    total += value;
    yield total;
  }
}

Future<void> main() async {
  await for (final total in runningTotals([2, 3, 5])) {
    print(total);
  }
}
```

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Build a small score service with two independent Future operations and a finite stream of updates. Start independent Future work together with `Future.wait` rather than awaiting each sequentially. Consume the stream with `await for`; then create a separate subscription and cancel it after a known event. Add an error path and document whether the stream closes after the error.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test completion values, Future errors, ordering where ordering is part of the contract, concurrent start versus sequential await, stream data, stream error, completion and subscription cancellation. Include a timeout at the caller boundary for a deliberately non-completing test fixture; do not imply `await` automatically cancels timed-out work.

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
- [Dart — Asynchronous programming](https://dart.dev/language/async) — Future, async/await, Stream and asynchronous loops.
- [Dart — Async/await tutorial](https://dart.dev/libraries/async/async-await) — Execution order and async error handling.
- [Dart — Streams](https://dart.dev/libraries/async/using-streams) — Single-subscription and broadcast stream behavior.
- [Dart API — Future](https://api.dart.dev/dart-async/Future-class.html) — Future completion and composition.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Asynchronous programming](https://dart.dev/language/async) — Future, async/await, Stream and asynchronous loops.
- [Dart — Async/await tutorial](https://dart.dev/libraries/async/async-await) — Execution order and async error handling.
- [Dart — Streams](https://dart.dev/libraries/async/using-streams) — Single-subscription and broadcast stream behavior.
- [Dart API — Future](https://api.dart.dev/dart-async/Future-class.html) — Future completion and composition.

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
