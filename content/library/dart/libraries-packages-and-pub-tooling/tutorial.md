# Practical lab — Libraries, packages and pub tooling (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of libraries, packages and pub tooling, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
// lib/src/slug.dart
String slugify(String value) => value.trim().toLowerCase().replaceAll(' ', '-');

// lib/catalog.dart
export 'src/slug.dart' show slugify;

// bin/main.dart
import 'package:catalog_app/catalog.dart';

void main() {
  print(slugify('Dart Packages'));
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Create a package with a small public API in `lib/` and implementation details under `lib/src/`. Export only the intended function from a barrel library. Add one dependency and one development dependency in `pubspec.yaml`; run `dart pub get` and inspect the lockfile. Create a second local package only if you need to demonstrate a workspace; do not introduce workspace complexity into a single-package exercise.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test that public imports work, private implementation files are not accidentally exported, import prefixes resolve collisions, dependency constraints resolve, and a clean install reproduces the lockfile. Test package behavior from a separate consumer package rather than only from inside the implementation package.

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
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Imports, exports, prefixes, show/hide and library privacy.
- [Dart — Pub packages](https://dart.dev/tools/pub/packages) — Package layout, pubspec and dependency management.
- [Dart — Pub workspaces](https://dart.dev/tools/pub/workspaces) — Multi-package repository organization.



## Topic-specific source basis (review pending)
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Imports, exports, prefixes, show/hide and library privacy.
- [Dart — Pub packages](https://dart.dev/tools/pub/packages) — Package layout, pubspec and dependency management.
- [Dart — Pub workspaces](https://dart.dev/tools/pub/workspaces) — Multi-package repository organization.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
