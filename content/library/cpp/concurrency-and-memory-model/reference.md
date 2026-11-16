# Concurrency and memory model — C++20 reference

## Learning contract
Identify data races, establish happens-before relationships and choose synchronization primitives that match shared-state invariants.

## Language model
The C++ memory model defines how evaluations in different threads interact. Two potentially concurrent conflicting actions, at least one non-atomic, without a happens-before relationship form a data race; a data race yields undefined behavior. `std::mutex` protects compound invariants by ensuring only one thread executes a critical section at a time. Atomics provide indivisible operations on a single atomic object and support memory-order constraints, but an atomic counter does not automatically make a multi-variable invariant safe. Release/acquire operations can publish data when the acquire observes the release sequence under the specified rules. `memory_order_relaxed` provides atomicity and a per-object modification order but does not establish general synchronization. `std::thread` requires joining or detaching before destruction; `std::jthread` (C++20) requests stop and joins on destruction, but cancellation remains cooperative. Prefer mutexes until a measured need justifies lower-level atomic protocols.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Unsynchronized shared writes; assuming atomic means every related operation is atomic; using relaxed ordering as a publication barrier; detached threads referencing destroyed locals; deadlock from inconsistent lock order; and assuming stop requests forcibly interrupt arbitrary blocking operations.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
