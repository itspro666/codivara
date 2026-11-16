# Practical lab: Delegates, events and lambda expressions

## Measurable outcome
Create a type-safe event subscription and manage its lifecycle explicitly.

## Prerequisites
Methods, method signatures, lambdas and object lifetime.

## Starting code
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

## Guided investigation
1. Declare a delegate-backed event on a publisher class.
2. Subscribe a named method and a lambda handler.
3. Raise the event only from the publisher type.
4. Remove subscriptions when the consumer is disposed or no longer interested.
5. Test repeated subscribe/unsubscribe and a throwing subscriber.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a download-progress publisher and a UI/controller subscriber. Ensure the subscriber detaches on disposal and add a test proving it receives no later notifications.

## Evidence to attach before publication
- Exact code SHA-256: `6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Delegates (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates) — Delegate types, compatible method signatures and invocation.
- [Introduction to events](https://learn.microsoft.com/en-us/dotnet/csharp/events-overview) — Event publishers, subscribers and event invocation.
- [Lambda expressions and anonymous functions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions) — Expression lambdas, statement lambdas and conversions.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
