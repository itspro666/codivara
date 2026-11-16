# Exceptions, resource disposal and using — C# interview

## Interview question
What guarantees does `using` provide, and what does it not guarantee?

## Short answer
`using` ensures `Dispose` is called when execution leaves the scope, including exceptional exit. It does not make the operation atomic, guarantee that Dispose cannot throw, or replace transaction rollback and error handling.

## Detailed answer
The compiler lowers a using statement/declaration to a try/finally-style disposal pattern for an IDisposable resource (with async disposal available for IAsyncDisposable). This gives deterministic release at the scope boundary. A transaction may still have committed earlier statements or require explicit rollback; a resource's Dispose can also fail. Catch exceptions at boundaries where the application can recover, translate errors with preserved causes, and avoid logging secrets or swallowing unexpected failures.

## Follow-up questions
1. How does using differ from a finalizer?
2. When would await using be appropriate?
3. Does Dispose guarantee transaction rollback?
4. What is the difference between `throw;` and `throw error;`?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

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

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Exception-handling statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements) — throw, try-catch, try-finally and exception filters.
- [using statement](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using) — using statement and deterministic IDisposable cleanup.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
