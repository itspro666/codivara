# STL containers, iterators and algorithms — C++20 interview guide

## Core question
Why is `vector` often a good default, and what does the erase-remove idiom accomplish?

## Interview-ready answer
`vector` offers contiguous storage, efficient indexed access and good locality, which make it a strong default for many workloads. It may reallocate when capacity changes, invalidating pointers, references and iterators. `std::unique` moves equivalent adjacent values to the front and returns a new logical end; `erase` removes the trailing elements from the container. Sorting first is necessary when the goal is global duplicate removal. Choose other containers when their ordering, insertion, erasure or lookup contracts better fit the workload.

## Deeper technical discussion
The standard library provides sequence containers such as `vector`, `deque` and `list`, associative containers such as `map` and `set`, and unordered associative containers such as `unordered_map` and `unordered_set`. Choose by required operations, ordering, memory layout and complexity rather than habit. `vector` is contiguous and usually the default sequence container; growth can reallocate and invalidate pointers, references and iterators. Erasing an element invalidates iterators according to the container-specific rules. Iterators abstract traversal; the algorithm’s required iterator category and range preconditions matter. Most classic algorithms operate on half-open `[first,last)` ranges and do not own the container. `std::ranges` adds range-aware overloads and views, but does not remove lifetime or invalidation concerns. Complexity guarantees are part of the API contract and should influence the data structure choice.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> values{7, 2, 5, 2, 9};
    std::sort(values.begin(), values.end());
    const auto new_end = std::unique(values.begin(), values.end());
    values.erase(new_end, values.end());
    for (int value : values) std::cout << value << ' ' ;
    std::cout << '\n';
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. Why is `vector` often a good default, and what does the erase-remove idiom accomplish?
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
Build a frequency counter with `std::unordered_map`, then build an ordered report with `std::map`. Use `std::vector` for a batch of values and apply sort/unique/erase. Add an iterator that is intentionally retained across a vector growth operation in a separate sanitizer experiment; explain why invalidation makes later use invalid. Compare the data structures using expected operation complexity and iteration order.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 22 Containers library; 23 Iterators library; 24 Ranges library; 25 Algorithms library.
- [C++ working draft — [vector] Class template vector](https://eel.is/c++draft/vector) — [vector] Contiguous sequence container requirements and operations.
- [C++ working draft — [algorithms] Algorithms library](https://eel.is/c++draft/algorithms) — [algorithms] Algorithm requirements, non-modifying and modifying sequence operations.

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

- [C++ working draft — [vector] Class template vector](https://eel.is/c++draft/vector) — [vector] Contiguous sequence container requirements and operations..
- [C++ working draft — [algorithms] Algorithms library](https://eel.is/c++draft/algorithms) — [algorithms] Algorithm requirements, non-modifying and modifying sequence operations..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [vector] Class template vector](https://eel.is/c++draft/vector) — [vector] Contiguous sequence container requirements and operations..
- [C++ working draft — [algorithms] Algorithms library](https://eel.is/c++draft/algorithms) — [algorithms] Algorithm requirements, non-modifying and modifying sequence operations..
