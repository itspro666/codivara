# References, pointers and object lifetime — C++20 reference

## Learning contract
Distinguish aliases, nullable addresses and ownership; reason about object lifetime and avoid dangling access.

## Language model
An lvalue reference binds to an object or function and cannot be reseated after initialization. A pointer is an object that stores an address-like value; it can be null, reassigned and used for indirection only when it designates a suitable live object. `T*`, `const T*` and `T* const` express different mutability constraints. A reference is not an ownership type: it does not extend the lifetime of an arbitrary object in every context and it does not keep heap storage alive. Lifetime begins and ends according to object creation and destruction rules; using a pointer or reference outside the referred object’s lifetime is invalid. Returning a reference to a local variable is a classic dangling-reference bug. `std::unique_ptr` expresses exclusive ownership, `std::shared_ptr` shared ownership, and `std::weak_ptr` a non-owning observation of shared ownership. Prefer values and standard smart pointers over manual `new`/`delete`; use raw pointers and references primarily as non-owning parameters when the contract is clear.

## Worked example
```cpp
#include <memory>
#include <string>
#include <utility>

std::string describe(const std::string& name) {
    return "user: " + name;
}

int main() {
    auto owner = std::make_unique<std::string>("Ada");
    const std::string& view = *owner;
    auto observer = owner.get(); // non-owning; valid only while owner lives
    const auto copy = describe(view);
    (void)observer; (void)copy;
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
Believing references imply ownership; returning references to locals; retaining `.get()` pointers after owner reset; dereferencing null; double deletion; using `shared_ptr` by default; and assuming a moved owner still owns the same resource.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 6.7 Memory and objects; 6.7.3 Lifetime; 6.7.5 Storage duration; 9.3.3.2 References; 9.3.3.1 Pointers; 20.11 Smart pointers.
- [C++ working draft — [dcl.ref] References](https://eel.is/c++draft/dcl.ref) — [dcl.ref] Lvalue and rvalue reference declarations.
- [C++ working draft — [dcl.ptr] Pointers](https://eel.is/c++draft/dcl.ptr) — [dcl.ptr] Pointer declarators and cv-qualification.
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object and reference lifetime.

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
