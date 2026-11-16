# Libraries, packages and pub tooling — Dart interview guide

## Core question
What is the difference between a Dart library and a pub package, and how do you control the public API?

## Interview-ready answer
A library is a language-level unit for names and privacy; a package is a distribution/dependency unit managed by pub and described by package metadata. A package can contain multiple libraries. Underscore-prefixed declarations are library-private. Imports and exports determine which declarations are visible to consumers; an intentional export surface prevents internal implementation details from becoming accidental compatibility commitments. Dependency constraints and lockfiles serve different purposes: constraints express allowed versions, while a lockfile records the selected resolution.

## Detailed discussion
A Dart library is a unit of privacy and namespace organization. Imports bring declarations into scope; prefixes avoid name collisions, and `show`/`hide` can narrow imported names. Identifiers beginning with underscore are library-private, not package-private or class-private. Packages are managed by pub and described by `pubspec.yaml`; dependencies may come from hosted packages, local paths or Git sources. Applications generally commit the lockfile to preserve resolved versions. Reusable packages should declare supported SDK constraints and keep public APIs intentional. Workspaces can coordinate multiple packages in a repository, but each package still needs clear dependency ownership.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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
A library is a language-level unit for names and privacy; a package is a distribution/dependency unit managed by pub and described by package metadata. A package can contain multiple libraries. Underscore-prefixed declarations are library-private. Imports and exports determine which declarations are visible to consumers; an intentional export surface prevents internal implementation details from becoming accidental compatibility commitments. Dependency constraints and lockfiles serve different purposes: constraints express allowed versions, while a lockfile records the selected resolution.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
