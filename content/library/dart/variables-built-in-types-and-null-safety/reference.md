# Variables, built-in types and null safety — Dart reference

## Scope and learning contract

This topic covers Dart variable declarations, inferred and explicit static types, built-in value types, mutability of bindings versus objects, and sound null safety. The curriculum baseline is Dart 3.x. Before release, the project must pin an exact stable Dart SDK patch, language version, compilation target and (where applicable) Flutter version. The language guide is the primary explanatory source; API and platform behavior must not be presented as a language guarantee.

After studying this article, a learner should be able to choose between `var`, an explicit type, `final`, `const` and `late`; distinguish a nullable type from a non-nullable type; explain flow promotion; and validate untrusted values before treating them as domain values.

## 1. Variables hold references to objects

Dart is object-oriented: values are objects, including numbers, booleans and `null`. A variable is a named storage location for a reference to a value. A declaration can state the type explicitly or let the analyzer infer it from the initializer:

```dart
var retryCount = 3;       // inferred static type: int
String displayName = 'Asha';
Object payload = 'queued'; // accepts values of any non-null Object subtype
```

Type inference does not make a variable dynamically typed. `retryCount` remains an `int`; assigning a `String` to it is rejected by static analysis. `Object` is a statically checked supertype. `dynamic` is different: it opts out of many static member checks at that point, so prefer `Object` or a more specific type when the value's shape is not yet known.

A declaration's type and the mutability of its binding are separate decisions. `var` permits reassignment when the new value is assignable to the inferred type. It does not make the referenced object mutable or immutable by itself.

## 2. `final`, `const` and object mutability

Use `final` when a variable should be assigned once. Use `const` when the value must be a compile-time constant. A `const` variable is implicitly final, but `final` does not mean that the referenced object is deeply immutable:

```dart
final scores = <int>[7, 9];
scores.add(11);             // the list object is mutable
// scores = <int>[1, 2];    // invalid: the binding is final

const taxRate = 0.18;
const fixedScores = <int>[7, 9];
// fixedScores.add(11);     // invalid: a const collection is immutable
```

A common design error is to assume `final List<T>` prevents changes to the list. It prevents replacing the reference, not mutating the object. If an API requires an immutable view or defensive ownership, design and document that contract explicitly; `final` alone is not a deep-immutability guarantee.

A `const` initializer must be a compile-time constant. A value that is only known at runtime cannot be used as a const value. Constant objects can be canonicalized by the language implementation, so do not use object identity as a substitute for value equality unless the relevant identity semantics are explicitly part of the API contract.

## 3. Built-in types and their boundaries

Dart gives language-level support to `int`, `double`, `String`, `bool`, records, functions, `List`, `Set`, `Map`, `Runes`, `Symbol` and `Null`. Collections are generic: `List<String>` communicates that elements are strings, while `Map<String, int>` communicates key and value types. Prefer typed collection literals when the intended element type is not obvious:

```dart
final tags = <String>{'stable', 'reviewed'};
final attemptsByUser = <String, int>{'user-17': 2};
final coordinates = (latitude: 12.97, longitude: 77.59);
```

`bool` is not interchangeable with numbers or other truthy/falsy values. Conditions require a boolean expression. A `String` is a sequence of UTF-16 code units; `String.length` therefore counts code units, not necessarily user-perceived characters. A visible grapheme such as a flag or a combining-character sequence can contain multiple code units. When user-facing text must be segmented by grapheme cluster, use the `characters` package and treat it as a package dependency rather than a built-in language primitive.

Dart's `int` and `double` are numeric types, but exact numeric representation and platform compilation details should be checked for the selected target. Avoid using floating-point equality for values that represent decimal currency; use an appropriate integer minor-unit or decimal strategy and define rounding rules.

## 4. Nullability is part of the static type

Dart types are non-nullable by default. `String` cannot contain `null`; `String?` can. This is not merely a documentation convention: the analyzer and compiler use the distinction to reject unsafe dereferences.

```dart
String requiredName = 'Mina';
String? optionalName;

if (optionalName != null) {
  print(optionalName.length); // promoted to String in this flow branch
}
```

A nullable local variable can be narrowed by a control-flow check. After the check proves it is not null, flow analysis promotes it to the corresponding non-nullable type for the relevant scope. If the value can change through a mutable field, getter, alias or other code path, promotion may not be soundly available. Copy a value to a local variable or redesign the API around a stable value rather than adding `!` reflexively.

The null-aware operator `?.` conditionally accesses a member; `??` supplies a fallback; `??=` assigns only when the left side is null; and postfix `!` asserts that a nullable expression is non-null. The assertion is a runtime check, not validation. If the value is null, it fails at runtime. Prefer an explicit branch or a meaningful fallback when null is a legitimate input.

## 5. Initialization and `late`

A non-nullable local variable must be definitely assigned before it is read. A nullable variable can begin as null. Top-level and instance fields have their own initialization rules. `late` tells the language that initialization will happen later, or requests lazy initialization when an initializer is supplied:

```dart
late final String configurationName;

void initialize() {
  configurationName = 'production-like-test';
}
```

The declaration does not prove that `initialize()` is called. Reading a `late` variable before it has been initialized causes a runtime error. Use `late` only when the lifecycle invariant is clear, enforced and tested. For dependency setup, constructor injection or an explicit nullable/initialization state may communicate the lifecycle more safely.

## 6. External data is not made safe by a type annotation

A value decoded from JSON, read from a file, received over HTTP or loaded from a database crosses a trust boundary. A cast such as `value as String` checks a runtime type; it does not validate domain constraints such as non-empty content, length, normalization or allowed values. Parse `Object?` into a domain type with explicit checks and a deliberate error result:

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

The length rule above is a product policy measured in UTF-16 code units, not a universal language rule. If the product requirement is 80 user-perceived characters, validate grapheme clusters instead. Keep parsing at the boundary and pass validated domain values inward.

## 7. Common misconceptions

- `var` means dynamic typing. **Incorrect:** inference determines a static type.
- `final` makes an object immutable. **Incorrect:** it prevents reassignment of the binding.
- `const` is interchangeable with `final`. **Incorrect:** `const` requires a compile-time constant value and const objects are immutable.
- `String?` and `String` differ only in documentation. **Incorrect:** nullability changes the static contract and permitted operations.
- `!` validates external data. **Incorrect:** it asserts non-null and can fail at runtime.
- `String.length` always counts visible characters. **Incorrect:** it counts UTF-16 code units.
- A successful run on one target proves all Dart targets behave identically. **Incorrect:** SDK, language version, compilation target and package versions must be pinned.

## 8. Design and review checklist

1. Is the inferred or declared type the narrowest useful type?
2. Is `dynamic` genuinely required, or should the boundary use `Object?` and parsing?
3. Is `final` being confused with deep immutability?
4. Is a `const` initializer actually compile-time constant?
5. Is nullable input handled explicitly, and does flow promotion remain valid?
6. Does `late` have a lifecycle invariant that can be tested?
7. Are external values validated beyond a runtime cast?
8. Does text length mean UTF-16 code units, code points or grapheme clusters?
9. Are SDK patch, language version, target and dependencies pinned?

## Source basis and review state

- [Dart language — Variables](https://dart.dev/language/variables): inference, declarations, initialization, `late`, `final` and `const`.
- [Dart language — Built-in types](https://dart.dev/language/built-in-types): supported built-in types, booleans and Unicode/string representation.
- [Dart language — The type system](https://dart.dev/language/type-system): static type checking, runtime checks and sound typing.
- [Dart language — Sound null safety](https://dart.dev/null-safety): non-nullable-by-default and sound null safety principles.
- [Dart language — Understanding null safety](https://dart.dev/null-safety/understanding-null-safety): flow analysis and type promotion.

The official pages were consulted for this authoring pass on 2026-11-15. The claims above are original explanations, not copied documentation. A reviewer must still check each claim against the exact stable SDK/language version selected for Codivara and record the exact supporting headings, edition/version and attribution review. Source verification and independent editorial approval remain pending.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target not yet pinned
Toolchain policy: dart analyze and dart test/run with exact SDK and target recorded; no Dart SDK is available in the current authoring environment
Primary sources: https://dart.dev/language/variables ; https://dart.dev/language/built-in-types ; https://dart.dev/language/type-system ; https://dart.dev/null-safety ; https://dart.dev/null-safety/understanding-null-safety
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
