# Move semantics and value categories — C++20 reference

## Learning contract
Understand lvalues, xvalues and prvalues; transfer resources efficiently without assuming a moved-from object is destroyed.

## Language model
Every expression has a value category: lvalues identify objects with identity, xvalues denote expiring objects, and prvalues are pure rvalues. A named variable is an lvalue expression even if its declared type is an rvalue reference. `std::move` is a cast that produces an xvalue; it does not move anything by itself. A move constructor or move assignment operator may then be selected if available. A moved-from standard-library object remains valid but its value is generally unspecified unless a type documents a stronger postcondition; it is not destroyed and still must be safely destructible or assignable. Copy elision and guaranteed prvalue materialization can mean no move occurs. Move operations should leave the source in a valid state and avoid resource duplication. `noexcept` move operations can affect whether containers choose move or copy during reallocation, but do not add safety if the implementation is incorrect.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Thinking `std::move` performs the operation; assuming a moved-from string is empty; moving from a const object and expecting a move constructor; returning `T&&` to a local; forgetting self-assignment/resource cleanup; and adding `noexcept` without ensuring the operation cannot throw.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
