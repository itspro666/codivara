# STL containers, iterators and algorithms — C++20 reference

## Learning contract
Select standard containers by their complexity and invalidation contracts, and compose algorithms safely with iterator ranges.

## Language model
The standard library provides sequence containers such as `vector`, `deque` and `list`, associative containers such as `map` and `set`, and unordered associative containers such as `unordered_map` and `unordered_set`. Choose by required operations, ordering, memory layout and complexity rather than habit. `vector` is contiguous and usually the default sequence container; growth can reallocate and invalidate pointers, references and iterators. Erasing an element invalidates iterators according to the container-specific rules. Iterators abstract traversal; the algorithm’s required iterator category and range preconditions matter. Most classic algorithms operate on half-open `[first,last)` ranges and do not own the container. `std::ranges` adds range-aware overloads and views, but does not remove lifetime or invalidation concerns. Complexity guarantees are part of the API contract and should influence the data structure choice.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Assuming unordered containers iterate in insertion order; using invalidated iterators; forgetting `erase` after `unique`; choosing `list` for imagined constant-time operations without accounting for search; and using algorithms with an unsupported iterator category.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
