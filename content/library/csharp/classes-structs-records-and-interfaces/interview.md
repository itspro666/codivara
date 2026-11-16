# Classes, structs, records and interfaces — C# interview

## Interview question
How do class, struct, record class and record struct differ in C#?

## Short answer
Classes and record classes are reference types; structs and record structs are value types. The record modifier adds data-oriented generated behavior such as value equality and `with` expressions, but it does not change the underlying class-versus-struct category.

## Detailed answer
Choose a class when object identity, shared mutable state or inheritance is central. Choose a struct for a small value with clear copy semantics; prefer readonly structs when immutability is appropriate. Records are useful when value equality and data-centric operations are desired. `record class` still uses reference-type assignment, while `record struct` copies its value. Interfaces describe a contract and allow multiple implementations, but they do not impose immutability, ownership or performance properties.

## Follow-up questions
1. Why can record equality be wrong for an entity with database identity?
2. What happens when a struct is copied?
3. When should a struct be readonly?
4. Can an interface guarantee that an implementation is thread-safe?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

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
