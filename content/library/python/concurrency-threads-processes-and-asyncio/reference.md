# Concurrency: threads, processes and asyncio in Python

## Core concept
Concurrency is the structuring of work so tasks can make progress during overlapping periods; parallelism is simultaneous execution. Python offers several models with different costs and failure modes. Threads share one process address space and are useful for overlapping blocking I/O, but shared mutable state requires synchronization. Processes have separate address spaces and can use multiple CPU cores, at the cost of startup, serialization and inter-process communication. `asyncio` uses cooperative scheduling: one event-loop thread runs ready coroutines and switches at awaitable suspension points.

In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time, so threads are not generally the default way to parallelize CPU-bound pure-Python code. Since Python 3.13, optional free-threaded builds can disable the GIL; this is not the default build and extension compatibility and thread-safety still matter. Always record the interpreter implementation and build configuration before drawing performance conclusions.

Choose a model based on workload and library compatibility. Use locks/queues or immutable messages for shared thread state, process-safe APIs for process pools, and async-native libraries in an event loop. Bound concurrency, define cancellation and timeout behavior, and avoid blocking an event loop or holding locks across slow external operations.

## Example
```python
from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)
```

The thread pool submits independent calls and collects results in input order. This illustrates executor lifecycle and result handling; the function is too small to demonstrate a performance benefit. Real workload selection requires measurement and consideration of GIL/build mode, I/O behavior and synchronization.

## Observed output
```text
[1, 4, 9, 16]
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- In common GIL-enabled CPython builds, Python bytecode threads do not provide general CPU parallelism; optional free-threaded builds alter this but are not the default.
- Process-pool functions and arguments generally need to be serializable under the selected start method; code should be protected from unintended re-execution on import.
- A coroutine that blocks the event-loop thread prevents other tasks on that loop from progressing.

## Common misconceptions
- Using threads, processes and asyncio as if they had identical scheduling and memory semantics.
- Assuming threads automatically make shared data safe.
- Creating unbounded tasks or processes from untrusted input.
- Benchmarking an empty or unrealistic workload and generalizing the result.

## Engineering guidance
- Choose concurrency primitives after classifying the work as I/O-bound, CPU-bound or coordination-bound.
- Use bounded executors, queues and semaphores to constrain resource use.
- Make shared-state ownership explicit and synchronize compound operations.
- Test cancellation, shutdown, worker failure and partial completion.

## Sources reviewed
- [Python Library Reference — threading](https://docs.python.org/3.15/library/threading.html) — Introduction; GIL and performance considerations; free-threaded builds.
- [Python Library Reference — multiprocessing](https://docs.python.org/3.15/library/multiprocessing.html) — Process pools; start methods; process communication.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
