# Practical lab: Exceptions, resource disposal and using

## Measurable outcome
Implement structured cleanup and an exception boundary that preserves useful failure information.

## Prerequisites
Methods, scopes, interfaces and basic exception types.

## Starting code
```csharp
using var reader = new StringReader("alpha\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}
```

## Guided investigation
1. Identify which objects own external resources and implement IDisposable where appropriate.
2. Wrap resource usage in a using declaration or statement.
3. Introduce an exception path and verify disposal still occurs.
4. Catch only an exception the current layer can handle; preserve inner causes when translating errors.
5. Explain why disposal is separate from transaction rollback.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Write a file-import service that opens a stream, parses rows and reports malformed input. Ensure the stream is disposed on success and failure, and do not silently convert I/O failures into empty data.

## Evidence to attach before publication
- Exact code SHA-256: `440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Exception-handling statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements) — throw, try-catch, try-finally and exception filters.
- [using statement](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using) — using statement and deterministic IDisposable cleanup.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
