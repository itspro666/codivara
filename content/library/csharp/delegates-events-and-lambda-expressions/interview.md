# Delegates, events and lambda expressions — C# interview

## Interview question
How do delegates, lambdas and events relate in C#?

## Short answer
A delegate defines a type-safe callable signature. A lambda creates an anonymous function that can be converted to a compatible delegate. An event exposes controlled subscription to delegate handlers so a publisher can notify interested subscribers.

## Detailed answer
Delegates represent method references with a known parameter and return signature and can be combined into multicast invocation lists. Lambdas provide concise function bodies and may capture variables from their lexical environment. An event wraps delegate subscription and removal while restricting invocation to the declaring type. Correct event design must consider unsubscription, subscriber exceptions, synchronization and the possibility that a publisher outlives its consumers.

## Follow-up questions
1. How does a delegate differ from an event?
2. What is a closure capture?
3. Why can event subscriptions create memory leaks?
4. What happens when a multicast delegate handler throws?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Delegates (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates) — Delegate types, compatible method signatures and invocation.
- [Introduction to events](https://learn.microsoft.com/en-us/dotnet/csharp/events-overview) — Event publishers, subscribers and event invocation.
- [Lambda expressions and anonymous functions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions) — Expression lambdas, statement lambdas and conversions.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
