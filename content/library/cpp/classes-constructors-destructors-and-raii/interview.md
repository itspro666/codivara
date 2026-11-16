# Classes, constructors, destructors and RAII — C++20 interview guide

## Core question
Explain RAII and the Rule of Zero. What happens to already-constructed members if a constructor throws?

## Interview-ready answer
RAII ties resource ownership to object lifetime, so stack unwinding destroys fully constructed subobjects and releases their resources automatically. If a constructor throws, the complete object’s destructor is not called because construction never completed, but its already-constructed bases and members are destroyed in reverse construction order. Rule of Zero says to compose standard RAII members and let their special members manage copying and moving. Write custom special members only when the class truly owns a resource requiring custom semantics.

## Deeper technical discussion
A class combines state and operations behind an interface. Its invariants should hold whenever an object is observable. Constructors initialize bases and members in declaration order, regardless of the textual order in the member-initializer list; use that fact when members depend on earlier members. A constructor that fails does not complete construction of the object, but already-constructed subobjects are destroyed automatically. A destructor runs when an object’s lifetime ends and should release resources without throwing. RAII (resource acquisition is initialization) binds a resource lifetime to an object lifetime: acquire in a constructor or factory, release in a destructor. Standard containers, strings, locks and smart pointers already use RAII. Rule of Zero is the preferred default: compose RAII members and avoid writing special members. If a class directly manages a resource, reason about copy/move constructors, assignments and destructor together (Rule of Five) to prevent double release and leaks.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <fstream>
#include <stdexcept>
#include <string>

class Report {
    std::ofstream output_;
public:
    explicit Report(const std::string& path) : output_(path) {
        if (!output_) throw std::runtime_error("open failed");
    }
    void write(const std::string& line) {
        output_ << line << '\n';
        if (!output_) throw std::runtime_error("write failed");
    }
};

int main() {
    Report report("report.txt");
    report.write("resource lifetime is scoped");
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. Explain RAII and the Rule of Zero. What happens to already-constructed members if a constructor throws?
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
Design a `Session` class whose constructor validates a configuration and acquires one resource. Make copying impossible if the resource is uniquely owned. Ensure the destructor releases it exactly once. Add a second member whose constructor can throw and reason about which already-constructed members are cleaned up. Then refactor the class to use an existing RAII standard-library type and compare the amount of custom lifetime code.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 11 Classes; 11.4.4 Constructors; 11.4.6 Destructors; 11.10.2 Initializing bases and members; 14.3 Constructors and destructors during exception handling.
- [C++ working draft — [class] Classes](https://eel.is/c++draft/class) — [class] Class definitions and members.
- [C++ working draft — [class.ctor] Constructors](https://eel.is/c++draft/class.ctor) — [class.ctor] Constructors, including default/copy/move constructors.
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor declarations and semantics.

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

- [C++ working draft — [class] Classes](https://eel.is/c++draft/class) — [class] Class definitions and members..
- [C++ working draft — [class.ctor] Constructors](https://eel.is/c++draft/class.ctor) — [class.ctor] Constructors, including default/copy/move constructors..
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor declarations and semantics..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [class] Classes](https://eel.is/c++draft/class) — [class] Class definitions and members..
- [C++ working draft — [class.ctor] Constructors](https://eel.is/c++draft/class.ctor) — [class.ctor] Constructors, including default/copy/move constructors..
- [C++ working draft — [class.dtor] Destructors](https://eel.is/c++draft/class.dtor) — [class.dtor] Destructor declarations and semantics..
