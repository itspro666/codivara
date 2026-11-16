# Practical lab: Garbage collection, spans and memory

## Measurable outcome
Use a bounded memory view safely and explain its lifetime and allocation trade-offs.

## Prerequisites
Arrays, value/reference types, method scope and basic runtime memory concepts.

## Starting code
```csharp
Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);
```

## Guided investigation
1. Create a small stack-allocated span inside a method.
2. Slice the span and verify that the slice refers to the same underlying region.
3. Attempt to design an API that returns or stores the view and identify ref-safety restrictions.
4. Compare the span approach with an allocated array using a benchmark only after correctness tests pass.
5. Explain why unmanaged resources still require explicit disposal.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a bounded parser over ReadOnlySpan<char> that returns a parsed value or failure without allocating intermediate substrings. Test empty input, maximum accepted length and malformed delimiters.

## Evidence to attach before publication
- Exact code SHA-256: `340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Managed heap, roots, generations, collection triggers and unmanaged resources.
- [Memory-related and span types](https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans) — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
