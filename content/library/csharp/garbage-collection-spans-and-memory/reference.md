# Garbage collection, spans and memory

## Core contract
The .NET garbage collector reclaims managed objects that are no longer reachable from roots; collection timing is runtime-controlled and should not be used as a resource-release schedule. `Span<T>` and `ReadOnlySpan<T>` represent contiguous memory regions without copying the underlying data, and span types have ref-safety restrictions so a view cannot outlive the memory it references. `Memory<T>` can represent memory across asynchronous boundaries where a span cannot be stored in a normal heap object.

## Worked example
```csharp
Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);
```

The span provides a bounded view over stack-allocated integers. Updating an element changes the underlying storage; no new array is created by the span assignment itself.

## Boundary and failure analysis
A Span<T> is a ref struct and cannot be boxed or stored in ordinary heap fields or across async suspension points. A span's validity depends on the lifetime of the referenced storage. `stackalloc` size must be bounded to avoid exhausting the stack.

## Common misconceptions
- Assuming the garbage collector promptly releases file handles or native resources.
- Returning or storing a span whose underlying storage lifetime has ended.
- Allocating an unbounded or very large buffer with stackalloc.
- Assuming Span<T> always improves performance without measurement.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Managed heap, roots, generations, collection triggers and unmanaged resources.
- [Memory-related and span types](https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans) — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
