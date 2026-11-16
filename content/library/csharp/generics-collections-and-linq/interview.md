# Generics, collections and LINQ — C# interview

## Interview question
What is deferred execution in LINQ, and why can it create surprising behavior?

## Short answer
Many LINQ operators return a query that runs when enumerated, not when defined. Re-enumeration can repeat source access, observe mutations or repeat side effects; materialize when a stable snapshot or single execution is required.

## Detailed answer
Sequence operators such as `Where` and `Select` commonly build an enumerable pipeline. The pipeline is evaluated as the consumer enumerates it. If the underlying collection changes before enumeration, the result can change; enumerating twice can repeat computation or external effects. `ToArray` or `ToList` materializes the sequence at a defined point. `IQueryable<T>` is different because an expression tree may be translated by a provider, such as a database provider, so SQL translation and server execution must be checked independently.

## Follow-up questions
1. What is the difference between IEnumerable<T> and IQueryable<T>?
2. When should you use ToArray or ToList?
3. Why can First and Single fail differently?
4. How can ordering affect paging correctness?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Generic types and methods](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics) — Generic type parameters, constraints, variance and generic methods.
- [Language Integrated Query (LINQ)](https://learn.microsoft.com/en-us/dotnet/csharp/linq) — Query syntax, method syntax and query execution.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
