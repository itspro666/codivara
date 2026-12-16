# Python concurrency source review — V76

**Branch:** `review/python-concurrency-source-audit-v76`  
**Target records:** Python concurrency topic (Reference, Tutorial, Interview)  
**Review type:** AI-assisted author-side source check; not independent editorial approval  
**Publication decision:** KEEP ALL THREE RECORDS DRAFT / NOT_PUBLISHED

## Scope and method

Read the three current records in `content/library/python/concurrency-threads-processes-and-asyncio/` from `main`. Opened the corresponding Python 3.15 documentation pages and compared the claims below against the visible official source text. This review is limited to the listed claims; it does not certify every sentence, example, or all 15 tracks.

The documentation pages currently identify themselves as Python 3.15.3 documentation (crawled 2026-12-17). The records still label their source edition as a Python 3.15.2 snapshot accessed 2026-11-15. This is a source-version drift that must be reconciled by the editor; do not silently rewrite historical provenance.

## Claim-level findings

| Record / claim | Official source evidence | Finding |
|---|---|---|
| Reference: threads share a process memory space; useful for I/O-bound work | `threading` Introduction and GIL/performance sections: https://docs.python.org/3.15/library/threading.html | Supported. The source explicitly describes shared memory and I/O-bound use. |
| Reference: in ordinary GIL-enabled CPython, one thread executes Python code at a time; free-threaded builds can disable the GIL from 3.13 and are not default | Same `threading` page, lines 58–62 in the retrieved page | Supported with implementation qualification. Preserve “CPython” and “not default”; do not generalize to every Python implementation. |
| Reference: processes can bypass the GIL and use multiple processors | `multiprocessing` Introduction: https://docs.python.org/3.15/library/multiprocessing.html | Supported. The page describes subprocess-based execution and multi-processor use. |
| Reference: process arguments generally need to be serializable; start method matters | `multiprocessing` process example and start-method sections | Supported in substance. The page says process arguments usually need to be picklable and documents platform-dependent start methods. The record should avoid implying every possible process API has identical serialization rules. |
| Reference: asyncio uses cooperative scheduling; one Task runs at a time and another runs while it awaits a Future | `asyncio.Task` section: https://docs.python.org/3.15/library/asyncio-task.html | Supported directly. The official page explicitly defines cooperative scheduling and one-Task-at-a-time behavior. |
| Reference: a coroutine that blocks the event loop prevents other tasks from progressing | `asyncio.Task` section and `asyncio.to_thread` guidance on the same page | Supported. The documentation explains that blocking a coroutine blocks the event loop and that `to_thread` can move blocking I/O elsewhere. |
| Reference: threads, processes and asyncio are different models with distinct costs/failure modes | `threading`, `multiprocessing`, `asyncio`, and `concurrent.futures` pages | Broad synthesis, not a single directly stated rule. The individual mechanics are documented; the comparative cost/failure summary is authorial analysis and needs technical/editorial review. |
| Tutorial: bounded ThreadPoolExecutor sample and result ordering | `concurrent.futures` API: https://docs.python.org/3.15/library/concurrent.futures.html | API choice and bounded worker count are supported by the documented executor. The exact sample's output is plausible and is recorded as local evidence in the source file, but this review did not execute it. |
| Interview: choose model by workload; avoid blanket claims | The four pages above | Reasonable synthesis of the official descriptions; retain as an interview explanation, not a claim that any employer asks this question. |

## Important version and wording cautions

1. **Version drift:** the records claim the Python 3.15.2 documentation snapshot, while the current official pages identify as 3.15.3. Keep the historical snapshot statement as historical metadata only if it is supported by the original archived evidence; add a separate current-source check rather than changing the access date.
2. **CPython scope:** GIL statements must remain explicitly qualified to GIL-enabled CPython builds. Python implementations and free-threaded builds are not interchangeable.
3. **Process semantics:** process start methods differ by platform and release. The official page says `fork` stopped being the default on any platform in 3.14 and POSIX defaults changed; examples and tutorials should not hard-code an implicit default.
4. **Async semantics:** the official Task documentation supports cooperative scheduling. Avoid saying that every `await` necessarily yields to another task: awaiting an already-completed awaitable need not create a scheduling opportunity. State the rule in terms of suspension while awaiting an incomplete Future.
5. **Performance:** the current example squares four small integers. It demonstrates executor lifecycle/result collection, not a speedup. The current record already warns about this; retain that caveat.

## Per-record disposition

- `reference.md`: core concurrency model claims listed above have supporting official evidence. The comparative summary, engineering guidance and all remaining claims still need independent review. Source-version metadata needs reconciliation.
- `tutorial.md`: steps and failure cases align with the reviewed sources at a high level. Its sample output was not rerun in this review. Keep local execution evidence distinct from trusted-runner evidence.
- `interview.md`: the short and detailed answers are supported as a synthesis of official documentation. Human review is still required for clarity, completeness and version nuance.

## Evidence not produced by this review

- No code was executed; no stdout, stderr, exit code or code hash was generated.
- No independent human editorial approval or legal/licensing clearance was performed.
- No record status, database row, source-review status or publication state was changed.
- This does not satisfy the trusted-runner gate for code-bearing content.

## Next actions

1. Have an independent reviewer reconcile the 3.15.2 historical snapshot against the current 3.15.3 source pages.
2. Review every remaining claim and example in all three records, not just the claims sampled here.
3. Re-run the exact sample in the approved trusted runner for the pinned target runtime and record provenance/hash/output.
4. Keep all three records DRAFT / NOT_PUBLISHED until the applicable source, editorial and execution gates pass.
