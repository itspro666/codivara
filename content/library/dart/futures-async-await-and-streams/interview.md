# Futures, async/await and streams — Dart interview guide

## Core question
When would you use a Future, a Stream or an isolate, and what does `await` actually do?

## Interview-ready answer
Use a Future for one eventual result, a Stream for a sequence of asynchronous events, and an isolate when supported CPU-parallel work or independent event-loop execution is needed. `await` suspends the current async function until a Future completes; it does not create a thread, cancel the Future or make synchronous CPU work parallel. Stream listeners must consider errors, completion, subscription type and cancellation.

## Detailed discussion
A `Future<T>` represents one eventual result or error. An `async` function returns a Future; `await` suspends that function until the awaited Future completes, while the event loop can continue processing other work. `Future.wait` coordinates multiple Futures but does not itself make CPU-bound synchronous work parallel. A `Stream<T>` represents a sequence of asynchronous events, including data, errors and completion. Streams can be single-subscription or broadcast; the choice affects listener lifecycle and whether events are replayed (ordinary streams do not automatically replay past events). Use `await for` for finite streams and manage a `StreamSubscription` explicitly when cancellation or a long-lived listener matters.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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
Use a Future for one eventual result, a Stream for a sequence of asynchronous events, and an isolate when supported CPU-parallel work or independent event-loop execution is needed. `await` suspends the current async function until a Future completes; it does not create a thread, cancel the Future or make synchronous CPU work parallel. Stream listeners must consider errors, completion, subscription type and cancellation.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
