# Generics, collections and LINQ

## Core contract
Generics let a type or method operate over a type parameter while preserving compile-time type safety. Collection interfaces describe capabilities such as enumeration, indexing or mutation; the concrete collection determines performance and behavior. LINQ composes query operators over sequences. Many `IEnumerable<T>` operators use deferred execution, so source changes and side effects can be observed later when enumeration occurs; materialize deliberately when a stable snapshot is required.

## Worked example
```csharp
var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);
```

The query composes filtering, ordering and projection. `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.

## Boundary and failure analysis
An empty source produces an empty array; `First` and `Single` have different empty/multiple-element failure contracts. Re-enumerating a deferred query can repeat work or side effects. Do not confuse `IQueryable<T>` provider translation with in-memory `IEnumerable<T>` execution.

## Common misconceptions
- Assuming LINQ always executes when the query variable is assigned.
- Using `Single` when uniqueness is not enforced by the data contract.
- Assuming every LINQ query runs in memory or translates to SQL identically.
- Choosing a collection without considering lookup, insertion and ordering requirements.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Generic types and methods](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics) — Generic type parameters, constraints, variance and generic methods.
- [Language Integrated Query (LINQ)](https://learn.microsoft.com/en-us/dotnet/csharp/linq) — Query syntax, method syntax and query execution.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
