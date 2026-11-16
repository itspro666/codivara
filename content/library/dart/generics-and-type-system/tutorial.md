# Practical lab — Generics and type system (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of generics and type system, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
class Result<T> {
  final T value;
  const Result(this.value);
}

T maximum<T extends num>(T left, T right) => left > right ? left : right;

T firstOr<T>(Iterable<T> values, T fallback) {
  return values.isEmpty ? fallback : values.first;
}

void main() {
  final result = Result<String>('ready');
  print(result.value.toUpperCase());
  print(maximum<int>(4, 9));
  print(firstOr<double>(const [], 0.0));
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Implement a generic `Result<T>` wrapper and a generic selection function that returns a value of the same type as its inputs. Add a bounded numeric helper. Try valid and invalid type arguments and record analyzer diagnostics. Replace an unsafe `dynamic` parameter with `Object?` plus a type check, then compare the caller experience.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test several type arguments, empty and non-empty iterables, numeric bounds, nullability, inference and an invalid runtime cast. Add compile-time negative examples as separate analyzer fixtures rather than leaving them in the passing source. Confirm no API silently returns `dynamic` where a generic result type is intended.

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
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.



## Topic-specific source basis (review pending)
- [Dart — Generics](https://dart.dev/language/generics) — Type parameters, bounds and generic collections.
- [Dart — The type system](https://dart.dev/language/type-system) — Sound typing, inference, static analysis and runtime checks.
- [Dart — Type promotion](https://dart.dev/language/type-system#type-promotion) — Flow-based promotion of local values.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
