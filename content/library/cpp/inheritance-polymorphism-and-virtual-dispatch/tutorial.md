# Practical lab — Inheritance, polymorphism and virtual dispatch (C++20)

## Outcomes
After completing this lab, the learner should be able to: (1) explain the central contract, (2) implement a small representative program, (3) identify the topic's principal failure modes, and (4) produce reproducible evidence without overstating what a local run proves.

## Prerequisites and environment
Use a disposable project directory and a C++20-conforming compiler. Record `g++ --version` or `clang++ --version`, the standard library, target architecture and operating system. Compile with `-std=c++20 -Wall -Wextra -Wpedantic`; add diagnostic or sanitizer flags only when supported and record them exactly. A compiler's acceptance of a construct does not independently establish conformance to the published C++20 edition.

## Starter specimen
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

## Guided implementation
1. Read the example and write down the invariant or language rule it demonstrates.
2. Build the smallest passing version with the stated C++20 mode. Preserve the command and complete diagnostics.
3. Extend it with this topic-specific exercise: **Define an abstract `Shape` interface with a virtual destructor and a pure virtual `area()`. Implement two derived types and store them as `std::unique_ptr<Shape>`. Add a deliberately mismatched method without `override` and observe how the compiler behaves; then add `override`. Demonstrate slicing by copying a derived object into a base value only if the base is concrete, and explain why that copy loses derived state.**
4. Keep intentionally ill-formed or undefined-behavior demonstrations in separate files/processes; do not mix them into the passing example.
5. Add assertions or tests for the observable contract rather than for incidental implementation details.
6. Review cleanup, object lifetime, error propagation and resource bounds.
7. Rebuild from a clean directory and compare the evidence.

## Topic-specific test plan
Test dispatch through base references and owning pointers, destruction through the base pointer, const-qualified overrides, invalid override signatures, and empty collections of base owners. Review constructor/destructor calls separately: virtual dispatch during base construction/destruction does not behave like dispatch on a fully constructed most-derived object.

| Test class | Required probe | Evidence |
|---|---|---|
| Normal | Valid representative input | Exact input/output, exit code and source hash |
| Boundary | Empty, minimum, maximum, duplicate or lifecycle boundary where relevant | Exact case and observed result |
| Negative | Invalid input, compile-time rejection or controlled failure | Diagnostic/error channel and cleanup |
| Regression | A case that would fail if the central invariant were broken | Assertion and repeatable command |
| Reproducibility | Clean build with pinned C++20 mode | Compiler/library versions, flags and hashes |

## Extension challenge
Create a small reusable component that applies the topic to a realistic API. Document its invariants, ownership model, failure behavior and complexity. Add a regression test that detects one realistic defect. Do not claim performance gains without a repeatable benchmark, and do not claim portability from one compiler.

## Safety and cleanup
Use bounded inputs and temporary files. Do not disable compiler diagnostics or operating-system protections to make a test pass. Remove only artifacts created by this lab after capturing evidence.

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
