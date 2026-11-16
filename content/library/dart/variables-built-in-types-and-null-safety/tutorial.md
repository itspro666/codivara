# Practical lab — Variables, built-in types and null safety (Dart)

## Learning outcome
Build a small input-normalization component that uses inferred and explicit types, immutable bindings, nullable values, flow promotion and runtime validation. By the end, you should be able to explain why a type annotation does not validate untrusted input and distinguish a nullable value from an invalid value.

## Prerequisites and environment
- Basic Dart functions, conditionals and collection syntax.
- A pinned Dart 3.x SDK and a disposable working directory.
- No network service or production data is required.

The authoring environment used for this content pass did not have the Dart SDK installed. Therefore, code below is a proposed lab fixture and its output is not reported as observed. Before publication, run `dart --version`, `dart analyze`, and `dart run` using the exact project language version and record stdout, stderr, exit code, SDK and target.

## Part A — Observe inference and binding mutability

Create `bin/variables_lab.dart`:

```dart
void main() {
  var retryCount = 2;
  retryCount += 1;

  final labels = <String>['draft', 'review'];
  labels.add('approved-candidate');

  const maxAttempts = 3;

  print('retryCount=$retryCount');
  print('labels=${labels.join(",")}');
  print('maxAttempts=$maxAttempts');
}
```

Reason through each declaration:

1. `retryCount` is inferred as `int`; incrementing it is valid, but assigning a string is not.
2. `labels` is a final binding to a mutable list. Adding an element mutates the list object without reassigning the binding.
3. `maxAttempts` is a compile-time constant.

**Expected output to verify, not yet observed:**

```text
retryCount=3
labels=draft,review,approved-candidate
maxAttempts=3
```

Change `retryCount` to `retryCount = 'three';` and run the analyzer. Record the diagnostic as a negative static-analysis test; do not leave the invalid statement in the passing fixture.

## Part B — Parse nullable, untrusted input

Add this function to the same file:

```dart
String parseDisplayName(Object? input) {
  if (input is! String) {
    throw FormatException('displayName must be a string');
  }

  final normalized = input.trim();
  if (normalized.isEmpty || normalized.length > 80) {
    throw FormatException('displayName must contain 1–80 UTF-16 code units');
  }
  return normalized;
}
```

The parameter is `Object?` because the caller may supply any object or null. The `is! String` check validates the runtime type and promotes `input` to `String` on the remaining path. `trim()` creates the normalized value. The length check is a deliberately explicit product policy measured in UTF-16 code units; it is not a Dart language limit and does not count user-perceived grapheme clusters.

Add a small driver:

```dart
void main() {
  final tooLong = List.filled(81, 'x').join();
  final candidates = <Object?>['  Asha  ', null, 42, '   ', tooLong];
  for (final candidate in candidates) {
    try {
      print(parseDisplayName(candidate));
    } on FormatException catch (error) {
      print('rejected: ${error.message}');
    }
  }
}
```

The over-limit value is constructed with `List.filled` and `join`, so the fixture uses ordinary Dart collection and string APIs.

**Expected behavior to verify:** the first candidate is normalized to `Asha`; null and integer values are rejected as wrong types; whitespace-only and over-limit strings are rejected by the domain rule. Capture the exact messages and exit status after execution. This guide does not claim an observed run.

## Part C — Compare nullable flow with an assertion

```dart
int displayNameLength(String? name) {
  if (name == null) return 0;
  return name.length; // promoted to String after the guard
}
```

This function assigns a defined policy to absence. Contrast it with `name!.length`: the assertion would throw if the caller supplied null. The `!` operator does not sanitize or validate a value. Use it only when a separate invariant proves non-nullness and the failure is intentionally acceptable.

## Part D — Test matrix

| Case | Input | Required result |
|---|---|---|
| Normal | `'  Asha  '` | Returns `'Asha'` |
| Null | `null` | `FormatException` for wrong type |
| Wrong runtime type | `42` | `FormatException` for wrong type |
| Empty after trim | `'   '` | `FormatException` for length policy |
| Maximum accepted | 80 non-space code units | Accepted |
| Over maximum | 81 non-space code units | `FormatException` for length policy |
| Unicode boundary | A string containing a supplementary character or combining sequence | Confirm the chosen UTF-16-unit policy; compare with grapheme count if product requirements use visible characters |
| Nullable flow | null and non-null values passed to `displayNameLength` | 0 for null; length for non-null |

Turn the matrix into automated tests with `package:test` in the pinned project. Do not claim a test passed until the command has run and the result is stored. Include exact command, toolchain version, stdout/stderr, exit code and code/output hashes.

## Extension — Make the policy explicit

Refactor the parser to return a small immutable `DisplayName` value object rather than a raw string. Decide whether normalization belongs in the constructor or a factory. Add a test proving that invalid values cannot create an instance. If the application requires a grapheme limit, add the `characters` package, pin it in the lockfile, and test combining marks and emoji sequences. Explain why a package-level grapheme API is distinct from `String.length`.

## Evidence requirements

For each executed case, retain the exact Dart source bytes and SHA-256, `dart --version`, target and language version, dependency lockfile, command, stdout, stderr, exit code and test inputs. Store expected output separately from observed output. A local pass is local evidence only; it is not trusted-runner evidence and does not satisfy publication requirements. Re-run the complete matrix whenever the source, SDK, target, dependencies or expected behavior changes.

## Cleanup and safety

Use a temporary project. Do not use real user records. Keep the lockfile and exact source bytes with the verification record. Remove only files created by this lab after evidence capture.

## Sources for this lab

- [Dart — Variables](https://dart.dev/language/variables)
- [Dart — Built-in types](https://dart.dev/language/built-in-types)
- [Dart — The type system](https://dart.dev/language/type-system)
- [Dart — Sound null safety](https://dart.dev/null-safety)
- [Dart — Understanding null safety](https://dart.dev/null-safety/understanding-null-safety)
- [Dart package — characters](https://pub.dev/packages/characters) (only for the optional grapheme-cluster extension; pin a version before use)

Source claims and examples require independent review. This tutorial is DRAFT and has not been executed because the Dart SDK was unavailable in the authoring environment.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact SDK patch and target pending
Execution: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Expected output: SPECIFIED_FOR_VERIFICATION_NOT_OBSERVED
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
