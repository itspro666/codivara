# Dart SDK, project structure and execution — Dart interview guide

## Core question
What belongs in `lib/`, `bin/` and `test/`, and why is an SDK version alone not enough to reproduce a build?

## Interview-ready answer
`lib/` contains importable package APIs, `bin/` contains executable entry points, and `test/` contains automated tests. `pubspec.yaml` describes the package and dependency constraints; `pubspec.lock` records the resolved dependency graph for an application. Reproduction also depends on language version, platform/architecture, environment and tool versions, generated files and command flags. `dart analyze` is not a runtime test, and a successful local run does not prove behavior on every target.

## Detailed discussion
The Dart SDK provides the `dart` command and core libraries for creating, formatting, analyzing, testing, documenting, compiling and running Dart programs. A package is described by `pubspec.yaml`; application entry points commonly live under `bin/`, reusable code under `lib/`, and tests under `test/`. `dart pub get` resolves dependencies and writes or updates the lockfile. `dart analyze` performs static analysis; `dart format` formats source; `dart test` runs package tests when the test package is configured; `dart run` executes a package entry point. Reproducibility depends on recording the SDK, language version, dependency constraints and lockfile.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
```dart
// bin/hello.dart
import 'package:sample_app/greeting.dart';

void main(List<String> args) {
  final name = args.isEmpty ? 'learner' : args.first;
  print(greeting(name));
}

// lib/greeting.dart
String greeting(String name) => 'Hello, $name';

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
`lib/` contains importable package APIs, `bin/` contains executable entry points, and `test/` contains automated tests. `pubspec.yaml` describes the package and dependency constraints; `pubspec.lock` records the resolved dependency graph for an application. Reproduction also depends on language version, platform/architecture, environment and tool versions, generated files and command flags. `dart analyze` is not a runtime test, and a successful local run does not prove behavior on every target.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
- [Dart SDK overview](https://dart.dev/tools/sdk) — SDK contents and command-line tools.
- [Get the Dart SDK](https://dart.dev/get-dart) — Install and select the SDK.
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Library boundaries, imports and exports.
- [Dart CLI reference](https://dart.dev/tools/dart-tool) — Command-line tool workflows.



## Topic-specific source basis (review pending)
- [Dart SDK overview](https://dart.dev/tools/sdk) — SDK contents and command-line tools.
- [Get the Dart SDK](https://dart.dev/get-dart) — Install and select the SDK.
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Library boundaries, imports and exports.
- [Dart CLI reference](https://dart.dev/tools/dart-tool) — Command-line tool workflows.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
