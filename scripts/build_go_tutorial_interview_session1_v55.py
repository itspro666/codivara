#!/usr/bin/env python3
"""Create substantive Go tutorial/interview drafts for the existing 12 topics.

UPDATE-only migration; preserves IDs, relations, DRAFT state and pending review.
No .env files are accessed.
"""
from __future__ import annotations
import json, re, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content/library/go'
EXAMPLES = ROOT / 'content/examples/go'
CATALOGUE = json.loads((ROOT/'content/source-catalogue.json').read_text())
GO = next(x for x in CATALOGUE['languages'] if x['slug']=='go')
TOPICS = {t['slug']:t for t in GO['topics']}
EVIDENCE = json.loads((ROOT/'content/go-track-execution-evidence-v1.json').read_text())
RESULTS = EVIDENCE.get('results', {})

DETAILS = {
'go-toolchain-workspace-and-package-structure': {
'goal':'Create a reproducible Go command package and distinguish toolchain, module, package and workspace responsibilities.',
'prereq':'A terminal and Go installed; run `go version` before interpreting any result.',
'steps':['Inspect `go.mod`: record the module path and `go` directive. Do not treat the directive as a command that installs a compiler.','Run `go env GOTOOLCHAIN GOMOD GOPATH GOOS GOARCH` and record the selected toolchain and target.','Run `go run .` from the module root, then run `go list -m` and `go list ./...` to inspect module/package discovery.','Copy the project to a clean directory and repeat without relying on a workspace file from a parent directory.','For a multi-module repository, create a deliberate `go.work` file and compare package resolution with and without workspace mode.'],
'exercise':'Create a two-module workspace with one library module and one command module. Pin the module paths, document the go directive and toolchain, then demonstrate that the command builds both with an intentional workspace and with a published module version. Do not add network dependencies to the basic lab.',
'question':'How do the Go toolchain, package, module and workspace differ, and what must be pinned for a reproducible build?',
'short':'The toolchain supplies Go commands and compiler/runtime; a package is a directory-level compilation unit; a module is a versioned collection of packages identified by a module path and go.mod; a workspace (go.work) coordinates multiple local modules. Record the exact toolchain, go directive, module graph and build flags.',
'answer':'A package groups source files compiled together under one package name. A module is the dependency/versioning unit declared by go.mod and can contain multiple packages. A workspace file lets the Go command work with multiple local modules together; it does not replace their module declarations. The `go` directive declares the minimum Go language/module semantics required by the module and may affect toolchain selection, but it is not itself an installer. Reproducibility requires a pinned compiler distribution/version, target GOOS/GOARCH, dependency graph (including go.sum), workspace policy and command/flags. A clean CI build should not depend on an untracked parent go.work file or a developer-specific module cache.',
'follow':['What changes when a `go.work` file is discovered in a parent directory?','Does the `go` directive install the compiler?','Why can `go run .` work locally but fail in a clean CI checkout?','How would you pin the toolchain and dependency graph?']},
'declarations-types-and-zero-values': {
'goal':'Reason about Go declarations, inferred types, zero values and nil-capable types without confusing zero values with allocated storage.',
'prereq':'Basic variables, functions and composite literals.',
'steps':['Run the example and identify each variable declaration form (`var`, short declaration and composite literal).','List the language-defined zero value for each field before any assignment.','Read from the nil map and compare the result with a missing key in an initialized map.','Attempt a map assignment only after `make`; explain why nil-map reads and writes differ.','Add a pointer and interface field to the struct and distinguish a nil interface from an interface holding a typed nil pointer.'],
'exercise':'Design a configuration struct with safe zero-value behavior. Add a constructor only for invariants that cannot be represented by the zero value, and tests for nil map, absent key, empty string and optional pointer fields.',
'question':'What is a Go zero value, and why does a nil map behave differently for reads and writes?',
'short':'Every Go variable has a type and a zero value when no explicit initializer is supplied. A nil map can be read safely and returns the element zero value, but assignment to a nil map panics; initialize it with `make` or a map literal before writing.',
'answer':'Zero values are type-specific defaults: numeric values are zero, booleans false, strings empty, pointers/maps/slices/functions/channels/interfaces nil, and structs/arrays recursively contain their fields’ zero values. This makes many Go types useful without constructors, but zero-value usability must be designed intentionally. A nil map has no backing hash table: lookup is defined and returns the zero value (plus `ok=false` for comma-ok lookup), while assignment requires initialized storage and panics. A nil slice, by contrast, can be appended to because append may allocate a new backing array. Do not infer that all nil-capable types share identical operations.',
'follow':['Why is reading a nil map legal but writing to it not?','How does comma-ok lookup distinguish an absent key from a stored zero value?','When is a constructor still useful despite zero values?','What is the difference between a nil interface and a typed nil value inside an interface?']},
'control-flow-functions-and-multiple-returns': {
'goal':'Use Go control flow and multiple return values to make success and failure paths explicit.',
'prereq':'Functions, conditionals, loops and basic error handling.',
'steps':['Trace the `for range` loop and identify whether it ranges over values or indexes.','Follow each return path and note that result and error are separate values.','Add a malformed input case and verify the function returns a non-nil error instead of a sentinel that looks successful.','Add a `switch` for a domain classification and test each branch plus the default branch.','Use a table-driven test for empty, negative, valid and overflow inputs.'],
'exercise':'Implement a function that totals a slice of integer quantities. Return an error for negative quantities and integer overflow; add table-driven tests for empty input, a normal list, a negative value and the overflow boundary.',
'question':'Why does Go commonly return `(value, error)`, and what ordering rule should callers follow?',
'short':'Go functions can return multiple values, commonly a result and an error. Callers should check the error first and only use the result when the error is nil; this keeps expected failures explicit in the function signature.',
'answer':'Multiple results are ordinary values in Go, not exceptions. The `(T, error)` convention makes failure visible to callers and composes with wrapping and inspection via the errors package. The caller should branch on `err != nil` before using the result because the function may return a zero or partial value alongside an error. A good API documents whether a partial result is meaningful. Control flow should make every case explicit: empty inputs, overflow, cancellation and default switch branches need intentional behavior rather than assumptions about typical data.',
'follow':['Can a function return a useful partial result with a non-nil error?','Why should callers inspect `err` before using the result?','How would you test integer overflow in a total function?','When is a `switch` clearer than a chain of `if` statements?']},
'arrays-slices-maps-and-strings': {
'goal':'Distinguish array value semantics, slice descriptors, map lookup and UTF-8 byte/rune behavior.',
'prereq':'Indexing, loops and basic composite types.',
'steps':['Assign an array to another variable and mutate one copy; compare the original.','Create a subslice and mutate an element; observe the shared backing array.','Append beyond capacity and inspect whether a new backing array is used without relying on a specific growth factor.','Use comma-ok map lookup to distinguish a missing key from a key storing zero.','Compare `len(s)` with `utf8.RuneCountInString(s)` for a non-ASCII string; explain that rune count is not grapheme-cluster count.'],
'exercise':'Build a small inventory counter that safely reads missing map keys, copies an input array when isolation is required, and reports both UTF-8 byte length and rune count for product labels.',
'question':'What is the difference between an array and a slice, and why is `len(string)` not a character count?',
'short':'Arrays have a fixed length and are values; assigning one copies all elements. A slice is a descriptor over an underlying array, so subslices can share storage. Go strings are immutable byte sequences, normally UTF-8; `len` counts bytes, not Unicode code points or grapheme clusters.',
'answer':'An array’s length is part of its type and assignment copies the entire array. A slice contains a pointer to an underlying array plus length and capacity; copying a slice copies that descriptor, not the backing elements. This creates aliasing between slices until append allocates new storage. Map lookup’s comma-ok form separates an absent key from a present key whose value is the zero value. A string stores bytes; UTF-8 decoding yields runes (Unicode code points), while user-perceived graphemes may combine multiple runes. Never use byte length as a UI character count.',
'follow':['When can append cause slices to stop sharing storage?','Why is a map lookup with comma-ok important?','How can a string contain fewer runes than bytes?','Why is rune count still not the same as grapheme count?']},
'structs-methods-and-embedding': {
'goal':'Model data with structs, select value or pointer receivers, and use embedding as composition rather than class inheritance.',
'prereq':'Struct literals, pointers and method calls.',
'steps':['Inspect the embedded field and identify which selectors are promoted.','Call the promoted method through the outer struct and trace the receiver.','Use a pointer receiver for a method that mutates state; compare calling it on an addressable value and a non-addressable expression.','Add validation to prevent an invalid state transition and verify the original value remains unchanged on error.','Write a test that proves embedding does not create subtype inheritance or virtual override semantics.'],
'exercise':'Create an `Order` struct that embeds an `Audit` struct, exposes an owner label through a promoted method and applies a discount through a pointer receiver. Reject discounts outside the domain range and test that a rejected update leaves the order unchanged.',
'question':'What does Go embedding do, and when should a method use a pointer receiver?',
'short':'Embedding promotes selected fields and methods into the outer type’s selector set; it is composition, not inheritance. Use a pointer receiver when the method mutates the receiver, avoids copying a large value or needs consistent method-set behavior.',
'answer':'A struct is a product type whose fields form its data layout. An embedded field is declared without an explicit field name and may promote selectors, which can make composition convenient. It does not create a superclass relationship or automatic virtual dispatch. Method sets differ for `T` and `*T`; a pointer receiver is appropriate for mutation, large structs, or methods that should operate on one shared instance. The address-taking convenience for an addressable value is syntax sugar, not a reason to ignore method-set rules when satisfying interfaces.',
'follow':['How do method sets differ for `T` and `*T`?','Does embedding make the outer type a subtype of the embedded type?','When can a value receiver accidentally copy too much state?','How can promoted field-name collisions affect selector resolution?']},
'interfaces-and-type-assertions': {
'goal':'Design small implicit interfaces and use safe type assertions while understanding typed nil interface values.',
'prereq':'Methods, structs and interface declarations.',
'steps':['Define a consumer-owned interface with only the behavior it needs.','Make a concrete type satisfy it by implementing the required method; do not add an explicit declaration.','Use a comma-ok assertion for an optional concrete capability.','Add a type switch for two known implementations and a default case.','Create an interface containing a typed nil pointer and compare it with a nil interface value.'],
'exercise':'Implement a notification dispatcher that accepts a minimal `Notifier` interface. Add an optional `Address() string` capability using comma-ok assertion and test a non-supporting implementation and a typed-nil implementation.',
'question':'How does implicit interface implementation work in Go, and what is the typed-nil interface pitfall?',
'short':'A concrete type implements an interface implicitly when its method set satisfies the interface. An interface value carries a dynamic type and dynamic value; an interface holding a typed nil pointer is not equal to nil because its dynamic type is present.',
'answer':'Go interfaces describe method sets. A type satisfies an interface without an `implements` declaration, which encourages small interfaces at the point of use. A type assertion checks the dynamic value’s concrete type; the comma-ok form avoids panic on mismatch. An interface value is nil only when both its dynamic type and dynamic value are absent. If it contains `(*T)(nil)`, the interface itself is non-nil, which can surprise error-returning APIs and nil checks. Design methods to handle nil receivers only when that behavior is intentional and documented.',
'follow':['Why are small interfaces usually easier to compose?','What does the comma-ok form of a type assertion return?','Why can an `error` interface containing a nil pointer be non-nil?','When should a type switch be preferred over repeated assertions?']},
'errors-panic-and-recover': {
'goal':'Return ordinary failures as errors, preserve causes while wrapping, and contain panic recovery at deliberate process boundaries.',
'prereq':'Functions, multiple return values and deferred calls.',
'steps':['Run the success and invalid-input paths and inspect the returned error.','Wrap an underlying error with `%w` and test it using `errors.Is` or `errors.As`.','Use `defer` to release a resource even when a function returns early.','Trigger a panic only in the isolated demonstration and recover in a deferred boundary function in the same goroutine.','Explain why recovering a panic in a different goroutine does not work and why normal validation should not use panic.'],
'exercise':'Implement a parser that wraps `strconv.ErrSyntax` with field context. Add a top-level worker boundary that logs and converts an unexpected panic into a failed job result, while ordinary validation errors remain returned values.',
'question':'When should Go code return an error, and where is `recover` effective?',
'short':'Return errors for expected operational and validation failures; wrap with `%w` to preserve inspectable causes. `recover` only stops a panic when called by a deferred function in the same panicking goroutine, so use it only at a deliberate boundary.',
'answer':'Go’s error interface represents ordinary failure as a value. Add context with `fmt.Errorf("...: %w", err)` so callers can use `errors.Is` and `errors.As`. `defer` runs during normal return and panic unwinding, making it useful for cleanup. A panic indicates an unexpected condition or violated invariant; it should not replace normal input validation. `recover` is effective only inside a deferred function on the same goroutine that is panicking. A service may recover at a request/job boundary to prevent one faulty task from crashing a worker process, but must capture stack/context, mark the operation failed and avoid silently continuing with corrupted state.',
'follow':['Why use `%w` rather than `%v` when wrapping?','How do `errors.Is` and `errors.As` differ?','Can one goroutine recover a panic from another?','Why should a parser return an error instead of panicking for invalid user input?']},
'packages-modules-and-dependency-management': {
'goal':'Separate package boundaries from module versioning and keep dependency resolution reproducible.',
'prereq':'Basic Go files, imports and command-line usage.',
'steps':['Inspect the module path in go.mod and identify which directory is the command package.','Move a domain type into a separate package and export only the identifiers needed by the caller.','Import the local package by its module-qualified path and run `go test ./...`.','Inspect go.mod and go.sum after adding a dependency; explain what each records.','Run `go mod tidy` and review the diff instead of treating it as a harmless formatting command.'],
'exercise':'Split a small application into `cmd/app` and `internal/money`. Expose a minimal API, keep implementation details unexported, add package tests and document dependency update policy.',
'question':'What is the relationship between Go packages, modules, go.mod and go.sum?',
'short':'A package is a set of source files in one directory compiled together. A module is a versioned collection of packages with a module path and go.mod requirements. go.sum records checksums used to verify downloaded module content.',
'answer':'Package boundaries are directory-based and define importable units; exported names begin with an uppercase letter. A module can contain many packages and is identified by the module path in go.mod. The module graph resolves required versions and transitive dependencies. go.sum records cryptographic checksums for module content and go.mod files so the Go command can verify downloaded data. `go mod tidy` adds missing and removes unused requirements based on packages/tests in the module; review changes because it can alter the dependency graph. Internal packages provide an import boundary enforced by the Go toolchain, not a security sandbox.',
'follow':['Can one module contain multiple packages?','What integrity purpose does go.sum serve?','What does the internal directory rule enforce?','Why should go mod tidy changes be reviewed?']},
'goroutines-channels-and-select': {
'goal':'Coordinate concurrent work with goroutines, channels and select while preventing leaks and unbounded work.',
'prereq':'Functions, channels and basic concurrency concepts.',
'steps':['Trace the worker goroutine and identify which goroutine owns channel closure.','Send a bounded number of jobs and collect one result per job.','Add a cancellation path and ensure workers can stop when the consumer exits early.','Use select to choose between a result and cancellation/deadline.','Add a test that detects a blocked sender or goroutine leak under early cancellation.'],
'exercise':'Build a bounded worker pool that processes jobs, returns results and stops promptly when a context is cancelled. Define channel ownership and ensure every goroutine has a clear exit path.',
'question':'What problem do channels and select solve, and how do you prevent goroutine leaks?',
'short':'Goroutines run functions concurrently; channels communicate values and establish synchronization; select waits on multiple channel operations. Prevent leaks by defining cancellation, channel ownership, bounded work and a guaranteed receive/send completion path.',
'answer':'A goroutine is a lightweight concurrent execution unit managed by the Go runtime. Channels let goroutines communicate and synchronize; unbuffered sends and receives rendezvous, while buffered channels allow a limited number of queued values. `select` chooses among ready communications and can include a cancellation channel or timer. A goroutine leak occurs when a goroutine remains blocked after its work is no longer needed. Use context cancellation, bounded worker pools, clear channel-closing ownership and tests for early consumer exit. Do not assume select provides fairness or that a buffered channel is a substitute for back-pressure.',
'follow':['Who should close a channel?','What is the difference between buffered and unbuffered channels?','How does context cancellation stop a blocked worker?','Why is a fixed worker pool a form of back-pressure?']},
'synchronization-and-memory-model': {
'goal':'Establish happens-before relationships for shared state and verify concurrent code with the race detector.',
'prereq':'Goroutines, mutexes and basic shared-memory concepts.',
'steps':['Run the counter example with multiple goroutines and inspect the final total.','Remove the mutex in a separate copy and run `go test -race` or `go run -race` to observe the race detector.','Restore synchronization and identify the critical section protected by the mutex.','Use a WaitGroup only for lifecycle coordination; do not mistake it for a general data lock.','Compare a mutex-protected counter with an atomic counter and document why atomic operations do not make multi-field invariants automatically safe.'],
'exercise':'Implement a concurrent in-memory metrics accumulator. Define the invariant, protect compound updates, run race detection and write a test that repeats concurrent updates under varied scheduling.',
'question':'What is a data race in Go, and how do synchronization operations establish visibility?',
'short':'A data race is conflicting concurrent access to the same memory location without synchronization, where at least one access writes. Mutexes, channels, atomics and other synchronization operations establish ordering/visibility; use `go test -race` to detect many races in exercised paths.',
'answer':'The Go memory model defines when one goroutine’s writes are guaranteed to be visible to another. A data race occurs when concurrent accesses conflict and are not ordered by synchronization. A mutex unlock synchronizes before a later lock returns for the same mutex; channel operations and atomic operations also provide defined synchronization relationships. WaitGroup coordinates completion but does not protect arbitrary shared variables while goroutines are running. The race detector is dynamic: it finds races on executed paths, not all possible races. Correctness still requires an invariant-driven synchronization design and tests under representative concurrency.',
'follow':['Why does WaitGroup not replace a mutex for shared writes?','What ordering guarantee does a mutex provide?','What does a clean race-detector run fail to prove?','When are atomics appropriate, and when is a mutex clearer?']},
'context-networking-and-standard-library': {
'goal':'Propagate request cancellation and deadlines through standard-library calls without storing request context in long-lived structs.',
'prereq':'Functions, interfaces, error handling and basic networking.',
'steps':['Create a context with a deadline and defer its cancel function.','Pass the context explicitly through each operation that may block.','Use select on `ctx.Done()` when waiting on a channel or a custom operation.','Distinguish cancellation from deadline expiry using `ctx.Err()` and `context.Cause` when appropriate.','For an HTTP request, construct it with `http.NewRequestWithContext` and ensure the server/client timeout policy is also explicit.'],
'exercise':'Build a request handler that fans out to two simulated dependencies, uses one overall deadline, cancels both on client cancellation and returns a distinct error for timeout versus application failure.',
'question':'Why should context be passed explicitly, and how do cancellation and deadlines propagate?',
'short':'A context carries cancellation, deadlines and request-scoped values across API boundaries. Pass it as the first parameter, propagate it to blocking operations and call cancel functions to release resources; do not store per-request contexts in long-lived structs.',
'answer':'Context provides a cancellation tree. A child is cancelled when its parent is cancelled or its own deadline expires; the Done channel closes and Err reports cancellation or deadline exceeded. Functions should accept context explicitly, conventionally as the first parameter, and pass it to database, HTTP and other blocking APIs. A context is not a general-purpose optional-parameter bag: values should be request-scoped metadata crossing API boundaries, not dependencies or configuration. Always call returned cancel functions to release timers/resources, and combine context deadlines with explicit client/server and downstream resource limits.',
'follow':['What is the difference between context cancellation and a deadline?','Why should a context not be stored in a long-lived struct?','How do you distinguish timeout from a domain error?','Does context cancellation forcibly terminate arbitrary CPU-bound code?']},
'testing-profiling-and-tooling': {
'goal':'Use Go’s testing, coverage, fuzzing and profiling tools to gather reproducible evidence rather than relying on one happy-path run.',
'prereq':'Packages, functions and command-line use of the Go toolchain.',
'steps':['Run `go test ./...` and inspect failures rather than relying on `go run` output.','Use table-driven cases for valid, boundary and invalid input.','Add a fuzz target whose input is arbitrary bytes and ensure the function does not panic.','Run `go test -race -cover ./...` and record both the race and coverage result.','Use a benchmark or CPU/heap profile only after defining a representative workload and baseline; do not infer production performance from a tiny sample.'],
'exercise':'Create a package with table tests, a fuzz test and a benchmark. Record Go version, command, seed corpus, race/coverage output and benchmark environment; document why coverage percentage is not a correctness proof.',
'question':'How do Go unit tests, fuzzing, race detection and profiling complement each other?',
'short':'Unit tests assert known behavior; fuzzing explores generated inputs; the race detector finds exercised data races; coverage measures executed code; benchmarks and profiles help explain performance. Each tool answers a different question and none alone proves correctness.',
'answer':'The `testing` package provides tests, benchmarks and fuzz targets. Table-driven tests make boundary cases explicit and reduce duplication. Fuzzing explores inputs beyond hand-written examples and can retain a failing input as a regression corpus. `-race` instruments executed paths for data races. Coverage reports which statements were executed, not whether assertions are sufficient. Benchmarks need stable, representative workloads and controlled environments; CPU and heap profiles should guide optimization rather than justify guesses. Record toolchain version, command, flags and environment so evidence can be reproduced.',
'follow':['Why is 100% statement coverage not a proof of correctness?','How does a fuzz failure become a regression test?','What does the race detector instrument?','When should CPU profiling precede an optimization?']},
}

# Helpers
def sqlq(s: str) -> str:
    return "'" + s.replace('\\','\\\\').replace("'", "''") + "'"

def fence_source(slug: str) -> tuple[str,str,str]:
    folder=EXAMPLES/slug
    files=sorted(folder.rglob('*.go'))
    if not files: raise RuntimeError(f'no Go example files for {slug}')
    primary=next((p for p in files if p.name=='main.go'), files[0])
    code=primary.read_text()
    # For testing topic, include the test source as an additional section in markdown, while DB code_example remains main source.
    extra=''
    for p in files:
        if p != primary:
            relative = p.relative_to(folder).as_posix()
            extra += f"\n\n**`{relative}`**\n\n```go\n{p.read_text().rstrip()}\n```\n"
    go_mod = folder/'go.mod'
    if go_mod.exists():
        extra += f"\n\n**`go.mod`**\n\n```text\n{go_mod.read_text().rstrip()}\n```\n"
    result=RESULTS.get(slug,{})
    output=result.get('stdout','')
    return code, output, extra

migration=['-- Codivara V55: substantive Go tutorial and interview authoring for all 12 existing topics.','-- UPDATE-only: preserves IDs, relationships and all DRAFT/PENDING review/publication states.','-- Existing Go reference examples and their local-only evidence are not promoted to trusted-runner status.','-- Rehearse on clean and existing MySQL 8.4 schemas with verified backup before applying.','SET NAMES utf8mb4;']

for slug, d in DETAILS.items():
    if slug not in TOPICS: raise RuntimeError('topic missing from source catalogue: '+slug)
    topic=TOPICS[slug]
    refs=topic['sourceReview']['references']
    if not refs: raise RuntimeError('source refs missing for '+slug)
    primary=refs[0]
    sections='; '.join(r['section'] for r in refs)
    links='\n'.join(f"- [{r['title']}]({r['url']}) — {r['section']}." for r in refs)
    code, output, extra=fence_source(slug)
    if not code.strip(): raise RuntimeError('empty code '+slug)
    if not output and slug!='testing-profiling-and-tooling':
        raise RuntimeError('no recorded output for '+slug)
    code_hash=hashlib.sha256(code.encode()).hexdigest()
    # Tutorial Markdown: unique lab with real code and specific investigation sequence.
    tut=f'''# Practical lab: {topic['title']} in Go\n\n## Measurable outcome\n{d['goal']}\n\n## Prerequisites\n{d['prereq']}\n\n## Starting point\nThe companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.\n\n**`{code and 'main.go' or 'main.go'}`**\n\n```go\n{code.rstrip()}\n```\n{extra}\n## Guided investigation\n'''+''.join(f'{i}. {step}\n' for i,step in enumerate(d['steps'],1))+f'''\n## Observed local result\n```text\n{output.rstrip() if output else 'The package is exercised through go test; capture the actual test output on the pinned target toolchain.'}\n```\n\nThis is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.\n\n## Extension exercise\n{d['exercise']}\n\n## Verification record required before publication\n- Exact source files and SHA-256 (`{code_hash}` for the primary source shown above).\n- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.\n- Exact command, clean environment, stdout, stderr and exit status.\n- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.\n- Trusted-runner identity and passing result; local execution alone is insufficient.\n- Independent reviewer confirmation that the example teaches the stated topic.\n\n## Source sections checked\n{links}\n\nSource-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.\n\n---\nStatus: DRAFT\nLanguage: Go\nVersion baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only\nSource review: exact source sections identified/opened; independent review pending\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\n'''
    interview=f'''# {topic['title']} — Go interview\n\n## Interview question\n{d['question']}\n\n## Short answer\n{d['short']}\n\n## Detailed answer\n{d['answer']}\n\n## Practical code discussion\nUse the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.\n\n## Follow-up questions\n'''+''.join(f'{i}. {q}\n' for i,q in enumerate(d['follow'],1))+f'''\n## Evaluation rubric\nA strong answer should:\n- State the language or standard-library contract accurately.\n- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.\n- Explain at least one realistic boundary/failure mode.\n- Propose a deterministic test and the evidence needed to reproduce it.\n- Avoid unsupported performance, scheduling or memory-layout claims.\n\n## Source sections checked\n{links}\n\nSource-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.\n\n---\nStatus: DRAFT\nLanguage: Go\nVersion baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication\nSource review: exact source sections identified/opened; independent review pending\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\n'''
    # Save authoring artifacts.
    topic_dir=LIB/slug
    (topic_dir/'tutorial.md').write_text(tut,encoding='utf-8')
    (topic_dir/'interview.md').write_text(interview,encoding='utf-8')
    # SQL updates, preserving all existing IDs and DRAFT state.
    tut_title=f"{topic['title']} — Go practical lab"
    tut_summary=f"A topic-specific Go lab for {topic['title']}, with reproducible steps, edge cases, extension work and verification requirements."
    tut_slug=slug+'-practical-lab'
    tut_code_lang='Go'
    tut_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only'
    walkthrough='\n'.join(f'{i}. {s}' for i,s in enumerate(d['steps'],1))
    tut_update=f"""UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title={sqlq(tut_title)}, x.summary={sqlq(tut_summary)}, x.difficulty={sqlq(topic['level'])},
    x.estimated_minutes=30, x.prerequisites={sqlq(d['prereq'])}, x.content_markdown={sqlq(tut)},
    x.code_language={sqlq(tut_code_lang)}, x.language_version={sqlq(tut_version)},
    x.code_example={sqlq(code)}, x.expected_output={sqlq(output) if output else 'NULL'},
    x.walkthrough={sqlq(walkthrough)}, x.project_exercise={sqlq(d['exercise'])},
    x.official_source_url={sqlq(primary['url'])}, x.code_sha256={sqlq(code_hash)},
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug={sqlq(slug)} AND x.slug={sqlq(tut_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';"""
    migration.append(tut_update)
    migration.append(f"""UPDATE learning_content_sources s
SET s.source_title={sqlq(primary['title'])}, s.source_url={sqlq(primary['url'])},
    s.source_section_hint={sqlq(sections[:500])}, s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug={sqlq(tut_slug)}) AND s.source_review_status='PENDING';""" )
    int_title=f"{topic['title']} — Go interview"
    int_slug=slug+'-interview'
    int_update=f"""UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title={sqlq(int_title)}, x.question_text={sqlq(d['question'])}, x.short_answer={sqlq(d['short'])},
    x.detailed_answer={sqlq(d['answer'])}, x.difficulty={sqlq(topic['level'])}, x.experience_level='FRESHER',
    x.code_language='Go', x.language_version={sqlq(tut_version)}, x.code_example={sqlq(code)},
    x.expected_output={sqlq(output) if output else 'NULL'}, x.follow_up_questions={sqlq(chr(10).join(str(i)+'. '+q for i,q in enumerate(d['follow'],1)))},
    x.interviewer_intent={sqlq('Evaluates whether the candidate can explain '+topic['title']+' in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.')},
    x.official_source_url={sqlq(primary['url'])}, x.code_sha256={sqlq(code_hash)},
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug={sqlq(slug)} AND x.slug={sqlq(int_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';"""
    migration.append(int_update)
    migration.append(f"""UPDATE learning_content_sources s
SET s.source_title={sqlq(primary['title'])}, s.source_url={sqlq(primary['url'])},
    s.source_section_hint={sqlq(sections[:500])}, s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug={sqlq(int_slug)}) AND s.source_review_status='PENDING';""")

MIG=ROOT/'backend/src/main/resources/db/migration/V43__author_go_tutorials_and_interviews.sql'
MIG.write_text('\n\n'.join(migration)+'\n',encoding='utf-8')

# Record a machine-readable revision manifest.
manifest={
 'revision':'go-tutorial-interview-session1-v55', 'language':'Go', 'sourceEdition':'Go 1.27 curriculum target; exact official sections from the V54 source catalogue; local examples Go 1.23.2',
 'accessedOn':'2026-11-15', 'topicsRevised':12, 'tutorialRecordsRevised':12, 'interviewRecordsRevised':12,
 'contentRecordsRevised':24, 'migration':'V43__author_go_tutorials_and_interviews.sql',
 'migrationPolicy':'UPDATE_ONLY_DRAFT_GUARDED', 'publicationStatus':'DRAFT', 'sourceReviewStatus':'PENDING_INDEPENDENT_REVIEW',
 'trustedRunnerStatus':'PENDING_FOR_ALL_24_RECORDS',
 'localEvidence':'Existing 12 reference examples are Go 1.23.2 local-only; tutorial/interview authoring does not promote trusted-runner status.'
}
(ROOT/'content/go-tutorial-interview-revision-v1.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(f'Wrote {MIG} with 48 UPDATE statements plus SET NAMES')
print('Revised 12 Go tutorials + 12 Go interview guides; all DRAFT.')
