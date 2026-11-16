# Interview preparation: Concurrency: threads, processes and asyncio in Python

## Interview question
When would you choose threads, processes or asyncio in Python, and how does the CPython GIL affect that choice?

## Interview-ready short answer
Threads share memory and suit blocking I/O; processes isolate memory and can parallelize CPU work; asyncio multiplexes cooperative coroutines on an event loop. Common GIL-enabled CPython builds limit Python-bytecode thread parallelism, while optional free-threaded builds change that assumption.

## Detailed technical answer
The concurrency model should follow the workload and its libraries. Threads can overlap blocking I/O and share objects directly, so synchronization is required for shared mutable state. Processes have independent address spaces and may use multiple cores, but values must cross a process boundary and worker lifecycle/serialization costs matter. `asyncio` schedules coroutines cooperatively; every task must reach an awaitable suspension point for other tasks to run. Blocking work on the event-loop thread stalls the loop. In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time; optional free-threaded builds have existed since Python 3.13 but are not the default and require attention to extension compatibility and thread safety. Benchmarks must record the exact interpreter build and workload. In all models, bound concurrency and test failures, cancellation and shutdown.

## Misconceptions and probing points
- Using threads, processes and asyncio as if they had identical scheduling and memory semantics.
- Assuming threads automatically make shared data safe.
- Creating unbounded tasks or processes from untrusted input.
- Benchmarking an empty or unrealistic workload and generalizing the result.

## Follow-up questions
1. Why can a thread pool improve I/O throughput without speeding up CPU-bound Python loops?
2. What data must be serialized for a process pool?
3. What happens if a blocking function runs inside an asyncio event-loop callback?
4. Which assumptions change in a free-threaded CPython build?

## Interviewer intent
Tests the candidate's ability to select a concurrency model from workload constraints instead of relying on blanket claims about threads, cores or async code.

## Source basis
- [Python Library Reference — threading](https://docs.python.org/3.15/library/threading.html) — Introduction; GIL and performance considerations; free-threaded builds.
- [Python Library Reference — multiprocessing](https://docs.python.org/3.15/library/multiprocessing.html) — Process pools; start methods; process communication.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
