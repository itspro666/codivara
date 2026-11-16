# Practical lab: Generics, collections and LINQ

## Measurable outcome
Compose a typed LINQ query and demonstrate exactly when it executes and materializes.

## Prerequisites
Arrays, generic types, lambda expressions and IEnumerable<T>.

## Starting code
```csharp
var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);
```

## Guided investigation
1. Create a source sequence and a LINQ query using Where and Select.
2. Change the source before enumeration and observe deferred execution.
3. Materialize the query and verify that the resulting snapshot does not change.
4. Test empty, single-item and duplicate data for the chosen terminal operator.
5. Compare an in-memory IEnumerable query with a provider-backed IQueryable query at a conceptual level.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a product filtering pipeline that validates input criteria, applies deterministic ordering and returns a bounded page. Add tests for empty data, duplicate sort keys and stable pagination ordering.

## Evidence to attach before publication
- Exact code SHA-256: `eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Generic types and methods](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics) — Generic type parameters, constraints, variance and generic methods.
- [Language Integrated Query (LINQ)](https://learn.microsoft.com/en-us/dotnet/csharp/linq) — Query syntax, method syntax and query execution.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
