# Functions, lexical scope and closures — Dart reference

## Scope and learning outcomes
Functions are objects and have function types, so they can be stored, passed as arguments and returned. Dart supports required positional parameters, optional positional parameters in square brackets and named parameters in braces; named parameters are optional unless marked `required`. Arrow syntax is shorthand for a single expression. Lexical scope means a function resolves names from the source location where it is declared. A closure retains access to variables from its surrounding lexical scope even after the outer function has returned. Closures capture variables, not frozen snapshots, so later mutation can affect a closure’s result.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Functions are objects and have function types, so they can be stored, passed as arguments and returned. Dart supports required positional parameters, optional positional parameters in square brackets and named parameters in braces; named parameters are optional unless marked `required`. Arrow syntax is shorthand for a single expression. Lexical scope means a function resolves names from the source location where it is declared. A closure retains access to variables from its surrounding lexical scope even after the outer function has returned. Closures capture variables, not frozen snapshots, so later mutation can affect a closure’s result.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Write a function that returns an `IntTransform` closure. Capture a configuration offset and a call counter, then demonstrate that the closure retains both after the factory returns. Add a named parameter with a default and one required named parameter. Pass the function to `map` or another higher-order function.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test function type compatibility, required named argument enforcement, optional defaults, closure state across repeated calls, and lexical shadowing. Add two closures from separate factory calls and prove their captured state is independent. Avoid relying on undocumented iteration/capture quirks; make state ownership explicit.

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
- [Dart — Functions](https://dart.dev/language/functions) — Declarations, parameters, anonymous functions, scope and closures.
- [Dart API — Function](https://api.dart.dev/dart-core/Function-class.html) — Function objects and callable behavior.
- [Effective Dart — Usage](https://dart.dev/effective-dart/usage) — API and function design guidance.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Functions](https://dart.dev/language/functions) — Declarations, parameters, anonymous functions, scope and closures.
- [Dart API — Function](https://api.dart.dev/dart-core/Function-class.html) — Function objects and callable behavior.
- [Effective Dart — Usage](https://dart.dev/effective-dart/usage) — API and function design guidance.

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
