# Exceptions and asynchronous errors — Dart reference

## Scope and learning outcomes
Dart exceptions are unchecked: a function signature does not declare a checked exception list. `throw` raises an object; `on` selects a type, `catch` can bind the error and stack trace, and `finally` runs cleanup whether the protected operation succeeds or fails. `rethrow` preserves the current error and stack trace when propagating from a catch block. `Exception` commonly represents conditions callers may reasonably handle; `Error` generally indicates a programming or runtime failure and should not be swallowed as routine input validation. In asynchronous code, a failed Future completes with an error; `await` surfaces it at the await point so ordinary `try`/`catch` can handle it.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Dart exceptions are unchecked: a function signature does not declare a checked exception list. `throw` raises an object; `on` selects a type, `catch` can bind the error and stack trace, and `finally` runs cleanup whether the protected operation succeeds or fails. `rethrow` preserves the current error and stack trace when propagating from a catch block. `Exception` commonly represents conditions callers may reasonably handle; `Error` generally indicates a programming or runtime failure and should not be swallowed as routine input validation. In asynchronous code, a failed Future completes with an error; `await` surfaces it at the await point so ordinary `try`/`catch` can handle it.

## Worked example
```dart
class InvalidBatch implements Exception {
  final int index;
  InvalidBatch(this.index);
}

Future<List<int>> parseBatch(List<String> raw) async {
  final parsed = <int>[];
  for (var i = 0; i < raw.length; i++) {
    final value = int.tryParse(raw[i]);
    if (value == null) throw InvalidBatch(i);
    parsed.add(value);
  }
  return parsed;
}

Future<void> main() async {
  try {
    print(await parseBatch(['4', 'bad', '9']));
  } on InvalidBatch catch (error) {
    print('invalid row ${error.index}');
  }
}
```

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Implement a repository method that validates an identifier, awaits a simulated lookup and throws a domain-specific exception for a missing item. Catch only the domain exception at the UI/service boundary; allow unexpected failures to propagate to the application error boundary. Add a `finally` block for a resource that genuinely needs cleanup.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test successful completion, invalid argument, missing-record error, an asynchronous failure, stack-trace preservation after `rethrow`, and cleanup after both success and failure. Include a test that proves an error is not accidentally converted into a successful empty result. Do not catch `Error` broadly to hide defects.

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
- [Dart — Error handling](https://dart.dev/language/error-handling) — Throwing, catching, rethrowing and finally.
- [Dart — Futures and error handling](https://dart.dev/libraries/async/futures-error-handling) — Error propagation in Future APIs.
- [Dart API — Error](https://api.dart.dev/dart-core/Error-class.html) — Program failure objects and diagnostics.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Error handling](https://dart.dev/language/error-handling) — Throwing, catching, rethrowing and finally.
- [Dart — Futures and error handling](https://dart.dev/libraries/async/futures-error-handling) — Error propagation in Future APIs.
- [Dart API — Error](https://api.dart.dev/dart-core/Error-class.html) — Program failure objects and diagnostics.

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
