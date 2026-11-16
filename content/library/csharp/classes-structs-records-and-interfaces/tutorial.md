# Practical lab: Classes, structs, records and interfaces

## Measurable outcome
Choose and implement a class, struct, record and interface based on explicit domain semantics.

## Prerequisites
Types, constructors, properties, assignment and basic object-oriented design.

## Starting code
```csharp
public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);
```

## Guided investigation
1. Model an entity with a class or record class and write down its identity rule.
2. Model a small coordinate or measurement as a readonly struct.
3. Extract a capability into an interface and implement it in two distinct types.
4. Test record equality, reference equality and struct copying separately.
5. Document when changing a type from class to struct would be a breaking semantic change.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Model a payment-method abstraction with two implementations and a separate immutable value type for currency amount. Write tests that distinguish identity from value equality.

## Evidence to attach before publication
- Exact code SHA-256: `d1093d633647d275aa12098fe98bc637654226db76fe3252db03204688f500ab`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Class declarations, constructors, members and object initializers.
- [C# structs](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/structs) — Structs as value types; copying and readonly structs.
- [C# record types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Record class, record struct, value equality and with expressions.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface contracts and implementation.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
