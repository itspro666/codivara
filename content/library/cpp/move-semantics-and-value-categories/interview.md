# Move semantics and value categories — C++20 interview guide

## Core question
What does `std::move` actually do, and what state is a moved-from standard-library object in?

## Interview-ready answer
`std::move` is a cast that makes an expression eligible for rvalue-reference overloads; the selected constructor or assignment performs the resource transfer. It does not itself move data. A moved-from standard-library object is valid but usually has an unspecified value unless a stronger guarantee is documented. It can be destroyed and assigned to, but code should not depend on its prior contents.

## Deeper technical discussion
Every expression has a value category: lvalues identify objects with identity, xvalues denote expiring objects, and prvalues are pure rvalues. A named variable is an lvalue expression even if its declared type is an rvalue reference. `std::move` is a cast that produces an xvalue; it does not move anything by itself. A move constructor or move assignment operator may then be selected if available. A moved-from standard-library object remains valid but its value is generally unspecified unless a type documents a stronger postcondition; it is not destroyed and still must be safely destructible or assignable. Copy elision and guaranteed prvalue materialization can mean no move occurs. Move operations should leave the source in a valid state and avoid resource duplication. `noexcept` move operations can affect whether containers choose move or copy during reallocation, but do not add safety if the implementation is incorrect.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::string source = "codivara";
    std::string destination = std::move(source);
    std::cout << destination << '\n';
    // source is valid but its value is unspecified; assign before relying on it.
    source = "reused";
    std::vector<std::string> names;
    names.push_back(std::move(destination));
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. What does `std::move` actually do, and what state is a moved-from standard-library object in?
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
Create a small move-only buffer owner or use `std::unique_ptr` to observe ownership transfer. Implement or inspect its move constructor and move assignment; ensure the source becomes empty/null and the destination becomes the sole owner. Add tests for self-move assignment only if your type explicitly supports it. Compare `push_back(value)` with `push_back(std::move(value))` and record which constructor is selected using instrumentation.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 7.2.1 Value categories; 11.4.4.2 Copy/move constructors; 11.4.5 Copy/move assignment; 11.10.5 Copy elision; 20.11 Smart pointers.
- [C++ working draft — [class.copy.ctor] Copy/move constructors](https://eel.is/c++draft/class.copy.ctor) — [class.copy.ctor] Copy and move constructor conditions and behavior.
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object lifetime and valid use after moves; do not equate moved-from with destroyed.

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

- [C++ working draft — [class.copy.ctor] Copy/move constructors](https://eel.is/c++draft/class.copy.ctor) — [class.copy.ctor] Copy and move constructor conditions and behavior..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object lifetime and valid use after moves; do not equate moved-from with destroyed..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [class.copy.ctor] Copy/move constructors](https://eel.is/c++draft/class.copy.ctor) — [class.copy.ctor] Copy and move constructor conditions and behavior..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object lifetime and valid use after moves; do not equate moved-from with destroyed..
