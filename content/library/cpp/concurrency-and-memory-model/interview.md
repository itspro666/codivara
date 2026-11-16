# Concurrency and memory model — C++20 interview guide

## Core question
What is a data race, and why does making a counter atomic not necessarily make the whole program thread-safe?

## Interview-ready answer
A data race occurs when conflicting potentially concurrent actions include a non-atomic action and are not ordered by happens-before; the behavior is undefined. An atomic counter prevents races on that counter, but it does not protect a related multi-field invariant or publish unrelated data without an appropriate synchronization relationship. Use a mutex to protect compound state, or design and prove a complete atomic protocol with explicit memory-order reasoning.

## Deeper technical discussion
The C++ memory model defines how evaluations in different threads interact. Two potentially concurrent conflicting actions, at least one non-atomic, without a happens-before relationship form a data race; a data race yields undefined behavior. `std::mutex` protects compound invariants by ensuring only one thread executes a critical section at a time. Atomics provide indivisible operations on a single atomic object and support memory-order constraints, but an atomic counter does not automatically make a multi-variable invariant safe. Release/acquire operations can publish data when the acquire observes the release sequence under the specified rules. `memory_order_relaxed` provides atomicity and a per-object modification order but does not establish general synchronization. `std::thread` requires joining or detaching before destruction; `std::jthread` (C++20) requests stop and joins on destruction, but cancellation remains cooperative. Prefer mutexes until a measured need justifies lower-level atomic protocols.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <iostream>
#include <mutex>
#include <thread>

int main() {
    std::mutex mutex;
    int total = 0;
    auto add = [&] {
        for (int i = 0; i < 1000; ++i) {
            std::lock_guard<std::mutex> lock(mutex);
            ++total;
        }
    };
    std::thread a(add), b(add);
    a.join(); b.join();
    std::cout << total << '\n';
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. What is a data race, and why does making a counter atomic not necessarily make the whole program thread-safe?
2. What invariant or lifetime assumption is easiest to violate in this topic?
3. Which boundary or negative test would you add first, and why?
4. What is guaranteed by the language and what depends on a library or implementation?
5. How would you make the example reproducible in CI using the C++20 language mode?
6. Which alternative design would you consider, and what trade-off would it introduce?

## Evaluation rubric
| Dimension | Strong evidence | Weak evidence |
|---|---|---|
| Language accuracy | Explains the relevant C++20 rule and its limits | Relies on folklore or current-draft wording |
| Design | States invariants, ownership and API boundaries | Describes syntax only |
| Failure analysis | Identifies concrete invalid/boundary paths | Covers only the happy path |
| Testing | Proposes deterministic compile/runtime/regression probes | Treats one local run as proof |
| Engineering judgment | Considers complexity, portability and maintainability | Ignores toolchain and resource constraints |

## Practical scenario
Implement a shared counter protected by a mutex and run two worker threads. Then replace it with `std::atomic<int>` using `fetch_add` and compare the contracts. Add a second related field (for example, count and checksum) and show why two independent atomics do not necessarily preserve a compound invariant. Add a `std::jthread` worker with a stop token and make the loop check for a stop request.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 6.9.2 Multi-threaded executions and data races; 31 Atomic operations library; 32 Thread support library; 32.3 Stop tokens (C++20).
- [C++ working draft — [intro.multithread] Multi-threaded executions and data races](https://eel.is/c++draft/intro.multithread) — [intro.multithread] Data races and forward progress.
- [C++ working draft — [atomics] Atomic operations](https://eel.is/c++draft/atomics) — [atomics] Atomic operations, memory order and lock-free properties.
- [C++ working draft — [thread] Thread support library](https://eel.is/c++draft/thread) — [thread] Thread and synchronization library requirements.

These URLs are navigational research candidates. The live eel.is working draft is not the published C++20 text. WG21 N4860 is a 2020 Draft International Standard candidate useful for clause research, but the published ISO/IEC 14882:2020 text remains authoritative. Every normative proposition must be checked against that published edition or an authoritative C++20-conforming source. Do not infer C++20 support from a current working-draft clause or a compiler accepting an extension. Edition reconciliation, licensing review and independent editorial approval remain pending.

---
Status: DRAFT
Language: C++
Version baseline: C++20 curriculum target; ISO/IEC 14882:2020 withdrawn 2024-10-19 and superseded by published ISO/IEC 14882:2024; curriculum target intentionally unchanged
Toolchain policy: g++ or clang++ with -std=c++20 -Wall -Wextra -Wpedantic; record exact compiler, standard-library, target and flags
Primary source portal: https://eel.is/c++draft/ (living working draft; not normative C++20 edition)
Exact topic section: MAPPED_REVIEW_PENDING
Code verification: PENDING_TOPIC_LEVEL_EXECUTION_AND_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Edition reconciliation: PENDING_CLAUSE_BY_CLAUSE_C++20
Publication: NOT_PUBLISHED


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [intro.multithread] Multi-threaded executions and data races](https://eel.is/c++draft/intro.multithread) — [intro.multithread] Data races and forward progress..
- [C++ working draft — [atomics] Atomic operations](https://eel.is/c++draft/atomics) — [atomics] Atomic operations, memory order and lock-free properties..
- [C++ working draft — [thread] Thread support library](https://eel.is/c++draft/thread) — [thread] Thread and synchronization library requirements..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [intro.multithread] Multi-threaded executions and data races](https://eel.is/c++draft/intro.multithread) — [intro.multithread] Data races and forward progress..
- [C++ working draft — [atomics] Atomic operations](https://eel.is/c++draft/atomics) — [atomics] Atomic operations, memory order and lock-free properties..
- [C++ working draft — [thread] Thread support library](https://eel.is/c++draft/thread) — [thread] Thread and synchronization library requirements..
