# Types, variables, conversions and operators — C# interview

## Interview question
What is the difference between copying a value type and copying a reference-type variable in C#?

## Short answer
A value-type assignment copies the value. A reference-type assignment copies the reference, so both variables may refer to the same object. This distinction affects observable mutation, not simply where a variable is stored.

## Detailed answer
For a value type such as `int` or a user-defined struct, assignment produces an independent value copy. For a class instance, assignment copies the object reference; both variables can then observe mutations to the same instance. Numeric conversions are separately governed by conversion rules and may narrow or lose information. A robust answer identifies the actual declared type, uses explicit conversions where intent is important, and tests boundary behavior rather than assuming a cast validates data.

## Follow-up questions
1. Does a reference-type local variable contain the object itself?
2. When can boxing occur?
3. What does a checked context cover?
4. Why is decimal often selected for currency values?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [The C# type system](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types) — Value types and reference types; type categories and assignment semantics.
- [Built-in types](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types) — Built-in value types and reference types.
- [C# operators and expressions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators) — Arithmetic, comparison, Boolean, equality and conversion-related operators.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
