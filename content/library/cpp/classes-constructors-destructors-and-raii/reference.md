# Classes, constructors, destructors and RAII — C++20 reference

## Learning contract
Design classes around invariants and deterministic resource ownership, using constructors and destructors to make cleanup reliable.

## Language model
A class combines state and operations behind an interface. Its invariants should hold whenever an object is observable. Constructors initialize bases and members in declaration order, regardless of the textual order in the member-initializer list; use that fact when members depend on earlier members. A constructor that fails does not complete construction of the object, but already-constructed subobjects are destroyed automatically. A destructor runs when an object’s lifetime ends and should release resources without throwing. RAII (resource acquisition is initialization) binds a resource lifetime to an object lifetime: acquire in a constructor or factory, release in a destructor. Standard containers, strings, locks and smart pointers already use RAII. Rule of Zero is the preferred default: compose RAII members and avoid writing special members. If a class directly manages a resource, reason about copy/move constructors, assignments and destructor together (Rule of Five) to prevent double release and leaks.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Acquiring a resource before an exception-prone constructor step without an RAII guard; initializing members in an assumed order; throwing from destructors; shallow-copying owning raw pointers; writing all five special members unnecessarily; and using manual cleanup on every return path.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
