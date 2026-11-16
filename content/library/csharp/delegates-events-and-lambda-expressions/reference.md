# Delegates, events and lambda expressions

## Core contract
A delegate is a type-safe reference to one or more compatible methods. A lambda expression can create an anonymous function that converts to a compatible delegate (or expression tree in supported contexts). Events provide a publisher-controlled subscription mechanism built on delegates: consumers can subscribe and unsubscribe, while only the declaring type can raise a field-like event. Subscriptions create references and can keep subscribers alive if they are not removed.

## Worked example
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

The lambda is stored as a compatible event handler, then explicitly removed after use. The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.

## Boundary and failure analysis
An event does not automatically manage subscription lifetime. Long-lived publishers can retain short-lived subscribers; unsubscribe or use a lifecycle-safe subscription pattern. Multicast delegate invocation stops if a handler throws unless the publisher isolates handlers deliberately.

## Common misconceptions
- Forgetting to unsubscribe from a long-lived publisher.
- Assuming an event is a queue or guarantees asynchronous delivery.
- Ignoring exceptions thrown by one subscriber in a multicast invocation list.
- Capturing mutable outer variables in a lambda without understanding the captured variable lifetime.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Delegates (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates) — Delegate types, compatible method signatures and invocation.
- [Introduction to events](https://learn.microsoft.com/en-us/dotnet/csharp/events-overview) — Event publishers, subscribers and event invocation.
- [Lambda expressions and anonymous functions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions) — Expression lambdas, statement lambdas and conversions.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
