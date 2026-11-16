# Practical lab — Dart SDK, project structure and execution (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of dart sdk, project structure and execution, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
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

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Create a disposable console package with `dart create -t console .`. Inspect `pubspec.yaml`, the generated entry point and tests. Move reusable logic into `lib/`, import it through the package URI, and keep CLI argument handling in `bin/`. Run `dart --version`, `dart pub get`, `dart format --output=none --set-exit-if-changed .`, `dart analyze` and `dart run`. Add a lockfile to the evidence bundle where dependencies are used.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Repeat the workflow from a clean checkout or copy. Record exact SDK version, OS/architecture, commands, exit codes and dependency lock hash. Verify package imports, missing dependency behavior, invalid CLI arguments and a clean analyzer run. Confirm generated artifacts are not accidentally committed and that the test command actually discovers tests.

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
