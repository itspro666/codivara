# V75 — Claim-to-source review completion summary

**Author-side claim-to-source mapping: complete for all 180 reference topics across 15 tracks.**

- Topics reviewed: 180/180
- Central factual claim statements mapped: 867
- Topic-specific source entries: 524
- Unique source URLs: 434
- Claims mapped by a specific section-term match: 753
- Claims linked to the complete topic source set where exact single-section matching was ambiguous: 114

## Evidence status

- PRIOR_BATCH_BODY_OPENED: 59
- MAPPED_NOT_BODY_VERIFIED: 417
- PARTIAL_BODY_READ_ACCESS_WARNING: 3
- EXACT_URL_BODY_OPENED: 39
- SEARCH_RESULT_CONTENT_VERIFIED: 1
- PAGE_BODY_CACHED_VERSION_MISMATCH: 1
- OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED: 4

## Source issues corrected or reconciled

- Added exact official `swiftlang/swift-book` source-file links for the 12 Swift topics after the DocC renderer failed. The source repository identifies TSPL 6.4 while local specimens used Swift 6.2.1; links are mapped, but not all source bodies are claimed as read.
- Replaced outdated Bundler guide URLs and Gemfile manpage links with current RubyGems Guides destinations. The Gemfile guide and Ruby 3.3 standard-library/GC::Profiler pages were readable; other Bundler guide links returned reader cache misses and remain link-mapped only.
- Replaced invalid Ruby Minitest and Profiler URLs with the Ruby 3.3 standard-library index and `GC::Profiler` page.
- Replaced Go `pkg.go.dev` defaults that resolved to Go 1.26.5 with current Go project source pages for context, sync, atomics and net. The official Go 1.27.4 release appears in search evidence, but the reader cache returned 1.26.5 for download/release-history pages and the old Go 1.27 release-notes URL still says draft; this source-cache conflict is explicitly flagged.
- Replaced the generic PHP error-handling source with official Errors, Exceptions and Throwable pages; these three pages were readable.
- Preserved C17 ballot-draft and C++ living-working-draft caveats; neither is represented as the published ISO standard.
- Recorded Kotlin 2.x official-docs versus Kotlin 1.9.0 local smoke-test mismatch and the 1.9-rfc+0.1 specification caveat.
- Recorded Python 3.15 documentation versus CPython 3.13.5 local test mismatch, TypeScript 6.0 living-doc version caveat, and Microsoft Learn partial-access warning.
- Kept MySQL-specific behavior explicitly scoped to MySQL 8.4.

## Scope boundary and manual review

- This is a claim-to-source mapping review of the 180 `reference.md` records only. It does not claim claim-level review of the separate tutorial and interview records.
- `MAPPED_NOT_BODY_VERIFIED` entries are mapped to an exact source URL and topic section but were not represented as page-body verified.
- `TOPIC_SOURCE_BUNDLE_FALLBACK` claims are linked to the complete curated source set for their topic; a single-source clause match was not asserted.
- This is not independent editorial or legal approval.
- All 540 learning records remain `DRAFT` and `NOT_PUBLISHED` pending the user’s manual review.


## Incremental source-body verification — 2026-11-19

A focused follow-up pass opened and inspected the current Python 3.15.2 documentation bodies for **10 of the 417** entries previously marked `MAPPED_NOT_BODY_VERIFIED` (10 source entries across 7 unique URLs). This is page-body access evidence, not independent editorial approval or a claim that every mapped factual statement is fully supported. Remaining entries: **407**.

| Source entry | Section inspected | Result / scope note |
|---|---|---|
| `python-getting-started-and-execution-S2` | Tutorial §2.1, Invoking the Interpreter | Body opened. Supports interpreter invocation, interactive/script execution and command options; execution-frame semantics remain primarily supported by the already-opened Execution Model source. |
| `python-names-objects-and-built-in-types-S2` | Built-in Types: truth testing, comparisons, sequences | Body opened. Supports built-in behavior, comparison/identity, truth testing and mutability; it is not the primary source for names being bound to objects. |
| `python-expressions-operators-and-control-flow-S1` | Expressions: comparisons and Boolean operations | Body opened. Confirms chained comparisons and short-circuit/value-returning `and`/`or`. The readability recommendation about adding parentheses is editorial guidance and needs an appropriate style-guide source, not just the language reference. |
| `python-expressions-operators-and-control-flow-S2` | Compound statements: `if`, `while`, `for` | Body opened; control-flow section present. |
| `python-functions-scope-and-closures-S1` | Compound statements §8.7, Function definitions | Body opened. Confirms defining a function binds a function object and does not execute its body until called. Scope/closure claims also rely on the separate Execution Model source. |
| `python-collections-comprehensions-and-iterators-S1` | Tutorial: Data Structures | Body opened. **Section-label drift found:** catalogue lists §5.5 Sets / §5.6 Dictionaries, while the currently served Python 3.15.2 tutorial uses §5.4 Sets / §5.5 Dictionaries. The mapping needs its section labels corrected. |
| `python-collections-comprehensions-and-iterators-S2` | Expressions: displays/comprehensions | Body opened; confirm exact list-comprehension and generator-expression anchors during the detailed claim pass. |
| `python-collections-comprehensions-and-iterators-S3` | Built-in Types: sequence types | Body opened; supports sequence behavior. |
| `python-modules-packages-and-import-system-S1` | The import system | Body opened. Confirms import search, module creation/loading and name binding behavior. |
| `python-modules-packages-and-import-system-S2` | Tutorial: Modules | Body opened. Confirms modules as files containing definitions/statements and their use through imports. |

Additional observation: the requested `/library/stdtypes.html` page currently redirects to the canonical `/builtins/stdtypes.html`. The original URL remains reachable, but future source metadata should prefer and record the canonical destination.

**Important:** This pass does not complete the 417-entry gate. Continue with actual page bodies and claim-by-claim support checks. Correct the Data Structures section-label drift and add an authoritative style source for the parentheses/readability recommendation before considering those specific mappings resolved. No learning content was published.


### Additional source-body verification batch 2 — 2026-11-19

Inspected the following 10 mapped source entries (Python track), all of which previously carried MAPPED_NOT_BODY_VERIFIED:

| Source entry | URL | Body-level observations |
|---|---|---|
| python-classes-data-model-and-object-protocols-S2 | https://docs.python.org/3.15/tutorial/classes.html | Python 3.15.2 Classes tutorial body opened. Covers class objects, instances, inheritance and examples; combine with Data Model source for detailed object protocol claims. |
| python-exceptions-context-managers-and-resource-handling-S1 | https://docs.python.org/3.15/reference/compound_stmts.html | Compound-statements body opened; confirms try and with syntax/semantics and the referenced compound statement sections. |
| python-exceptions-context-managers-and-resource-handling-S2 | https://docs.python.org/3.15/library/exceptions.html | Body opened; current canonical destination is /3.15/library/exceptions.html resolving to the built-in exceptions section. Relevant hierarchy and exception behavior sections are present. |
| python-exceptions-context-managers-and-resource-handling-S3 | https://docs.python.org/3.15/library/contextlib.html | Body opened; documents context-manager utilities including AbstractContextManager, contextmanager and cleanup patterns. |
| python-generators-coroutines-and-asynchronous-i-o-S1 | https://docs.python.org/3.15/reference/expressions.html | Previously opened in Batch 1; exact generator/yield expressions sections were located. This entry's page-body state is now verified, but detailed claims still require anchor-to-claim reconciliation. |
| python-generators-coroutines-and-asynchronous-i-o-S2 | https://docs.python.org/3.15/reference/compound_stmts.html | Previously opened in Batch 1/2; async function/compound statement sections are present. |
| python-generators-coroutines-and-asynchronous-i-o-S3 | https://docs.python.org/3.15/library/asyncio.html | Body opened; current asyncio library reference provides coroutine/task/event-loop APIs and examples. |
| python-typing-descriptors-and-metaprogramming-S2 | https://docs.python.org/3.15/library/typing.html | Body opened; states annotations/type hints are not enforced by the Python runtime. |
| python-concurrency-threads-processes-and-asyncio-S1 | https://docs.python.org/3.15/library/threading.html | Body opened; documents threads, Thread objects, synchronization and the current implementation/version caveats. |
| python-concurrency-threads-processes-and-asyncio-S2 | https://docs.python.org/3.15/library/multiprocessing.html | Body opened; documents subprocess-style process parallelism and start-method behavior. Keep Python-version/platform differences explicit; Python 3.15 documentation describes platform-specific defaults and GIL caveats. |

### Additional source-body verification batch 3 — 2026-11-19

Inspected 10 more mapped source entries (Python/JavaScript), all previously marked MAPPED_NOT_BODY_VERIFIED:

| Source entry | URL | Body-level observations |
|---|---|---|
| python-concurrency-threads-processes-and-asyncio-S3 | https://docs.python.org/3.15/library/asyncio.html | Same asyncio page body opened in Batch 2; this is a distinct mapped source entry but not a distinct page fetch. |
| python-packaging-testing-profiling-and-performance-S1 | https://packaging.python.org/en/latest/ | Python Packaging User Guide body opened; covers packaging workflow, projects, distribution/build and installation guidance. Versioned page content may evolve; retain page/version date when reviewing exact claims. |
| python-packaging-testing-profiling-and-performance-S2 | https://docs.python.org/3.15/library/unittest.html | Python 3.15.2 unittest reference body opened; documents fixtures, test cases, suites, runners and assertions. |
| python-packaging-testing-profiling-and-performance-S3 | https://docs.python.org/3.15/library/profiling.tracing.html | Body opened; Python 3.15 tracing profiler reference is present. Verify availability/version scope before using it as a general older-Python claim. |
| python-packaging-testing-profiling-and-performance-S4 | https://docs.python.org/3.15/library/profiling.sampling.html | Body opened; Python 3.15 sampling profiler reference is present. This feature is version-specific; keep version scope explicit. |
| javascript-ecmascript-overview-and-execution-contexts-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview | MDN body was already opened in the preceding audit pass; confirms JavaScript language overview and execution/runtime context. |
| javascript-values-types-coercion-and-equality-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types | MDN grammar/types page was opened in the preceding pass; supports variable declarations, value types, scopes and coercion concepts. |
| javascript-values-types-coercion-and-equality-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness | MDN equality page opened; documents equality comparisons and sameness (===, ==, Object.is) distinctions. |
| javascript-bindings-scope-and-control-flow-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types | Same grammar/types page already opened in the preceding pass; relevant to declarations, scope and binding. |
| javascript-bindings-scope-and-control-flow-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements | MDN statements/declarations page opened and its content updated 2026-11-17; distinguishes statements/declarations and describes block-scoped bindings. |

**Node.js ESM mapping note (next batch):** the next entry javascript-modules-and-module-resolution-S2 points to https://nodejs.org/docs/latest-v22.x/api/esm.html, which the page reader could not access. An official, version-pinned Node.js v22.23.0 ESM documentation page was found at https://nodejs.org/download/release/v22.23.0/docs/api/esm.html. Verify that permalink and update the source mapping to the pinned release if it accurately matches the intended Node.js version; do not silently treat the inaccessible alias as verified.

**Cumulative incremental status:** 30 of 417 source entries previously marked MAPPED_NOT_BODY_VERIFIED now have a page-body inspection recorded (including distinct source entries that share a URL); **387 entries remain**. This is page-body retrieval/section inspection, not completed independent claim-level fact-checking. Exact claim support, mismatched anchors, version scope and legal/editorial approvals remain separate gates. All educational records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 4 — 2026-11-19

Inspected 10 additional mapped JavaScript source entries that previously had MAPPED_NOT_BODY_VERIFIED evidence:

| Source entry | URL | Body-level observations |
|---|---|---|
| javascript-functions-closures-and-lexical-this-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions | MDN functions body opened; verifies function declaration/call behavior, parameter syntax and function scopes. |
| javascript-functions-closures-and-lexical-this-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures | MDN closures body opened; explicitly describes closures associating a lexical environment with a function and shared lexical environments. |
| javascript-functions-closures-and-lexical-this-S3 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this | MDN this reference opened; confirms regular-function this depends on invocation/call-site binding, while arrow functions have lexical behavior. |
| javascript-objects-prototypes-and-classes-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects | MDN object guide body opened; relevant object property creation/access and prototype examples were located. |
| javascript-objects-prototypes-and-classes-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes | MDN class guide body opened; class declarations, constructors, instance fields/methods and inheritance examples are present. |
| javascript-objects-prototypes-and-classes-S3 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain | MDN prototype guide body opened; explicitly explains property lookup through an object and its prototype chain, shadowing and inheritance. |
| javascript-arrays-maps-sets-and-built-in-collections-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections | MDN keyed collections body opened; documents Map insertion-order iteration, arbitrary key types and Map/Object distinctions. |
| javascript-arrays-maps-sets-and-built-in-collections-S3 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays | MDN typed arrays body opened; ArrayBuffer-backed typed-array views and byte-oriented data examples are present. |
| javascript-modules-and-module-resolution-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules | MDN modules body opened; covers static import/export, dynamic import, module scope and module graph. |
| javascript-modules-and-module-resolution-S2 | https://nodejs.org/download/release/v22.23.0/docs/api/esm.html | Original floating URL https://nodejs.org/docs/latest-v22.x/api/esm.html was inaccessible to the page reader. An official version-pinned Node.js v22.23.0 page was opened instead; its body confirms ESM enabling markers, import specifiers, mandatory file extensions and the ESM_RESOLVE algorithm. The source mapping, source catalogue and topic reference were updated to the pinned release permalink. |

**Source-map corrections made in this session:**
- Python collection tutorial section headings corrected to current Python 3.15.2: §5.4 Sets, §5.5 Dictionaries and §5.6 Looping Techniques. The canonical Built-in Types destination was normalized to /builtins/stdtypes.html. Updated the topic reference and source catalogue.
- JavaScript Node ESM source changed from the floating latest-v22.x URL to the auditable Node.js v22.23.0 release permalink. Updated JavaScript track source mapping, source catalogue and topic reference.
- A separate readability recommendation on Python parentheses still needs a style-guide source; the Python language reference alone is not evidence for that editorial recommendation.

**Cumulative incremental status:** 40 of 417 mapped-but-not-body-verified source entries now have body inspection evidence recorded; **377 remain**. This is source-entry page-body/section inspection, not final claim-by-claim independent factual review, and not independent editorial or legal approval. All educational records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 5 — 2026-11-20

Inspected 10 additional mapped JavaScript source entries that had previously been labelled `MAPPED_NOT_BODY_VERIFIED`. The pages below were opened and the cited sections were located in the live MDN body. This records page-body/section evidence only; it is not a separate independent claim-by-claim editorial approval.

| Source entry | URL | Body-level observations |
|---|---|---|
| javascript-promises-async-functions-and-event-loop-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises | The promises guide body was opened. The chaining examples show values and returned promises flowing between successive `.then()` handlers; returning a promise lets the next handler wait for its settlement. The guide also documents chain-level `.catch()` error handling and explains floating promises/race conditions. |
| javascript-promises-async-functions-and-event-loop-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview | The language overview's Asynchronous programming section was located. It describes JavaScript's single-threaded execution/concurrency model and the event loop's task queue/polling role. This source entry reuses a URL already inspected in an earlier batch. |
| javascript-iterators-generators-and-metaprogramming-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators | The iterators section was opened. It defines an iterator as an object implementing the Iterator protocol with a `next()` method returning an object containing `value` and `done`; the guide also covers iterables and generator functions. |
| javascript-iterators-generators-and-metaprogramming-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays | The typed-arrays guide body was opened. It documents ArrayBuffer-backed typed-array views, shared buffers with different element formats, and byte-oriented data access. Keep claims about shared-memory/concurrency scoped to the distinct SharedArrayBuffer semantics described by the page. |
| javascript-errors-debugging-and-memory-behavior-S1 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling | The Control flow and error handling body was opened. The `try...catch` section explains exception transfer into `catch`; the `finally` section says it executes after the try/catch blocks and before following statements, including when an exception is thrown. |
| javascript-errors-debugging-and-memory-behavior-S2 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management | The Memory management body was opened. It covers references, reachability, garbage-collection concepts and cycles; it notes modern JavaScript engines use mark-and-sweep and that developers cannot generally trigger GC through core JavaScript. Retain implementation/runtime scope for engine-specific claims. |
| javascript-errors-debugging-and-memory-behavior-S3 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap | The WeakMap reference body was opened. It states keys must be garbage-collectable objects or non-registered symbols, keys are weakly held, and the collection is not enumerable so key liveness cannot be observed through iteration. |
| javascript-browser-apis-and-dom-host-environment-S1 | https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector | The querySelector reference body was opened. It returns the first matching Element or `null`; an invalid CSS selector causes a `SyntaxError` DOMException. The page distinguishes it from `querySelectorAll()`, which returns all matches. |
| javascript-browser-apis-and-dom-host-environment-S2 | https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener | The addEventListener reference body was opened. It registers a function or `handleEvent()` object on an EventTarget; the options examples document `capture`, `once` and `passive`, and the prose describes capture/target/bubbling event phases. |
| javascript-browser-apis-and-dom-host-environment-S3 | https://developer.mozilla.org/en-US/docs/Web/API/AbortController | The AbortController reference body was opened. It describes a controller used to abort one or more web requests, its `signal` property, and `abort()` stopping fetch requests, response-body consumption and streams. |

**Cumulative incremental status:** 50 of 417 mapped-but-not-body-verified source entries now have body inspection evidence in the incremental review log; **367 entries remain**. One entry in this batch reused the JavaScript language-overview URL from an earlier batch, so the batch represents 10 source-entry checks, not 10 newly unique URLs. This is still not final claim-by-claim independent factual review, technical approval of all claims, independent editorial review or legal/licensing clearance. All educational records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 6 — 2026-11-20

Inspected 10 further mapped source entries (JavaScript/Node.js and Java) that were still recorded as `MAPPED_NOT_BODY_VERIFIED`. The current served page bodies and the cited sections were opened. This is source-page/section evidence only; it is not a final independent claim-by-claim editorial approval.

| Source entry | URL | Body-level observations |
|---|---|---|
| javascript-node-js-apis-and-runtime-host-environment-S1 | https://nodejs.org/docs/latest-v22.x/api/fs.html | The current Node.js v22 documentation reader served version 22.23.5. The File System page's Promises API section states that `fs/promises` methods return promises and use the underlying Node.js threadpool; it also cautions that these operations are not synchronized/thread-safe. The requested file-system and promise-based APIs are present. |
| javascript-node-js-apis-and-runtime-host-environment-S2 | https://nodejs.org/docs/latest-v22.x/api/events.html | The current Node.js v22 page served version 22.23.5. The Events guide documents `EventEmitter`, `on`/`once`, synchronous listener invocation in registration order, and error-event handling. The requested event dispatch and once-based behavior are present. |
| javascript-node-js-apis-and-runtime-host-environment-S3 | https://nodejs.org/docs/latest-v22.x/api/process.html | The current Node.js v22 page served version 22.23.5. The Process page documents `process.argv`, process environment/runtime state and lifecycle events; `beforeExit` is emitted when the event loop empties and no further work is scheduled, while explicit termination does not emit it. |
| java-primitive-types-references-and-operators-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html | JLS Chapter 4 body opened. §§4.1–4.3 distinguish primitive and reference types/values; §4.2 lists the primitive types and their value representations; §4.12 defines variables as typed storage locations and covers primitive/reference variable behavior. |
| java-primitive-types-references-and-operators-S2 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html | JLS Chapter 5 body opened. §5.1 enumerates conversion kinds; §5.2 defines assignment contexts and permitted conversions (including widening primitive/reference conversions, boxing/unboxing cases and limited constant narrowing); §5.6 defines numeric contexts and numeric promotion. |
| java-control-flow-arrays-and-strings-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html | JLS Chapter 14 body opened. §14.2 covers blocks; §14.9 defines conditional `if` execution; §14.12 describes `while` evaluation/repetition; §14.14 defines basic/enhanced `for`; §14.17 explains that `return` transfers control to the invoking method/constructor. |
| java-control-flow-arrays-and-strings-S2 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html | JLS Chapter 10 body opened. Arrays are specified as dynamically created objects, and §10.4 defines array access, zero-origin indexing and bounds from 0 to length−1. |
| java-control-flow-arrays-and-strings-S3 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html | Java SE 21 String API body opened. The class description states that String values are immutable after creation and notes that strings can therefore be shared; the class is final and implements CharSequence/Comparable and related interfaces. |
| java-classes-objects-constructors-and-records-S2 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html | Java SE 21 Record API body opened. Record is the common base class for language record classes; the class documentation describes records as shallowly immutable transparent carriers of fixed components and lists their mandated canonical constructor, private final component fields and public accessors. |
| java-inheritance-interfaces-and-polymorphism-S2 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html | JLS Chapter 9 body opened. §9.1 describes interface declarations and §9.4.1 defines inheritance/overriding of abstract and default methods by subinterfaces. |

**Version note:** the Node.js links in this catalogue use the version-family alias `latest-v22.x`; the live pages served Node.js v22.23.5 during this review. This batch records the version actually inspected and does not claim a pinned release permalink. The Java sources are explicitly scoped to Java SE/JLS 21.

**Cumulative incremental status:** 60 of 417 originally mapped-but-not-body-verified source entries now have body inspection evidence recorded in the incremental review log; **357 entries remain**. The batch covers 10 source entries across 10 URLs. This is still not final claim-by-claim independent factual verification, independent editorial approval or licensing/legal clearance. All learning records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 7 — 2026-11-20

Inspected 10 more mapped Java source entries that were previously marked `MAPPED_NOT_BODY_VERIFIED`. The Java SE 21/JLS 21 page bodies were opened and the relevant sections were located. This is source-page and section inspection only; it does not certify all claims in each lesson or constitute independent editorial/legal approval.

| Source entry | URL | Body-level observations |
|---|---|---|
| java-exceptions-packages-and-access-control-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html | JLS Chapter 11 body opened. §11.1 distinguishes exception kinds/causes; §11.2 says checked exceptions are compile-time checked for required handlers; §11.3 describes run-time propagation to the nearest dynamically enclosing compatible catch clause. |
| java-exceptions-packages-and-access-control-S2 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html | JLS Chapter 7 body opened. §7.4 describes package declarations in ordinary compilation units; §7.7 describes named modules, module dependencies, and which packages are exported or opened. |
| java-exceptions-packages-and-access-control-S3 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html | JLS Chapter 6 body opened. §6.6 defines access control and states accessibility is a static property determined at compile time from types and declaration modifiers; §6.6.1 gives accessibility conditions. |
| java-generics-and-collections-framework-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html | JLS Chapter 4 body opened. §4.5 defines parameterized types from generic declarations; §4.6 defines erasure as a mapping from parameterized/type-variable types to non-parameterized types; §4.8 defines raw types for compatibility with legacy non-generic code. |
| java-generics-and-collections-framework-S2 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html | Java SE 21 Collections Framework overview opened. It describes the common framework architecture for representing/manipulating collections independently of implementation, plus its shared data structures/algorithms, interchangeable implementations and interoperability benefits. |
| java-generics-and-collections-framework-S3 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html | Java SE 21 Map API opened. The interface maps keys to values, prohibits duplicate keys, and documents key/value/entry collection views; encounter ordering is implementation-specific (for example, TreeMap makes guarantees while HashMap does not). |
| java-lambdas-functional-interfaces-and-stream-api-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html | JLS Chapter 9 body opened. §9.8 defines a functional interface as a non-sealed interface with one abstract method contract (allowing override-equivalent inherited methods), aside from Object method cases. |
| java-lambdas-functional-interfaces-and-stream-api-S2 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html | JLS Chapter 15 body opened. §15.13 covers method-reference expressions, including static/instance/constructor examples and compile-time target/function-type-based selection; §15.27 defines lambdas as parameter lists plus expression/block bodies and notes they are poly expressions. |
| java-lambdas-functional-interfaces-and-stream-api-S3 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html | Java SE 21 Stream API opened. It defines a stream pipeline as source → zero or more intermediate operations → terminal operation; behavioral parameters must be non-interfering and usually stateless, and implementations may elide stages when safe, so side effects must not be relied upon except where specified. |
| java-concurrency-threads-and-virtual-threads-S1 | https://docs.oracle.com/en/java/javase/21/core/concurrency.html | Java SE 21 concurrency overview opened. It describes the java.util.concurrent thread-pool, asynchronous-task, concurrent-collection, synchronization, atomic-variable, lock and condition-variable facilities; its table includes virtual threads as lightweight threads for high-throughput concurrency and structured concurrency support. |

**Cumulative incremental status:** 70 of 417 originally mapped-but-not-body-verified source entries now have page-body evidence recorded in the incremental review log; **347 entries remain**. This batch covers 10 source entries across 10 URLs, all scoped to Java SE/JLS 21. The work remains distinct from final claim-by-claim technical approval, independent editorial review, and legal/licensing clearance. All educational records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 8 — 2026-11-20

Inspected 10 further mapped source entries across Java and C that were previously marked `MAPPED_NOT_BODY_VERIFIED`. The official Java SE 21/JVMS 21/JLS 21 and GCC documentation pages were opened; the CERT C MEM31-C page was reached through its current canonical SEI page after the old wiki URL timed out.

| Source entry | URL | Body-level observations |
|---|---|---|
| java-concurrency-threads-and-virtual-threads-S2 | https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html | Java SE 21 Virtual Threads body opened. It contrasts OS-backed platform threads with virtual threads that are not tied to one OS thread; blocking I/O suspends a virtual thread and releases its carrier OS thread. It identifies I/O-waiting, high-concurrency workloads as the main fit, not CPU-intensive work, and documents pinning while blocking inside synchronized code. |
| java-concurrency-threads-and-virtual-threads-S3 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html | Java SE 21 Thread API opened. It describes Thread/Thread.Builder creation, start/run behavior, thread termination and join, thread IDs/names, and ThreadLocal/InheritableThreadLocal inheritance. |
| java-jvm-class-loading-and-memory-areas-S1 | https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html | JVMS Chapter 2 body opened. §2.5 describes JVM run-time data areas as a mix of VM-lifetime and per-thread areas; §2.5.1 documents each thread's pc register and §2.5.2 its private stack/frame storage. |
| java-jvm-class-loading-and-memory-areas-S2 | https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html | JVMS Chapter 5 body opened. §5.3 covers class/interface creation and loading through class loaders; the chapter's §5.4 and §5.5 headings identify linking (verification, preparation, resolution) and initialization as distinct lifecycle phases. |
| java-garbage-collection-and-performance-tuning-S1 | https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html | Java SE 21 GC tuning introduction opened. It says HotSpot selects a collector by machine class but that default may not suit every application; tuning may explicitly choose a collector/parameters for workload performance goals. It describes GC as automatically reclaiming unused dynamic memory. |
| java-reflection-annotations-modules-and-i-o-S1 | https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html | JLS Chapter 7 body opened again for module-system claims. It explains that modules group cohesive packages; exported packages expose their public types outside the module, while non-exported packages remain internal to that module. |
| java-reflection-annotations-modules-and-i-o-S2 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html | Java SE 21 AnnotatedElement API opened. It distinguishes declaration annotations from type annotations and says the interface provides reflective access to annotations on runtime program constructs; lookup methods such as getAnnotation are documented. |
| java-reflection-annotations-modules-and-i-o-S3 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html | Java SE 21 Files API opened. It confirms Files is a static utility class for filesystem operations; readString decodes UTF-8 by default and closes the file, while writeString writes a CharSequence using UTF-8 by default. |
| c-compilation-model-and-translation-units-S2 | https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html | GCC overall options page opened. §3.2 distinguishes preprocessing, compilation, assembly and linking; it documents `-c` as producing object files without linking and explains the `-E`/`-S`/`-c` stop-stage switches (preprocess, compile to assembler, compile/assemble without linking). |
| c-dynamic-allocation-and-object-lifetime-S2 | https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/memory-management-mem/mem31-c/ | The original SEI wiki page timed out in the reader. The current official SEI CERT C MEM31-C page body was opened instead. It states that the last live pointer retaining a standard allocation result must be matched by free(), supplies compliant/noncompliant malloc examples, and documents an exception for allocations retained by a pointer whose lifetime includes program termination. The source catalogue and C topic reference link were updated to this canonical page in commits `a125ead756d2cab623a032e8d4146360159f7b4e` and `49315221edb541ee8f6fddf99865f878817e6f69`. |

**Source correction:** the MEM31-C wiki URL no longer loaded reliably. Its current canonical SEI CERT C page was verified and the source URL updated in both `content/source-catalogue.json` and `content/library/c/dynamic-allocation-and-object-lifetime/reference.md`. The replacement page explicitly preserves the allocated-memory release rule and its program-termination exception.

**Cumulative incremental status:** 80 of 417 originally mapped-but-not-body-verified source entries now have page-body evidence recorded in the incremental review log; **337 entries remain**. This batch covers 10 source entries across 10 URLs. Java pages are scoped to Java SE/JLS/JVMS 21, and GCC/CERT observations apply to the linked tool/source editions. The review remains page-body/section inspection, not final claim-by-claim independent technical approval, editorial approval or legal/licensing clearance. All learning records remain DRAFT / NOT_PUBLISHED.


### Additional source-body verification batch 9 — 2026-11-20

Inspected 10 more mapped source entries across C and C++ that were previously marked `MAPPED_NOT_BODY_VERIFIED`. The GCC and GDB manuals, C++20 Draft International Standard candidate WG21 N4860, and the live C++ working-draft `[basic.types]` page were opened. PDF pages were visually inspected for the N4860 translation-unit and type sections. This is source-page/section evidence only, not final independent claim-by-claim technical/editorial approval.

| Source entry | URL | Body-level observations |
|---|---|---|
| c-preprocessor-headers-and-macros-S2 | https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html | GCC Preprocessor Options body opened. It documents `-E` preprocessing behavior, `-include` processing a file as the first source line, `-imacros` loading macros while discarding other scanned output, and related directive/preprocessing controls. **Mapping correction:** GCC header search paths (`-I`, `-iquote`, `-isystem`, `-idirafter`) are documented on the separate Directory Options page, not this Preprocessor Options page. The topic's source catalogue and reference link now include that distinct official source and the Preprocessor Options section was narrowed to what its page actually covers. |
| c-undefined-behavior-alignment-and-portability-S2 | https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html | GCC Instrumentation Options body opened. `-fsanitize=address` instruments memory access to detect out-of-bounds and use-after-free, while `-fsanitize=undefined` instruments selected computations to diagnose classes of undefined behavior at runtime. The page cautions that sanitizer coverage is selected/runtime-dependent and is not a proof that all undefined behavior is absent. |
| c-build-systems-debugging-and-sanitizers-S2 | https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html | GCC Overall Options body revisited for a distinct C source entry. It documents the driver stages—preprocessing, compilation, assembly and linking—and switches that stop before later stages, including `-E`, `-S` and `-c`. The same live page body was already inspected for the separate C compilation-model source entry in batch 8. |
| c-build-systems-debugging-and-sanitizers-S3 | https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html | GCC Warning Options body opened. `-Werror` promotes all warnings to errors; `-Werror=foo` promotes a specific warning and implies that warning is enabled; `-Wno-error=foo` changes severity without enabling that warning. The page lists which warning groups are covered by `-Wall`; it does not mean every possible warning is enabled. |
| c-build-systems-debugging-and-sanitizers-S4 | https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html | Same GCC instrumentation page body inspected for a separate source entry. AddressSanitizer documentation includes out-of-bounds/use-after-free checks and notes its compatibility restrictions; UndefinedBehaviorSanitizer has distinct suboptions and runtime/recovery behavior. The page specifically recommends against combining `-Werror` with sanitizers because sanitizer builds tend to produce more false-positive warnings (notably around `-Wmaybe-uninitialized`). |
| c-build-systems-debugging-and-sanitizers-S5 | https://sourceware.org/gdb/current/onlinedocs/gdb/ | GDB online manual opened; it redirects to the canonical `gdb.html/` manual. The served manual identifies itself as the Tenth Edition for GDB Version `19.0.50.20261119-git` and contains sections for invocation, running, stopping/continuing, breakpoints/watchpoints/catchpoints, stack inspection, source inspection, data inspection, macros and remote debugging. This is a live development manual, not a pinned stable GDB release snapshot. |
| cpp-compilation-translation-units-and-build-model-S1 | https://isocpp.org/files/papers/N4860.pdf | WG21 N4860 PDF body opened through the PDF search result. §5.1 defines a translation unit as a source file together with included headers/source files after conditional-inclusion lines are omitted; §5.2 sets out translation phases. §6.3 is the One Definition Rule, §6.6 states that a program consists of one or more linked translation units, and Chapter 10 covers modules. **Visual evidence:** screenshot of PDF page index 21 (printed p.10) shows §§5.1–5.2; this page directly supports the translation-unit and phase descriptions. N4860 is the 2020 Draft International Standard candidate, not the published ISO edition; exact normative C++20 claims still need checking against the published ISO text. |
| cpp-compilation-translation-units-and-build-model-S2 | https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html | GCC Overall Options body was opened and cross-checked again for this separate C++ source entry. It supports GCC-specific driver-stage behavior (preprocess, compile, assemble and link), not normative C++ language rules. |
| cpp-types-initialization-and-expressions-S1 | https://isocpp.org/files/papers/N4860.pdf | N4860 §6.8 Types opened. Its introductory note distinguishes fundamental and compound types and says types describe objects, references or functions; following paragraphs address object/value representations and incomplete types. **Visual evidence:** screenshot of PDF page index 79 (printed p.68) shows §6.8 Types and its opening representation rules. N4860 remains a publicly available 2020 draft candidate, not a substitute for the published ISO/IEC 14882:2020 edition. |
| cpp-types-initialization-and-expressions-S2 | https://eel.is/c++draft/basic.types | The live C++ working-draft `[basic.types]` page opened. It identifies fundamental and compound types; defines object representation as the sequence of bytes occupied by a complete object and value representation as the bits participating in representing its value; distinguishes padding bits and incomplete types. **Edition boundary:** this is a living working draft and its current section numbering/content is not the published C++20 edition. It is navigational/contextual evidence only until reconciled with the C++20 target edition. |

**Supplemental C source mapping correction:** the Preprocessor Options page did not document include search directory ordering. The official GCC Directory Options page was separately opened and confirms that `-I`, `-iquote`, `-isystem` and `-idirafter` add header search directories with a defined precedence order. It is now listed as a distinct supplementary source in the C preprocessor topic's `content/source-catalogue.json` record and `reference.md`; the Preprocessor Options entry was narrowed to `-E`, `-include` and `-imacros`. Updates: `a0d9c9e05e244de038c2607d29f46b27825cd4b0` and `cb85296d089b5146c28bda83bb0a602152d16cfa`.

**Edition and evidence limitations:** GCC and GDB documentation is authoritative for the named tool behavior and the live editions served on 2026-11-20, not for ISO C/C++ language semantics. N4860 is useful for clause-level C++20 research but is not the published International Standard; the live eel.is draft is not C++20. The C++20 curriculum target remains DRAFT pending clause-by-clause reconciliation with the published ISO edition and independent review.

**Cumulative incremental status:** 90 of 417 originally mapped-but-not-body-verified source entries now have page-body evidence recorded in the incremental review log; **327 entries remain**. This batch covers 10 distinct source entries across 8 unique URLs; repeated GCC pages and the N4860 PDF support distinct mapped entries. This remains page-body/section inspection, not final claim-by-claim independent technical approval, editorial review, or licensing/legal clearance. All learning records remain DRAFT / NOT_PUBLISHED.
0