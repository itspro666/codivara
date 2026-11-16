# Lambdas, ranges and modern C++ features — C++20 reference

## Learning contract
Use closures and range pipelines while making capture, laziness and lifetime behavior explicit.

## Language model
A lambda expression creates a closure object whose type is unique and unnamed. Captures determine which local state is available: capture by value stores a copy in the closure, while capture by reference refers to an external object whose lifetime must outlast every invocation. A mutable lambda permits modification of its value-captured state. Returning or storing a closure that captures local variables by reference can create dangling references. Generic lambdas use `auto` parameters and are function-call templates. C++20 ranges provide composable views and algorithms; many views are lazy and refer to an underlying range rather than owning its elements. A view must not outlive the storage it observes. Range pipelines are useful for expressing transformations, but debugging and repeated traversal require understanding when work is evaluated and whether the range is single-pass or multipass.

## Worked example
```cpp
#include <iostream>
#include <ranges>
#include <vector>

int main() {
    const std::vector<int> values{1, 2, 3, 4, 5, 6};
    auto even_squares = values
        | std::views::filter([](int n) { return n % 2 == 0; })
        | std::views::transform([](int n) { return n * n; });
    for (int value : even_squares) std::cout << value << ' ' ;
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
Dangling reference captures; assuming a lambda is a function pointer; confusing closure copies with shared state; expecting lazy views to execute at pipeline construction; storing a view over a temporary/non-owning range; and assuming every range supports repeated iteration.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 7.5.5 Lambda expressions; 23 Iterators library; 24 Ranges library.
- [C++ working draft — [expr.prim.lambda] Lambda expressions](https://eel.is/c++draft/expr.prim.lambda) — [expr.prim.lambda] Lambda expressions, closure types and captures.
- [C++ working draft — [ranges] Ranges library](https://eel.is/c++draft/ranges) — [ranges] Range access, range requirements and views.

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
