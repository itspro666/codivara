# Dart SDK, project structure and execution — Dart reference

## Scope and learning outcomes
The Dart SDK provides the `dart` command and core libraries for creating, formatting, analyzing, testing, documenting, compiling and running Dart programs. A package is described by `pubspec.yaml`; application entry points commonly live under `bin/`, reusable code under `lib/`, and tests under `test/`. `dart pub get` resolves dependencies and writes or updates the lockfile. `dart analyze` performs static analysis; `dart format` formats source; `dart test` runs package tests when the test package is configured; `dart run` executes a package entry point. Reproducibility depends on recording the SDK, language version, dependency constraints and lockfile.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
The Dart SDK provides the `dart` command and core libraries for creating, formatting, analyzing, testing, documenting, compiling and running Dart programs. A package is described by `pubspec.yaml`; application entry points commonly live under `bin/`, reusable code under `lib/`, and tests under `test/`. `dart pub get` resolves dependencies and writes or updates the lockfile. `dart analyze` performs static analysis; `dart format` formats source; `dart test` runs package tests when the test package is configured; `dart run` executes a package entry point. Reproducibility depends on recording the SDK, language version, dependency constraints and lockfile.

## Worked example
```dart
import 'dart:io';

void main(List<String> args) {
  final output = args.isEmpty ? 'build-info.txt' : args.first;
  final file = File(output);
  print('absolute=${file.absolute.path}');
  print('exists=${file.existsSync()}');
}
```

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Create a disposable console package with `dart create -t console .`. Inspect `pubspec.yaml`, the generated entry point and tests. Move reusable logic into `lib/`, import it through the package URI, and keep CLI argument handling in `bin/`. Run `dart --version`, `dart pub get`, `dart format --output=none --set-exit-if-changed .`, `dart analyze` and `dart run`. Add a lockfile to the evidence bundle where dependencies are used.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Repeat the workflow from a clean checkout or copy. Record exact SDK version, OS/architecture, commands, exit codes and dependency lock hash. Verify package imports, missing dependency behavior, invalid CLI arguments and a clean analyzer run. Confirm generated artifacts are not accidentally committed and that the test command actually discovers tests.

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
- [Dart SDK overview](https://dart.dev/tools/sdk) — SDK contents and command-line tools.
- [Get the Dart SDK](https://dart.dev/get-dart) — Install and select the SDK.
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Library boundaries, imports and exports.
- [Dart CLI reference](https://dart.dev/tools/dart-tool) — Command-line tool workflows.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart SDK overview](https://dart.dev/tools/sdk) — SDK contents and command-line tools.
- [Get the Dart SDK](https://dart.dev/get-dart) — Install and select the SDK.
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Library boundaries, imports and exports.
- [Dart CLI reference](https://dart.dev/tools/dart-tool) — Command-line tool workflows.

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
