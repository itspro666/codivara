# Practical lab: Concurrency: threads, processes and asyncio in Python

## Measurable learning outcome
Use a bounded executor and explain when a thread, process or coroutine is the appropriate unit of concurrency.

## Prerequisites
Functions, exceptions, iterables and basic operating-system process concepts.

## Build the example
```python
from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)
```

## Walkthrough
1. Run the example with a bounded thread pool and inspect the returned values.
2. Replace the executor with a process pool for a CPU-oriented workload and protect process entry points in an application module.
3. Describe which values must cross a process boundary and why serialization matters.
4. Sketch an async alternative using an awaitable I/O API rather than a blocking call.
5. Add a shutdown and failure test; record runtime build details before comparing performance.

## Observed output
```text
[1, 4, 9, 16]
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- In common GIL-enabled CPython builds, Python bytecode threads do not provide general CPU parallelism; optional free-threaded builds alter this but are not the default.
- Process-pool functions and arguments generally need to be serializable under the selected start method; code should be protected from unintended re-execution on import.
- A coroutine that blocks the event-loop thread prevents other tasks on that loop from progressing.

## Project exercise
Build a bounded document-processing pipeline and compare a thread pool, process pool and async I/O client using representative workloads. Record Python build, CPU, input size, warm-up, repetitions and memory; do not report a speedup without reproducible measurements.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Library Reference — threading](https://docs.python.org/3.15/library/threading.html) — Introduction; GIL and performance considerations; free-threaded builds.
- [Python Library Reference — multiprocessing](https://docs.python.org/3.15/library/multiprocessing.html) — Process pools; start methods; process communication.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop.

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
