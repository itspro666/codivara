# Interview preparation: Generators, coroutines and asynchronous I/O in Python

## Interview question
What is the difference between a generator, a coroutine and an asynchronous generator in Python?

## Interview-ready short answer
A generator yields values through an iterator protocol; a coroutine is an awaitable computation scheduled or awaited by an event loop; an asynchronous generator yields values through `async for` and can await between yields.

## Detailed technical answer
A generator function containing `yield` returns a generator iterator whose execution is suspended and resumed as the caller requests values. An `async def` coroutine function returns a coroutine object that must be awaited or scheduled. `await` yields control at an awaitable suspension point, allowing the event loop to run other ready tasks. An asynchronous generator combines `async def` with `yield` and is consumed asynchronously. These abstractions do not make blocking code non-blocking: CPU-heavy loops or synchronous I/O can stall an event loop. Production systems should use compatible asynchronous libraries, bound task concurrency, define timeouts, and ensure cancellation/cleanup paths are correct.

## Misconceptions and probing points
- Assuming `async def` means CPU work runs on another thread.
- Creating a coroutine and forgetting to await or schedule it.
- Calling blocking libraries directly inside an event-loop thread.
- Assuming generator objects are reusable collections.

## Follow-up questions
1. Why does calling an `async def` function not immediately run it to completion?
2. What happens if a coroutine performs blocking I/O on the event-loop thread?
3. When is a generator preferable to returning a list?
4. How do you ensure an async generator is cleaned up when a consumer exits early?

## Interviewer intent
Tests the candidate's ability to distinguish lazy iteration from asynchronous scheduling and identify event-loop starvation and lifecycle problems.

## Source basis
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — Coroutine function definitions; async for; async with.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop; asynchronous iteration.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
