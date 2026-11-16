# Inheritance, polymorphism and virtual dispatch — C++20 interview guide

## Core question
Why should a polymorphic base usually have a virtual destructor, and what is object slicing?

## Interview-ready answer
Deleting a derived object through a base pointer without a virtual base destructor does not invoke the derived destruction contract and results in undefined behavior. A virtual destructor enables correct dynamic destruction. Slicing occurs when a derived object is copied into a base object by value; the base subobject is copied and the derived state is lost. Use references, pointers or smart pointers for polymorphic objects, and use public inheritance only when substitutability is valid.

## Deeper technical discussion
Public inheritance models an is-a relationship: code using the base interface should remain correct when given a derived object. A virtual function call through a base reference or pointer dispatches to the final overrider for the dynamic type, subject to construction/destruction rules. A class with a pure virtual function is abstract and cannot be instantiated directly. If objects may be deleted through a base pointer, the base destructor generally must be virtual; otherwise deleting a derived object through a base pointer has undefined behavior. Object slicing occurs when a derived object is copied into a base object by value, discarding the derived portion. Prefer references, pointers or smart pointers to preserve dynamic type. Mark overrides with `override` so signature mismatches are diagnosed, and use `final` when further overriding is intentionally prohibited. Composition is often simpler than inheritance when behavior reuse does not imply substitutability.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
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

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. Why should a polymorphic base usually have a virtual destructor, and what is object slicing?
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
Define an abstract `Shape` interface with a virtual destructor and a pure virtual `area()`. Implement two derived types and store them as `std::unique_ptr<Shape>`. Add a deliberately mismatched method without `override` and observe how the compiler behaves; then add `override`. Demonstrate slicing by copying a derived object into a base value only if the base is concrete, and explain why that copy loses derived state.

## Source map (review pending)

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


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [class.derived] Derived classes](https://eel.is/c++draft/class.derived) — [class.derived] Base classes, virtual functions and abstract classes..
- [C++ working draft — [class.virtual] Virtual functions](https://eel.is/c++draft/class.virtual) — [class.virtual] Virtual functions, final overriders and virtual dispatch..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [class.derived] Derived classes](https://eel.is/c++draft/class.derived) — [class.derived] Base classes, virtual functions and abstract classes..
- [C++ working draft — [class.virtual] Virtual functions](https://eel.is/c++draft/class.virtual) — [class.virtual] Virtual functions, final overriders and virtual dispatch..
