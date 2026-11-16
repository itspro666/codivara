# Exceptions, error handling and resource safety — C++20 reference

## Learning contract
Define exception guarantees, preserve resource safety during unwinding and choose explicit error channels for recoverable failures.

## Language model
An exception transfers control from a throw expression to a matching handler after stack unwinding destroys fully constructed automatic objects whose scopes are exited. Catch by reference when handling polymorphic exception types; catching by value can slice. Use `throw;` inside a handler to rethrow the current exception while preserving its dynamic type and exception object. RAII is essential because destructors release resources during unwinding. Destructors should not allow exceptions to escape, especially while another exception is active. The strong exception guarantee means an operation either succeeds or has no observable effect; the basic guarantee leaves the object valid but possibly changed; the no-throw guarantee promises not to throw. `noexcept` is a contract with consequences: if an exception escapes a non-throwing function, the program calls `std::terminate`. Use exceptions for exceptional failure paths when appropriate, and use return types such as `std::optional` or `std::expected` (C++23, not C++20) only when the selected standard/library actually supports them. For C++20, a project may use a result type or status code abstraction.

## Worked example
```cpp
#include <stdexcept>
#include <string>
#include <vector>

void append_checked(std::vector<int>& values, int value) {
    if (value < 0) throw std::invalid_argument("negative value");
    values.push_back(value); // vector provides strong guarantee for this case
}

int main() {
    std::vector<int> values{1, 2};
    try { append_checked(values, -1); }
    catch (const std::exception& error) {
        // log/translate at the boundary; do not swallow silently
        (void)error.what();
    }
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
Catching all exceptions and continuing with corrupted state; catching polymorphic exceptions by value; throwing from destructors; using exceptions for routine unchecked control flow without an API contract; marking functions `noexcept` optimistically; and forgetting that constructor failure destroys completed subobjects, not the incomplete complete-object destructor.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 14 Exception handling; 14.2 Throwing an exception; 14.3 Constructors and destructors; 14.4 Handling an exception; 14.5 Exception specifications; 11.4.6 Destructors.
- [C++ working draft — [except] Exception handling](https://eel.is/c++draft/except) — [except] Throwing, stack unwinding, handling and exception specifications.
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor-based resource cleanup; RAII is a design idiom, not a separate language clause.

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
