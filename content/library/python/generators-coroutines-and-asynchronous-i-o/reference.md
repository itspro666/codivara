# Generators, coroutines and asynchronous I/O in Python

## Core concept
Calling a generator function returns a generator iterator; its body begins when the iterator is advanced and pauses at each `yield`, retaining its local state. A generator is useful for incremental production of values and can keep memory use bounded. A coroutine function declared with `async def` returns a coroutine object. The coroutine runs when scheduled or awaited by an event loop; calling it alone does not execute its body to completion.

`await` suspends the current coroutine while an awaitable is pending and gives the event loop an opportunity to run other ready work. This is cooperative concurrency: a coroutine that performs long CPU-bound work without awaiting can block the loop. Asynchronous generators combine `async def` and `yield`, and are consumed with `async for`. They are useful when each next item requires asynchronous work, such as waiting for an I/O operation.

Asynchronous I/O is not the same as parallel CPU execution. It works best when the libraries involved expose non-blocking awaitable operations. Calling blocking file, network or CPU code directly inside a coroutine can stall all tasks on that event loop. Use timeouts, cancellation-aware cleanup and bounded concurrency in production code.

## Example
```python
import asyncio


def batches(values: list[int], size: int):
    for start in range(0, len(values), size):
        yield values[start : start + size]


async def async_values(values: list[int]):
    for value in values:
        await asyncio.sleep(0)
        yield value


async def main() -> None:
    chunks = list(batches([1, 2, 3, 4, 5], 2))
    total = 0
    async for value in async_values([1, 2, 3]):
        total += value
    print(chunks, total)


asyncio.run(main())
```

`batches` is a synchronous generator. `async_values` is an asynchronous generator: each iteration awaits a cooperative scheduling point before yielding. `asyncio.run` creates and manages the event loop for this top-level program.

## Observed output
```text
[[1, 2], [3, 4], [5]] 6
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A coroutine object that is never awaited or scheduled does not run as intended and may produce a runtime warning.
- A blocking call inside a coroutine can stall the event loop even though the function uses `async def`.
- Async generators and tasks may need explicit closure/cancellation handling when consumers stop early.

## Common misconceptions
- Assuming `async def` means CPU work runs on another thread.
- Creating a coroutine and forgetting to await or schedule it.
- Calling blocking libraries directly inside an event-loop thread.
- Assuming generator objects are reusable collections.

## Engineering guidance
- Use native async libraries all the way through an asynchronous call chain.
- Bound concurrent tasks and apply timeouts to external operations.
- Propagate cancellation and use `try/finally` or async context managers for cleanup.
- Use generators for incremental values and coroutines for asynchronous operations; explain which one each function returns.

## Sources reviewed
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — Coroutine function definitions; async for; async with.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop; asynchronous iteration.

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
