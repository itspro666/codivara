# Operators, control flow and pattern matching — Dart reference

## Scope and learning outcomes
Operators combine values and express arithmetic, comparison, type tests, assignment and null-aware behavior. Precedence affects how expressions group; parentheses should clarify non-obvious intent. `if` and `switch` support branching, while Dart 3 patterns can destructure records and collections, test types and bind variables. Switch expressions return a value and must be exhaustive for the static input type; guards add conditions to a matched case. Pattern matching does not validate arbitrary external data by itself: the shape and domain constraints still need explicit checks. Null-aware operators such as `?.`, `??` and `??=` provide concise nullable flows.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Operators combine values and express arithmetic, comparison, type tests, assignment and null-aware behavior. Precedence affects how expressions group; parentheses should clarify non-obvious intent. `if` and `switch` support branching, while Dart 3 patterns can destructure records and collections, test types and bind variables. Switch expressions return a value and must be exhaustive for the static input type; guards add conditions to a matched case. Pattern matching does not validate arbitrary external data by itself: the shape and domain constraints still need explicit checks. Null-aware operators such as `?.`, `??` and `??=` provide concise nullable flows.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Write a switch expression that classifies integers, strings and a named record. Add a guard for a meaningful numeric range and a default branch for unsupported values. Add a second exercise that destructures a map only after verifying the input has the required keys and value types.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test every pattern branch, guard boundary values, unmatched values, nullable input, record shape and malformed map data. Include precedence cases where parentheses change the result. Ensure the switch expression is exhaustive and that no default branch silently accepts malformed external input as valid domain data.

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
- [Dart — Operators](https://dart.dev/language/operators) — Operator behavior, precedence and null-aware operators.
- [Dart — Branches](https://dart.dev/language/branches) — if, switch and control-flow branches.
- [Dart — Patterns](https://dart.dev/language/patterns) — Pattern matching, destructuring and guards.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Operators](https://dart.dev/language/operators) — Operator behavior, precedence and null-aware operators.
- [Dart — Branches](https://dart.dev/language/branches) — if, switch and control-flow branches.
- [Dart — Patterns](https://dart.dev/language/patterns) — Pattern matching, destructuring and guards.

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
