# Practical lab: Inheritance, polymorphism and pattern matching

## Measurable outcome
Use polymorphic contracts and ordered patterns to model a closed set of message variants safely.

## Prerequisites
Classes, records, interfaces, properties and switch expressions.

## Starting code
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

## Guided investigation
1. Define a base abstraction and two sealed derived record types.
2. Write a switch expression using type and property patterns.
3. Add a threshold branch and a fallback failure branch.
4. Test each record variant, empty text and values at the threshold.
5. Add a third derived type and inspect which compiler diagnostics or tests identify missing behavior.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Model order-payment events as a closed hierarchy and build a reducer that handles every event variant. Keep state transition behavior explicit and test all variants.

## Evidence to attach before publication
- Exact code SHA-256: `736602dced622a9b110e7cd44a77eedcd98b7ed429d15f82034b5ac7ba278893`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Base classes, derived classes and virtual members.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface implementation and polymorphic contracts.
- [Pattern matching](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns) — Type, declaration, property, relational, logical and list patterns.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
