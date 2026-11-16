# Operators, control flow and pattern matching — Dart interview guide

## Core question
What does a switch pattern add beyond a traditional switch statement, and why is exhaustiveness useful?

## Interview-ready answer
Patterns can test a value’s shape or type and bind parts of it to variables; destructuring can make record and collection handling concise. Guards refine a matched case with an additional boolean condition. Exhaustive switch expressions force the implementation to account for every possible value in the static input domain, helping detect omissions when a sealed or enum domain changes. Pattern matching still needs explicit validation at untrusted boundaries.

## Detailed discussion
Operators combine values and express arithmetic, comparison, type tests, assignment and null-aware behavior. Precedence affects how expressions group; parentheses should clarify non-obvious intent. `if` and `switch` support branching, while Dart 3 patterns can destructure records and collections, test types and bind variables. Switch expressions return a value and must be exhaustive for the static input type; guards add conditions to a matched case. Pattern matching does not validate arbitrary external data by itself: the shape and domain constraints still need explicit checks. Null-aware operators such as `?.`, `??` and `??=` provide concise nullable flows.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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
Patterns can test a value’s shape or type and bind parts of it to variables; destructuring can make record and collection handling concise. Guards refine a matched case with an additional boolean condition. Exhaustive switch expressions force the implementation to account for every possible value in the static input domain, helping detect omissions when a sealed or enum domain changes. Pattern matching still needs explicit validation at untrusted boundaries.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
