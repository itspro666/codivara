# Practical lab — Functions, lexical scope and closures (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of functions, lexical scope and closures, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
typedef IntTransform = int Function(int value);

IntTransform makeOffset(int offset) {
  var calls = 0;
  return (int value) {
    calls++;
    return value + offset + calls - 1;
  };
}

String formatUser(String name, {String prefix = 'User', required int id}) {
  return '$prefix#$id: $name';
}

void main() {
  final transform = makeOffset(10);
  print(transform(1));
  print(transform(1));
  print(formatUser('Asha', id: 7));
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Write a function that returns an `IntTransform` closure. Capture a configuration offset and a call counter, then demonstrate that the closure retains both after the factory returns. Add a named parameter with a default and one required named parameter. Pass the function to `map` or another higher-order function.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test function type compatibility, required named argument enforcement, optional defaults, closure state across repeated calls, and lexical shadowing. Add two closures from separate factory calls and prove their captured state is independent. Avoid relying on undocumented iteration/capture quirks; make state ownership explicit.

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
- [Dart — Functions](https://dart.dev/language/functions) — Declarations, parameters, anonymous functions, scope and closures.
- [Dart API — Function](https://api.dart.dev/dart-core/Function-class.html) — Function objects and callable behavior.
- [Effective Dart — Usage](https://dart.dev/effective-dart/usage) — API and function design guidance.



## Topic-specific source basis (review pending)
- [Dart — Functions](https://dart.dev/language/functions) — Declarations, parameters, anonymous functions, scope and closures.
- [Dart API — Function](https://api.dart.dev/dart-core/Function-class.html) — Function objects and callable behavior.
- [Effective Dart — Usage](https://dart.dev/effective-dart/usage) — API and function design guidance.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
