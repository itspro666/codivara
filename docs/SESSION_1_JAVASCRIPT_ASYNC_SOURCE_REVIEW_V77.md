# JavaScript promises, async functions and event loop — V77 source review

**Branch:** `review/javascript-async-source-audit-v77`  
**Target records:** JavaScript Promises, async functions and event loop (Reference, Tutorial, Interview)  
**Review type:** AI-assisted author-side claim/source review; not independent editorial approval  
**Publication decision:** KEEP ALL THREE RECORDS DRAFT / NOT_PUBLISHED

## Scope and method

Read the three current records from `main`:

- `content/library/javascript/promises-async-functions-and-event-loop/reference.md`
- `content/library/javascript/promises-async-functions-and-event-loop/tutorial.md`
- `content/library/javascript/promises-async-functions-and-event-loop/interview.md`

Compared the factual and instructional claims against the current ECMAScript 2026 specification, MDN JavaScript documentation, and versioned Node.js 22 documentation. This is a focused review of this topic only; it does not certify all JavaScript topics or all 15 language tracks.

The records identify ECMAScript 2026, Node.js 22 host examples, and source access date 2026-11-15. This review was performed 2026-12-17. The current normative source remains ECMA-262 2026 (17th edition, June 2026); MDN pages are living explanatory documentation. Node-specific checks used the Node.js 22 documentation, including the v22.23.0 ESM page and v22.23.5 timers page. Preserve the historical access date as historical metadata; add a separate current-source check rather than silently rewriting it.

## Claim-level findings

| Record / claim | Official source evidence | Finding |
|---|---|---|
| Reference: a Promise represents an eventual result of a deferred, possibly asynchronous computation and can be pending, fulfilled or rejected | ECMA-262 §27.2 Promise Objects: https://tc39.es/ecma262/2026/multipage/control-abstraction-objects.html | Supported. Keep the distinction between resolved and fulfilled: a promise can be resolved to adopt another still-pending promise. |
| Reference: `.then` reactions are scheduled as Promise Jobs; `await` suspends the current async function and later resumes it | ECMA-262 §§9.5, 27.2.1.8, 27.7.5.3; MDN async functions: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function | Supported. Do not imply that `await` blocks the whole JavaScript agent or creates a thread. |
| Reference: Promise callbacks are microtasks and run after the current synchronous stack | MDN Using promises and execution model: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises ; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model | Supported for the browser event-loop explanation. Qualification required: ECMA-262 specifies Promise Jobs and host enqueue hooks; host scheduling details are not one universal browser/Node queue model. |
| Reference: `Promise.all` fulfills with values in input order and rejects on the first rejection | ECMA-262 §27.2.4.1; MDN Using promises | Supported. It aggregates the input promises; it does not itself make CPU work parallel. |
| Reference: other input operations continue after `Promise.all` rejects | MDN Using promises, Composition section | Supported. Promise.all has no automatic cancellation protocol. |
| Reference: cancellation may use AbortController where supported | Node.js 22 Globals documentation: https://nodejs.org/download/release/v22.23.0/docs/api/globals.html | Supported with qualification. AbortController signals cancellation to APIs that consume the signal; it does not forcibly stop arbitrary promise work. |
| Reference: synchronous CPU-heavy work can block event-loop progress | MDN execution model, run-to-completion section; Node.js event-loop guide: https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick | Supported. State the host context; browser agents and Node.js have host-specific event-loop details. |
| Reference/Tutorial: sample order is synchronous statement, later promise reaction, then top-level await continuation | ECMA-262 Promise Jobs and Await; MDN Using promises | The asserted order is consistent with the specified Promise reaction and async continuation model. The sample has not been executed in this review. |
| Reference: Promise.all fulfillment values preserve input order even if completion order differs | ECMA-262 §27.2.4.1, PerformPromiseAll | Supported as a general API contract. The current example uses already-fulfilled promises, so it does not demonstrate out-of-order completion; add a delayed/reordered case in a future content edit if desired. |
| Tutorial: rejection handling, concurrency composition, cancellation and worker guidance | MDN Using promises; MDN async functions; Node.js 22 Globals | Broadly supported. Make cancellation cooperative and API-specific. A worker/worker-thread is a separate execution agent; `await` alone does not parallelize CPU-bound JavaScript. |
| Interview: `await` suspends the async function; synchronous CPU work remains on its current agent | ECMA-262 §27.7.5.3; MDN async functions and execution model | Supported. Qualify “parallel CPU execution” as requiring an additional execution agent/worker or host facility, not merely a Promise. |

## Important version, host and teaching cautions

1. **Node ESM requirement:** the sample uses `import` and top-level `await`. Node.js permits top-level await in ECMAScript modules; the execution instructions must identify an ESM context (for example, an `.mjs` file or a package configured with `"type": "module"`). Do not imply the snippet runs unchanged as a CommonJS script. Node 22 ESM documentation: https://nodejs.org/download/release/v22.23.0/docs/api/esm.html
2. **Promise Jobs versus microtasks:** use “Promise Job” when describing the ECMAScript specification. “Microtask” is useful for the browser/HTML event-loop explanation. Do not universalize browser task/microtask ordering to every host.
3. **Promise.all wording:** Promise.all does not launch arbitrary operations or parallelize synchronous computations. Calls such as `func1()` are evaluated before their returned promises are passed to Promise.all. Its fulfillment array is ordered by input position, not completion time.
4. **Cancellation:** AbortController only communicates an abort signal. The underlying API or user-defined operation must observe the signal and implement cancellation/cleanup. Promise settlement and cancellation are separate concerns.
5. **Sample coverage:** the existing sample verifies a promise reaction order and aggregation of two already-fulfilled values. It does not demonstrate delayed completion order, rejection, cancellation, concurrency limits, or CPU-bound blocking. The tutorial's proposed investigation/test matrix should include explicit assertions for the applicable cases before claiming those behaviors are demonstrated.
6. **Runtime pinning:** “Node.js 22” is a major-line label, not an exact runtime identity. Before execution evidence is recorded, pin the actual Node 22 patch version and execution mode. The report does not claim that Node code was run.
7. **Source dates:** the records state sources were accessed 2026-11-15. Preserve that historical statement. This review's 2026-12-17 source check is a separate review event and should not be backdated.

## Per-record disposition

- `reference.md`: the central Promise, async/await, Promise.all, rejection and blocking claims reviewed above are supported. Improve the host distinction between ECMAScript Promise Jobs, browser microtasks and Node.js event-loop behavior. The sample's Promise.all inputs do not demonstrate different completion order.
- `tutorial.md`: the learning sequence is directionally correct. Its generic boundary/failure matrix is not yet a concrete test specification; identify promise-specific cases such as empty input, already-settled input, rejection, delayed completion order, abort-aware operation and a concurrency limit. Do not claim these were executed.
- `interview.md`: the core answer is technically sound. Clarify that workers/other agents provide additional execution contexts and that host-specific timer/event-loop ordering must be named in follow-up answers.
- All three records carry the same declared sample hash `a40948a045fa5bc187315ab80c01dfdd6acbdd1458cfd6bfa5a584b290942c14`. The review did not modify the code or independently recompute that hash.

## Evidence not produced by this review

- No code was executed; no stdout, stderr, exit code, runtime attestation or new code hash was generated.
- No trusted-runner invocation or browser-engine test was performed.
- No independent human editorial/legal approval was performed.
- No record, database row, source-review status or publication state was changed.
- This report does not satisfy the trusted-runner or publication gate for code-bearing content.

## Next actions

1. An independent reviewer should check every remaining sentence and source location in all three records, including the host-specific wording and Node ESM execution mode.
2. Reconcile the historical 2026-11-15 source access metadata with this separate 2026-12-17 review without rewriting historical provenance.
3. If the sample or test matrix is edited, recalculate the exact code hash and review all three copies for consistency.
4. Execute the exact approved sample in the trusted runner using a pinned Node.js 22 patch version and ESM mode; capture runner identity, command, runtime, stdout, stderr, exit code and code/output hashes.
5. Keep all three records DRAFT / NOT_PUBLISHED until source, independent editorial and applicable trusted-execution gates pass.
