# Exceptions, error handling and resource safety — C++20 interview guide

## Core question
Explain the strong exception guarantee and why RAII is necessary for exception safety.

## Interview-ready answer
The strong guarantee says an operation either completes successfully or leaves the observable state unchanged. RAII ensures resources acquired by fully constructed local objects are released when stack unwinding exits their scopes. Without RAII, every exceptional exit would need manual cleanup and leaks become likely. Catch polymorphic exceptions by reference, preserve or translate context deliberately, and ensure destructors do not throw during unwinding.

## Deeper technical discussion
An exception transfers control from a throw expression to a matching handler after stack unwinding destroys fully constructed automatic objects whose scopes are exited. Catch by reference when handling polymorphic exception types; catching by value can slice. Use `throw;` inside a handler to rethrow the current exception while preserving its dynamic type and exception object. RAII is essential because destructors release resources during unwinding. Destructors should not allow exceptions to escape, especially while another exception is active. The strong exception guarantee means an operation either succeeds or has no observable effect; the basic guarantee leaves the object valid but possibly changed; the no-throw guarantee promises not to throw. `noexcept` is a contract with consequences: if an exception escapes a non-throwing function, the program calls `std::terminate`. Use exceptions for exceptional failure paths when appropriate, and use return types such as `std::optional` or `std::expected` (C++23, not C++20) only when the selected standard/library actually supports them. For C++20, a project may use a result type or status code abstraction.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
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

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. Explain the strong exception guarantee and why RAII is necessary for exception safety.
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
Implement a function that validates input before mutating a collection. Document whether it offers the strong or basic exception guarantee. Add an RAII guard for a temporary resource and force a later operation to throw; verify cleanup still occurs. Add a boundary layer that catches a specific exception by `const&`, translates it to the application’s error representation and preserves diagnostic context.

## Source map (review pending)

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


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [except] Exception handling](https://eel.is/c++draft/except) — [except] Throwing, stack unwinding, handling and exception specifications..
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor-based resource cleanup; RAII is a design idiom, not a separate language clause..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [except] Exception handling](https://eel.is/c++draft/except) — [except] Throwing, stack unwinding, handling and exception specifications..
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor-based resource cleanup; RAII is a design idiom, not a separate language clause..
