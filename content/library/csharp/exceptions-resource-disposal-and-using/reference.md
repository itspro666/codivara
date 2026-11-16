# Exceptions, resource disposal and using

## Core contract
Exceptions represent exceptional control flow; handlers should recover only when the current layer can take a meaningful action. `finally` runs during normal or exceptional exit from the try construct. `using` translates resource lifetime into a disposal scope and calls `Dispose` when control leaves it, including when an exception is thrown. Garbage collection reclaims managed memory but does not provide timely release of file handles, sockets or other external resources.

## Worked example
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

The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope. `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures. A real file or stream operation should handle only exceptions for which the current layer has a recovery action, and should preserve the original stack when rethrowing with `throw;`.

## Boundary and failure analysis
Disposal is deterministic when control exits the using scope, but it does not make a multi-step operation transactional. Cleanup can itself fail. Catching an exception and returning a default value can conceal a failed operation; catching and using `throw error;` resets stack-trace context compared with `throw;`.

## Common misconceptions
- Relying on finalization or garbage collection to promptly close external resources.
- Catching Exception broadly and hiding failures without a recovery policy.
- Confusing deterministic disposal with transaction atomicity.
- Throwing the caught exception variable instead of using `throw;` when rethrowing the same exception.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Exception-handling statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements) — throw, try-catch, try-finally and exception filters.
- [using statement](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using) — using statement and deterministic IDisposable cleanup.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
