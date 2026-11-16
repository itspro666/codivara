# References, pointers and object lifetime — C++20 interview guide

## Core question
How do references, raw pointers and `unique_ptr` differ in nullability, reseating and ownership?

## Interview-ready answer
A reference is a non-reseatable alias and normally cannot be null; a raw pointer can be null and reseated but does not express ownership by itself; `unique_ptr` is a nullable, move-only exclusive owner that releases its resource automatically. None of these removes the need to prove that an observed object is alive at the point of use. Choose the narrowest ownership model and document non-owning lifetimes.

## Deeper technical discussion
An lvalue reference binds to an object or function and cannot be reseated after initialization. A pointer is an object that stores an address-like value; it can be null, reassigned and used for indirection only when it designates a suitable live object. `T*`, `const T*` and `T* const` express different mutability constraints. A reference is not an ownership type: it does not extend the lifetime of an arbitrary object in every context and it does not keep heap storage alive. Lifetime begins and ends according to object creation and destruction rules; using a pointer or reference outside the referred object’s lifetime is invalid. Returning a reference to a local variable is a classic dangling-reference bug. `std::unique_ptr` expresses exclusive ownership, `std::shared_ptr` shared ownership, and `std::weak_ptr` a non-owning observation of shared ownership. Prefer values and standard smart pointers over manual `new`/`delete`; use raw pointers and references primarily as non-owning parameters when the contract is clear.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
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

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. How do references, raw pointers and `unique_ptr` differ in nullability, reseating and ownership?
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
Implement a small owner/observer example using `std::unique_ptr`. Pass the owned object to a function by `const T&`, and document that the parameter is non-owning and must not escape the call. Add a nullable observer pointer and check it before dereference. Then create a deliberately unsafe dangling-reference example in an isolated negative file; do not execute it as a test because undefined behavior has no reliable expected output.

## Source map (review pending)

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


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [dcl.ref] References](https://eel.is/c++draft/dcl.ref) — [dcl.ref] Lvalue and rvalue reference declarations..
- [C++ working draft — [dcl.ptr] Pointers](https://eel.is/c++draft/dcl.ptr) — [dcl.ptr] Pointer declarators and cv-qualification..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object and reference lifetime..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [dcl.ref] References](https://eel.is/c++draft/dcl.ref) — [dcl.ref] Lvalue and rvalue reference declarations..
- [C++ working draft — [dcl.ptr] Pointers](https://eel.is/c++draft/dcl.ptr) — [dcl.ptr] Pointer declarators and cv-qualification..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Object and reference lifetime..
