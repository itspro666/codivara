# Practical lab: Generators, coroutines and asynchronous I/O in Python

## Measurable learning outcome
Build and consume both synchronous and asynchronous generators, then explain how control is transferred at each yield/await.

## Prerequisites
Functions, iterables, `for` loops and basic exception handling.

## Build the example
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

## Walkthrough
1. Write a generator that yields fixed-size chunks from a list.
2. Iterate it and confirm that each chunk is produced only when requested.
3. Write an asynchronous generator that awaits a scheduling point before yielding each value.
4. Consume it with `async for` inside a coroutine.
5. Run the top-level coroutine with `asyncio.run` and explain what a blocking operation would do to the event loop.

## Observed output
```text
[[1, 2], [3, 4], [5]] 6
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A coroutine object that is never awaited or scheduled does not run as intended and may produce a runtime warning.
- A blocking call inside a coroutine can stall the event loop even though the function uses `async def`.
- Async generators and tasks may need explicit closure/cancellation handling when consumers stop early.

## Project exercise
Write an async producer that reads from a bounded queue and a consumer that stops after a defined number of records. Ensure task cancellation and queue shutdown do not leave pending tasks.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — Coroutine function definitions; async for; async with.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop; asynchronous iteration.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record's DRAFT status.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
