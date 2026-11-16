# Tasks, async/await and concurrency

## Core contract
An async method is compiled into a state machine that coordinates an operation represented by Task/Task<T> or another awaitable. `await` yields control while an incomplete awaitable progresses; it does not imply that the operation runs on a dedicated thread. I/O-bound work should use asynchronous APIs; CPU-bound work may need explicit scheduling or parallelism. Cancellation is cooperative and only works when the operation observes and propagates the token.

## Worked example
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

The method returns a Task<int> and awaits a cancellable timer. The caller awaits the result and supplies a cancellation token. The delay is asynchronous; no claim is made that it uses a dedicated worker thread.

## Boundary and failure analysis
Cancellation requests do not forcibly terminate arbitrary code. A method must pass the token to cancellable dependencies and check it during long-running work. Blocking calls inside an async method still block the executing thread.

## Common misconceptions
- Using async/await around synchronous blocking I/O and assuming it became non-blocking.
- Using async void outside event handlers, making completion and exception observation difficult.
- Ignoring cancellation or failing to pass tokens to child operations.
- Creating unbounded concurrent tasks and exhausting downstream resources.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Asynchronous programming with async and await](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming) — Task-based asynchronous pattern; asynchronous method flow and await.
- [Task asynchronous programming model](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model) — TAP model, responsiveness, task completion and cancellation concepts.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
