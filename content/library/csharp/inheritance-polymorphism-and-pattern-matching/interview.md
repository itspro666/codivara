# Inheritance, polymorphism and pattern matching — C# interview

## Interview question
How does virtual dispatch differ from pattern matching in C#?

## Short answer
Virtual dispatch chooses an overridden instance member according to the runtime type. Pattern matching evaluates a value against explicit patterns at a particular expression or statement and can bind data from the matched shape.

## Detailed answer
Use virtual dispatch when behavior belongs to a stable polymorphic contract implemented by each subtype. Use pattern matching when a caller needs to branch over known data variants or inspect properties. Inheritance should preserve substitutability; a derived type that violates the base contract is a design defect even if the compiler accepts it. Pattern order and fallback behavior are part of correctness, particularly as a hierarchy evolves.

## Follow-up questions
1. What does the Liskov substitution principle require?
2. When is an interface preferable to a base class?
3. Why does pattern order matter?
4. How would you detect a new subtype not handled by a switch?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
public abstract record Message;
public sealed record TextMessage(string Text) : Message;
public sealed record RetryMessage(int Attempt) : Message;

static string Describe(Message message) => message switch
{
    TextMessage { Text.Length: > 0 } text => $"text:{text.Text.Length}",
    TextMessage => "text:empty",
    RetryMessage { Attempt: >= 3 } => "retry:limit",
    RetryMessage retry when retry.Attempt >= 0 => $"retry:{retry.Attempt}",
    _ => throw new ArgumentOutOfRangeException(nameof(message))
};
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Base classes, derived classes and virtual members.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface implementation and polymorphic contracts.
- [Pattern matching](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns) — Type, declaration, property, relational, logical and list patterns.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
