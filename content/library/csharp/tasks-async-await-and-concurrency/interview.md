# Tasks, async/await and concurrency — C# interview

## Interview question
Does `await` create a new thread, and how should cancellation work?

## Short answer
No. `await` suspends the async method when the awaitable is incomplete and arranges continuation when it completes. Cancellation is cooperative: the token must be observed by the operation or passed to APIs that support it.

## Detailed answer
The task-based asynchronous pattern provides a composable representation of completion, result and failure. The compiler lowers async methods into state machines; awaiting an incomplete task returns control to the caller or synchronization context so other work can proceed. An I/O API can complete without dedicating a thread for the whole wait. CPU-bound work may use Task.Run or parallel APIs when that is appropriate, but blindly wrapping everything is not a substitute for async I/O. CancellationToken communicates a request, not forced termination, and must be passed down and handled at safe points.

## Follow-up questions
1. What happens when an awaited task faults?
2. Why is async void usually discouraged?
3. When is Task.Run appropriate?
4. How do bounded concurrency and cancellation interact?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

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

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Asynchronous programming with async and await](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming) — Task-based asynchronous pattern; asynchronous method flow and await.
- [Task asynchronous programming model](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model) — TAP model, responsiveness, task completion and cancellation concepts.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
