# Practical lab — Operators, control flow and pattern matching (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of operators, control flow and pattern matching, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
String describe(Object value) => switch (value) {
  int n when n < 0 => 'negative integer',
  int n => 'integer $n',
  (String name, int score) => '$name scored $score',
  _ => 'unsupported value',
};

void main() {
  print(describe(-2));
  print(describe(('Asha', 91)));
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Write a switch expression that classifies integers, strings and a named record. Add a guard for a meaningful numeric range and a default branch for unsupported values. Add a second exercise that destructures a map only after verifying the input has the required keys and value types.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test every pattern branch, guard boundary values, unmatched values, nullable input, record shape and malformed map data. Include precedence cases where parentheses change the result. Ensure the switch expression is exhaustive and that no default branch silently accepts malformed external input as valid domain data.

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
- [Dart — Operators](https://dart.dev/language/operators) — Operator behavior, precedence and null-aware operators.
- [Dart — Branches](https://dart.dev/language/branches) — if, switch and control-flow branches.
- [Dart — Patterns](https://dart.dev/language/patterns) — Pattern matching, destructuring and guards.



## Topic-specific source basis (review pending)
- [Dart — Operators](https://dart.dev/language/operators) — Operator behavior, precedence and null-aware operators.
- [Dart — Branches](https://dart.dev/language/branches) — if, switch and control-flow branches.
- [Dart — Patterns](https://dart.dev/language/patterns) — Pattern matching, destructuring and guards.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
