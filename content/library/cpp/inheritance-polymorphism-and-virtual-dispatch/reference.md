# Inheritance, polymorphism and virtual dispatch — C++20 reference

## Learning contract
Use public inheritance only for substitutable interfaces, understand virtual dispatch and destruction, and avoid slicing.

## Language model
Public inheritance models an is-a relationship: code using the base interface should remain correct when given a derived object. A virtual function call through a base reference or pointer dispatches to the final overrider for the dynamic type, subject to construction/destruction rules. A class with a pure virtual function is abstract and cannot be instantiated directly. If objects may be deleted through a base pointer, the base destructor generally must be virtual; otherwise deleting a derived object through a base pointer has undefined behavior. Object slicing occurs when a derived object is copied into a base object by value, discarding the derived portion. Prefer references, pointers or smart pointers to preserve dynamic type. Mark overrides with `override` so signature mismatches are diagnosed, and use `final` when further overriding is intentionally prohibited. Composition is often simpler than inheritance when behavior reuse does not imply substitutability.

## Worked example
```cpp
#include <iostream>
#include <memory>
#include <string>

struct Shape {
    virtual ~Shape() = default;
    virtual double area() const = 0;
};
struct Rectangle final : Shape {
    double width, height;
    Rectangle(double w, double h) : width(w), height(h) {}
    double area() const override { return width * height; }
};
int main() {
    std::unique_ptr<Shape> shape = std::make_unique<Rectangle>(3, 4);
    std::cout << shape->area() << '\n';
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
Non-virtual base destructor with polymorphic deletion; omitting `override`; passing polymorphic objects by value; assuming every inheritance relationship is substitutable; calling virtual functions from constructors expecting derived dispatch; and confusing overload hiding with overriding.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 11.7 Derived classes; 11.7.1 Multiple base classes; 11.7.2 Virtual functions; 11.4.6 Destructors.
- [C++ working draft — [class.derived] Derived classes](https://eel.is/c++draft/class.derived) — [class.derived] Base classes, virtual functions and abstract classes.
- [C++ working draft — [class.virtual] Virtual functions](https://eel.is/c++draft/class.virtual) — [class.virtual] Virtual functions, final overriders and virtual dispatch.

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
