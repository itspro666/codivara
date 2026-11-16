# Lambdas, ranges and modern C++ features — C++20 interview guide

## Core question
What is the difference between a lambda capture by value and by reference, and why can a ranges view dangle?

## Interview-ready answer
A value capture stores a copy in the closure object; a reference capture refers to an external object and requires that object to outlive every invocation. A view often refers to its underlying range rather than owning it. If the underlying container or temporary dies, the view’s iterators and references can dangle. Ranges are frequently lazy, so evaluation happens during iteration, not necessarily when the pipeline is built.

## Deeper technical discussion
A lambda expression creates a closure object whose type is unique and unnamed. Captures determine which local state is available: capture by value stores a copy in the closure, while capture by reference refers to an external object whose lifetime must outlast every invocation. A mutable lambda permits modification of its value-captured state. Returning or storing a closure that captures local variables by reference can create dangling references. Generic lambdas use `auto` parameters and are function-call templates. C++20 ranges provide composable views and algorithms; many views are lazy and refer to an underlying range rather than owning its elements. A view must not outlive the storage it observes. Range pipelines are useful for expressing transformations, but debugging and repeated traversal require understanding when work is evaluated and whether the range is single-pass or multipass.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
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

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. What is the difference between a lambda capture by value and by reference, and why can a ranges view dangle?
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
Create a pipeline that filters and transforms a vector. Add a counter in the transform lambda to show when the view is evaluated. Materialize the result into a vector and compare repeated iteration. Write one lambda capturing a value and one capturing a reference; explain their different state and lifetime requirements. Do not return a reference-capturing closure from a function if its referenced local will be destroyed.

## Source map (review pending)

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


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [expr.prim.lambda] Lambda expressions](https://eel.is/c++draft/expr.prim.lambda) — [expr.prim.lambda] Lambda expressions, closure types and captures..
- [C++ working draft — [ranges] Ranges library](https://eel.is/c++draft/ranges) — [ranges] Range access, range requirements and views..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [expr.prim.lambda] Lambda expressions](https://eel.is/c++draft/expr.prim.lambda) — [expr.prim.lambda] Lambda expressions, closure types and captures..
- [C++ working draft — [ranges] Ranges library](https://eel.is/c++draft/ranges) — [ranges] Range access, range requirements and views..
