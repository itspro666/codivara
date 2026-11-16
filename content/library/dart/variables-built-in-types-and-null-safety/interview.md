# Variables, built-in types and null safety — Dart interview guide

## Core question
A Dart service receives a `displayName` field from an untrusted JSON payload. Explain how you would model the value, validate it, and decide between `var`, an explicit type, `final`, `const` and `late`. What does sound null safety guarantee, and what does it not guarantee?

## Interview-ready answer
Dart uses static types with inference: `var` infers a static type rather than opting into dynamic typing. Types are non-nullable by default; a `?` suffix makes a type nullable. Flow analysis can promote a nullable local after a null check. `final` prevents reassignment of a variable, not mutation of the referenced object; `const` represents a compile-time constant. External data still needs runtime parsing and domain validation. A cast or `!` assertion is not a substitute for validation.

## Detailed answer

### 1. Model the boundary honestly

A JSON decoder produces values whose shape must be checked. At a boundary, accept `Object?` or a decoded map with carefully checked fields. Do not immediately write `payload['displayName'] as String` and assume the domain contract is satisfied. That cast can reject a non-string value, but it does not reject an empty string, an overlong value, disallowed characters or an invalid normalization form.

A parser should distinguish at least three conditions:

- The field is absent or null, if the product contract permits absence.
- The runtime value has the wrong type.
- The value is a string but violates the domain rule.

The parser should return a validated domain value or a deliberate error/result type. The rule for length must state whether it counts UTF-16 code units, Unicode code points or grapheme clusters. Dart's `String.length` counts UTF-16 code units; user-perceived character limits need a grapheme-aware strategy.

### 2. Explain inference and type choice

`var count = 0` infers `int`; the variable remains statically typed. Use an explicit type when it clarifies an API contract or when inference would be too broad. `Object?` is useful at an untrusted boundary because it keeps static checking while representing arbitrary values. `dynamic` suppresses many static checks and should be limited to deliberate interoperability or dynamic-schema boundaries.

### 3. Distinguish binding and object mutability

`final items = <String>[]` prevents assigning a different list to `items`, but it does not prevent `items.add(...)`. A const collection is immutable and must be compile-time constant. If an API promises immutable data, a final local reference is insufficient; enforce the collection/value contract at the API boundary.

### 4. Explain null safety and flow promotion

`String` excludes null; `String?` permits it. After `if (name == null) return`, Dart can promote a local `String?` to `String` in the remaining flow. Promotion is based on what the analyzer can prove. Mutable fields, getters and intervening writes can prevent promotion because the value might change after the check. Copying a field to a local can establish a stable value.

The postfix `!` asserts non-nullness and can fail at runtime. It should not be used to silence analysis when the code has not established the invariant. `?.`, `??` and `??=` express conditional access and fallback/initialization behavior without asserting that a value must exist.

### 5. Explain `late`

`late` supports deferred initialization and lazy initialization. It transfers part of the initialization guarantee from static definite-assignment analysis to a runtime check. If a late variable is read before assignment, the read fails at runtime. It is appropriate only when the lifecycle is explicit and testable; constructor injection or an explicit state model is often easier to reason about.

## Code scenario

```dart
String parseDisplayName(Object? value) {
  if (value is! String) {
    throw FormatException('displayName must be a string');
  }
  final name = value.trim();
  if (name.isEmpty || name.length > 80) {
    throw FormatException('displayName must contain 1–80 UTF-16 code units');
  }
  return name;
}
```

Ask the candidate to identify the type promotion, the runtime validation, the domain policy and the Unicode caveat. Ask whether the 80-unit rule is appropriate for the product. A strong candidate notices that this is a policy decision, not a guarantee provided by Dart.

## Edge cases and follow-ups

1. **Why is `var` not dynamic?** Explain inferred static type and show why assigning a different type is rejected.
2. **Does `final List<int>` make the list immutable?** No; it makes the binding non-reassignable. Discuss immutable collection APIs or defensive copies.
3. **When would you use `Object?` instead of `dynamic`?** At a boundary where the runtime shape is unknown but validation should remain statically checked.
4. **What does `!` do?** It asserts a nullable expression is non-null and can throw if that assertion is false; it does not parse or validate external input.
5. **Why might a nullable field not promote after a null check?** The value may be mutable or obtained through a getter and could change between the check and use. Discuss stable locals and the language-version-specific promotion rules.
6. **What is the difference between `final` and `const`?** Single assignment versus compile-time constant value; discuss object mutability.
7. **What does `late` trade off?** Deferred/lazy initialization convenience for runtime initialization checking and lifecycle risk.
8. **Does `String.length` count visible characters?** No, it counts UTF-16 code units. Explain grapheme clusters and the optional `characters` package.
9. **How would you test the parser?** Wrong type, null, empty-after-trim, maximum and over-maximum length, Unicode boundary and valid normalized value.
10. **What must be pinned before claiming reproducibility?** Dart SDK patch, language version, target, dependencies/lockfile, command and exact output evidence.

## Interviewer intent
Assess whether the candidate understands static typing as a design tool rather than syntax; can distinguish type checks from domain validation; understands null-safety soundness and its boundaries; and can reason about Unicode and object mutability without overclaiming.

## Evaluation rubric

| Dimension | Strong evidence | Weak or incorrect answer |
|---|---|---|
| Type inference | States that `var` infers a static type | Says `var` is dynamically typed |
| Null safety | Explains nullable types and flow promotion | Treats `?` as documentation only |
| Validation | Separates runtime type check from domain validation | Uses `as String` as complete validation |
| Mutability | Distinguishes final binding from mutable object | Claims final list is immutable |
| `late` | Identifies runtime read-before-write risk | Treats late as guaranteed initialization |
| Unicode | Knows `String.length` counts UTF-16 code units | Equates it with visible characters |
| Testing | Includes invalid, boundary and Unicode cases | Tests only one happy path |

## Suggested progression

- **Foundation:** Explain `var`, explicit types, nullable and non-nullable declarations.
- **Intermediate:** Parse `Object?` safely, explain promotion and distinguish final from const.
- **Advanced:** Design a domain value object, define Unicode length semantics, and explain how SDK/language-version changes affect analysis and promotion.

Do not attribute this question to a named employer. It is an original Codivara practice prompt.

## Source basis and review state

- [Dart language — Variables](https://dart.dev/language/variables)
- [Dart language — Built-in types](https://dart.dev/language/built-in-types)
- [Dart language — The type system](https://dart.dev/language/type-system)
- [Dart language — Sound null safety](https://dart.dev/null-safety)
- [Dart language — Understanding null safety](https://dart.dev/null-safety/understanding-null-safety)

These official pages were consulted on 2026-11-15. Independent claim-to-source verification and editorial approval remain pending.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch and target pending
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
