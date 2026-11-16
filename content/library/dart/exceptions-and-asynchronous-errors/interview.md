# Exceptions and asynchronous errors — Dart interview guide

## Core question
How does an error from an awaited Future reach a caller, and why should a catch block avoid swallowing every `Object`?

## Interview-ready answer
A Future can complete with a value or an error. At an `await`, a Future error is thrown into the surrounding asynchronous control flow and can be handled by `try`/`catch`; if not handled, the returned Future completes with that error. Catch expected domain failures specifically and preserve diagnostic context for unexpected failures. Catching every object and returning a default can hide programming defects, corrupt state and make operations appear successful when they failed.

## Detailed discussion
Dart exceptions are unchecked: a function signature does not declare a checked exception list. `throw` raises an object; `on` selects a type, `catch` can bind the error and stack trace, and `finally` runs cleanup whether the protected operation succeeds or fails. `rethrow` preserves the current error and stack trace when propagating from a catch block. `Exception` commonly represents conditions callers may reasonably handle; `Error` generally indicates a programming or runtime failure and should not be swallowed as routine input validation. In asynchronous code, a failed Future completes with an error; `await` surfaces it at the await point so ordinary `try`/`catch` can handle it.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
```dart
class MissingRecord implements Exception {
  final String id;
  MissingRecord(this.id);
  @override
  String toString() => 'MissingRecord($id)';
}

Future<String> loadRecord(String id) async {
  if (id.isEmpty) throw ArgumentError.value(id, 'id');
  await Future<void>.delayed(Duration.zero);
  if (id == 'missing') throw MissingRecord(id);
  return 'record:$id';
}

Future<void> main() async {
  try {
    print(await loadRecord('missing'));
  } on MissingRecord catch (error, stack) {
    print('recoverable lookup: $error');
    print(stack.runtimeType);
  } finally {
    print('lookup finished');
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
A Future can complete with a value or an error. At an `await`, a Future error is thrown into the surrounding asynchronous control flow and can be handled by `try`/`catch`; if not handled, the returned Future completes with that error. Catch expected domain failures specifically and preserve diagnostic context for unexpected failures. Catching every object and returning a default can hide programming defects, corrupt state and make operations appear successful when they failed.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
- [Dart — Error handling](https://dart.dev/language/error-handling) — Throwing, catching, rethrowing and finally.
- [Dart — Futures and error handling](https://dart.dev/libraries/async/futures-error-handling) — Error propagation in Future APIs.
- [Dart API — Error](https://api.dart.dev/dart-core/Error-class.html) — Program failure objects and diagnostics.



## Topic-specific source basis (review pending)
- [Dart — Error handling](https://dart.dev/language/error-handling) — Throwing, catching, rethrowing and finally.
- [Dart — Futures and error handling](https://dart.dev/libraries/async/futures-error-handling) — Error propagation in Future APIs.
- [Dart API — Error](https://api.dart.dev/dart-core/Error-class.html) — Program failure objects and diagnostics.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
