# Practical lab — Interop, performance and testing (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of interop, performance and testing, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
// lib/score.dart
int totalScore(Iterable<int> scores) {
  var total = 0;
  for (final score in scores) {
    if (score < 0) throw ArgumentError.value(score, 'score');
    total += score;
  }
  return total;
}

// test/score_test.dart (requires package:test in dev_dependencies)
import 'package:test/test.dart';
import 'package:sample_app/score.dart';

void main() {
  test('sums valid scores', () {
    expect(totalScore([2, 3, 5]), 10);
  });
  test('rejects negative scores', () {
    expect(() => totalScore([2, -1]), throwsArgumentError);
  });
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Add the `test` package as a development dependency and write unit tests for a pure function. Then add an integration test for the component that consumes it. If the project uses FFI, create a separate native integration fixture and document the target, native library version, ABI, allocation/free ownership and supported platform matrix. Capture a baseline profile before optimizing.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Run formatter, analyzer, unit tests and integration tests separately and record each command. Test invalid inputs and native error/ownership paths. For performance, pin device/OS, SDK, build mode, workload, warm-up, repetitions and measurement method; compare distributions rather than one timing. Confirm native resources are released on success and failure. A local test is not a substitute for a supported-target CI run.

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
- [Dart — C interop](https://dart.dev/interop/c-interop) — Foreign-function interface and native interop boundaries.
- [Dart — Testing](https://dart.dev/tools/testing) — Unit and integration test workflows.
- [Dart — DevTools](https://dart.dev/tools/dart-devtools) — Profiling, diagnostics and performance investigation.
- [Dart — Performance](https://dart.dev/tools/dart-devtools/performance) — Runtime performance profiling.



## Topic-specific source basis (review pending)
- [Dart — C interop](https://dart.dev/interop/c-interop) — Foreign-function interface and native interop boundaries.
- [Dart — Testing](https://dart.dev/tools/testing) — Unit and integration test workflows.
- [Dart — DevTools](https://dart.dev/tools/dart-devtools) — Profiling, diagnostics and performance investigation.
- [Dart — Performance](https://dart.dev/tools/dart-devtools/performance) — Runtime performance profiling.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
