# Libraries, packages and pub tooling — Dart reference

## Scope and learning outcomes
A Dart library is a unit of privacy and namespace organization. Imports bring declarations into scope; prefixes avoid name collisions, and `show`/`hide` can narrow imported names. Identifiers beginning with underscore are library-private, not package-private or class-private. Packages are managed by pub and described by `pubspec.yaml`; dependencies may come from hosted packages, local paths or Git sources. Applications generally commit the lockfile to preserve resolved versions. Reusable packages should declare supported SDK constraints and keep public APIs intentional. Workspaces can coordinate multiple packages in a repository, but each package still needs clear dependency ownership.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
A Dart library is a unit of privacy and namespace organization. Imports bring declarations into scope; prefixes avoid name collisions, and `show`/`hide` can narrow imported names. Identifiers beginning with underscore are library-private, not package-private or class-private. Packages are managed by pub and described by `pubspec.yaml`; dependencies may come from hosted packages, local paths or Git sources. Applications generally commit the lockfile to preserve resolved versions. Reusable packages should declare supported SDK constraints and keep public APIs intentional. Workspaces can coordinate multiple packages in a repository, but each package still needs clear dependency ownership.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Create a package with a small public API in `lib/` and implementation details under `lib/src/`. Export only the intended function from a barrel library. Add one dependency and one development dependency in `pubspec.yaml`; run `dart pub get` and inspect the lockfile. Create a second local package only if you need to demonstrate a workspace; do not introduce workspace complexity into a single-package exercise.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test that public imports work, private implementation files are not accidentally exported, import prefixes resolve collisions, dependency constraints resolve, and a clean install reproduces the lockfile. Test package behavior from a separate consumer package rather than only from inside the implementation package.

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
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Imports, exports, prefixes, show/hide and library privacy.
- [Dart — Pub packages](https://dart.dev/tools/pub/packages) — Package layout, pubspec and dependency management.
- [Dart — Pub workspaces](https://dart.dev/tools/pub/workspaces) — Multi-package repository organization.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Libraries and imports](https://dart.dev/language/libraries) — Imports, exports, prefixes, show/hide and library privacy.
- [Dart — Pub packages](https://dart.dev/tools/pub/packages) — Package layout, pubspec and dependency management.
- [Dart — Pub workspaces](https://dart.dev/tools/pub/workspaces) — Multi-package repository organization.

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
