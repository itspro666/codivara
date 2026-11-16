# Garbage collection, spans and memory — C# interview

## Interview question
How do garbage collection and Span<T> solve different memory-management problems?

## Short answer
The GC automatically reclaims unreachable managed objects. Span<T> is a non-owning view over contiguous memory with lifetime restrictions; it can avoid copies but does not own or extend the underlying memory lifetime.

## Detailed answer
Garbage collection traces managed references from roots and reclaims unreachable heap objects at runtime-controlled times. It does not replace Dispose for operating-system or native resources. Span<T> describes a range of contiguous memory and enables safe slicing and indexing without copying the buffer. Its ref-struct restrictions prevent many lifetime escapes, but the caller must still ensure the underlying storage remains valid. Memory<T> is a different abstraction that can be stored and used across asynchronous boundaries. Performance benefits must be measured on the actual workload.

## Follow-up questions
1. What are GC roots and generations?
2. Why is finalization not a substitute for Dispose?
3. Why can't Span<T> be stored in a normal class field?
4. When is Memory<T> more appropriate than Span<T>?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Managed heap, roots, generations, collection triggers and unmanaged resources.
- [Memory-related and span types](https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans) — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
