# Practical lab — Exceptions and asynchronous errors (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of exceptions and asynchronous errors, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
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

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Implement a repository method that validates an identifier, awaits a simulated lookup and throws a domain-specific exception for a missing item. Catch only the domain exception at the UI/service boundary; allow unexpected failures to propagate to the application error boundary. Add a `finally` block for a resource that genuinely needs cleanup.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test successful completion, invalid argument, missing-record error, an asynchronous failure, stack-trace preservation after `rethrow`, and cleanup after both success and failure. Include a test that proves an error is not accidentally converted into a successful empty result. Do not catch `Error` broadly to hide defects.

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
