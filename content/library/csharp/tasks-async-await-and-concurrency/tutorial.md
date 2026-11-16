# Practical lab: Tasks, async/await and concurrency

## Measurable outcome
Write a task-based asynchronous method that returns a typed result and cooperates with cancellation.

## Prerequisites
Methods, exceptions, Task and basic resource lifecycle.

## Starting code
```csharp
static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);
```

## Guided investigation
1. Implement a method returning Task<T> and await a naturally asynchronous operation.
2. Pass a CancellationToken through every supported dependency.
3. Await the method and observe the result and exceptions.
4. Test normal completion, cancellation before start and cancellation during the wait.
5. Compare an I/O-bound example with CPU-bound work and select the correct concurrency tool.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a bounded fan-out fetch coordinator with a maximum concurrency limit, per-request cancellation and aggregate error handling. Ensure cancellation is propagated and all started tasks are observed.

## Evidence to attach before publication
- Exact code SHA-256: `05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Asynchronous programming with async and await](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming) — Task-based asynchronous pattern; asynchronous method flow and await.
- [Task asynchronous programming model](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model) — TAP model, responsiveness, task completion and cancellation concepts.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
