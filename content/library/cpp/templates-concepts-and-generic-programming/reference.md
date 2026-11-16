# Templates, concepts and generic programming — C++20 reference

## Learning contract
Write reusable generic code with clear constraints, predictable instantiation and useful diagnostics.

## Language model
Templates parameterize functions, classes and aliases over types and values. A template is instantiated when a specialization is needed; many errors are therefore diagnosed only when a particular specialization is instantiated. Template argument deduction and overload resolution determine which candidate is selected. C++20 concepts name compile-time predicates over template arguments and can constrain declarations with `requires`; they improve the expression of requirements and often produce clearer diagnostics, but they do not prove runtime properties. A constrained template should state the operations and semantic expectations it needs. Concepts can check syntactic validity, while semantic requirements such as complexity or stable ordering may still depend on the programmer and library contract. Avoid over-generalizing: templates increase compile-time work, binary size and diagnostic complexity. Prefer standard concepts and algorithms where they express the intended contract.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Assuming templates are fully checked before instantiation; using unconstrained templates that fail with distant diagnostics; confusing syntactic concepts with semantic guarantees; introducing accidental overload ambiguity; ignoring overflow; and treating concepts as runtime validation.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
