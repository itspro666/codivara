# Functions, lexical scope and closures — Dart interview guide

## Core question
What is a closure in Dart, and what is the difference between lexical scope and dynamic lookup?

## Interview-ready answer
A closure is a function object together with access to the lexical environment in which it was created. Dart resolves identifiers according to source nesting, not the caller’s current stack frame. Captured variables remain accessible after the outer function returns, and if a captured variable is mutated, later closure calls can observe the updated value. Function types describe parameter and return contracts and make callback APIs more explicit.

## Detailed discussion
Functions are objects and have function types, so they can be stored, passed as arguments and returned. Dart supports required positional parameters, optional positional parameters in square brackets and named parameters in braces; named parameters are optional unless marked `required`. Arrow syntax is shorthand for a single expression. Lexical scope means a function resolves names from the source location where it is declared. A closure retains access to variables from its surrounding lexical scope even after the outer function has returned. Closures capture variables, not frozen snapshots, so later mutation can affect a closure’s result.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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
A closure is a function object together with access to the lexical environment in which it was created. Dart resolves identifiers according to source nesting, not the caller’s current stack frame. Captured variables remain accessible after the outer function returns, and if a captured variable is mutated, later closure calls can observe the updated value. Function types describe parameter and return contracts and make callback APIs more explicit.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
