# Practical lab: Nullable reference types and type system

## Measurable outcome
Express nullability in API contracts and handle untrusted nullable values without suppressing analysis.

## Prerequisites
Reference types, method contracts, conditional flow and compiler warnings.

## Starting code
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

## Guided investigation
1. Enable nullable analysis for the project.
2. Annotate inputs and returns according to their actual contract.
3. Add guards to narrow maybe-null values before use.
4. Build with warnings visible and inspect nullability mismatches at API boundaries.
5. Test null from deserialization or external data separately from compile-time analysis.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Design a user-profile parser that accepts nullable external fields and returns a validated domain object or a structured validation error. Do not use null-forgiving operators in the parsing path.

## Evidence to attach before publication
- Exact code SHA-256: `08563e38f0bc101df12df3a93d5046f867a7b31a0891e63db4f2a6c3ec24eb81`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Nullable reference types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types) — Nullable annotations, null-state analysis and compiler diagnostics.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Nullable compiler option and warning context.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
