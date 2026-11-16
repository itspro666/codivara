# Templates, concepts and generic programming — C++20 interview guide

## Core question
What do C++20 concepts add beyond unconstrained templates, and what can they not guarantee?

## Interview-ready answer
Concepts express compile-time requirements on template arguments and constrain overload participation. They make interfaces more readable and diagnostics more local. They do not validate runtime input, prove algorithmic complexity or automatically establish semantic properties such as mathematical ordering unless the concept’s semantic contract is also honored. Template bodies still need instantiation tests across representative types and edge cases.

## Deeper technical discussion
Templates parameterize functions, classes and aliases over types and values. A template is instantiated when a specialization is needed; many errors are therefore diagnosed only when a particular specialization is instantiated. Template argument deduction and overload resolution determine which candidate is selected. C++20 concepts name compile-time predicates over template arguments and can constrain declarations with `requires`; they improve the expression of requirements and often produce clearer diagnostics, but they do not prove runtime properties. A constrained template should state the operations and semantic expectations it needs. Concepts can check syntactic validity, while semantic requirements such as complexity or stable ordering may still depend on the programmer and library contract. Avoid over-generalizing: templates increase compile-time work, binary size and diagnostic complexity. Prefer standard concepts and algorithms where they express the intended contract.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <concepts>
#include <iostream>
#include <numeric>
#include <vector>

template<std::integral T>
T sum_values(const std::vector<T>& values) {
    T total{};
    for (const T value : values) total += value;
    return total;
}
int main() {
    std::cout << sum_values(std::vector<int>{2, 3, 5}) << '\n';
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. What do C++20 concepts add beyond unconstrained templates, and what can they not guarantee?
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
Write a constrained `sum_values` template for integral element types. Add a compile-time negative case for `std::string`, and a separate overload that accepts floating-point values only if you can define its accumulation and precision contract. Use `static_assert` to verify the concept boundary. Compare a concept constraint with an unconstrained template that fails deep inside its body; capture the diagnostics without presenting the negative case as a runtime test.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 13 Templates; 13.5 Template constraints; 13.9 Template instantiation and specialization; 18 Concepts library.
- [C++ working draft — [temp] Templates](https://eel.is/c++draft/temp) — [temp] Template parameters, arguments and specialization.
- [C++ working draft — [temp.constr] Template constraints](https://eel.is/c++draft/temp.constr) — [temp.constr] Constraints and constrained declarations.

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

- [C++ working draft — [temp] Templates](https://eel.is/c++draft/temp) — [temp] Template parameters, arguments and specialization..
- [C++ working draft — [temp.constr] Template constraints](https://eel.is/c++draft/temp.constr) — [temp.constr] Constraints and constrained declarations..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [temp] Templates](https://eel.is/c++draft/temp) — [temp] Template parameters, arguments and specialization..
- [C++ working draft — [temp.constr] Template constraints](https://eel.is/c++draft/temp.constr) — [temp.constr] Constraints and constrained declarations..
