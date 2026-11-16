# Nullable reference types and type system — C# interview

## Interview question
Do C# nullable reference types prevent NullReferenceException at runtime?

## Short answer
No. Nullable reference types are compile-time annotations and flow analysis. They help the compiler warn about possible null use, but runtime input, reflection, legacy APIs and suppressed warnings can still supply null.

## Detailed answer
Nullable reference annotations express developer intent and allow Roslyn to track whether a variable is maybe-null or not-null at a point in the program. The compiler emits warnings when code violates the declared contract. These annotations do not change the runtime representation of reference types and do not validate data arriving from a network, database or deserializer. Runtime validation remains necessary at trust boundaries; the null-forgiving operator should only be used when a stronger invariant is established elsewhere.

## Follow-up questions
1. How does flow analysis learn that a value is not null?
2. What does the null-forgiving operator change?
3. How do nullable annotations interact with older assemblies?
4. Where should runtime validation occur?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
static string NormalizeName(string? name)
{
    if (string.IsNullOrWhiteSpace(name))
        return "(unknown)";

    return name.Trim();
}

Console.WriteLine(NormalizeName(null));
Console.WriteLine(NormalizeName("  Ada  "));
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Nullable reference types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types) — Nullable annotations, null-state analysis and compiler diagnostics.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Nullable compiler option and warning context.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
