# Interop, performance and testing — Dart interview guide

## Core question
How would you investigate a performance regression and safely review a Dart FFI boundary?

## Interview-ready answer
First reproduce the regression with a fixed workload and environment, then profile to identify the actual hot path. Make one targeted change and compare repeatable measurements with correctness tests. At an FFI boundary, verify ABI declarations, type widths, memory ownership, allocation/free rules, callback lifetime, thread/isolate assumptions and target support. Tests should cover pure logic, integration behavior and each supported native platform; do not infer portability from one machine.

## Detailed discussion
Interop crosses a language/runtime boundary and must make ownership, representation, lifetime and error behavior explicit. Dart FFI is for calling native C APIs on supported native targets; it is not a general-purpose mechanism for every platform, and pointer/resource lifetime must follow the native API contract. Performance work should begin with a reproducible measurement and a profile, not an intuition-driven rewrite. Unit tests isolate behavior; integration tests exercise collaborating components and platform boundaries. DevTools can help inspect runtime behavior and performance, but profiling data is meaningful only with a defined workload, target and build mode.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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
First reproduce the regression with a fixed workload and environment, then profile to identify the actual hot path. Make one targeted change and compare repeatable measurements with correctness tests. At an FFI boundary, verify ABI declarations, type widths, memory ownership, allocation/free rules, callback lifetime, thread/isolate assumptions and target support. Tests should cover pure logic, integration behavior and each supported native platform; do not infer portability from one machine.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
