# Compilation, translation units and build model — C++20 interview guide

## Core question
What is the difference between a translation unit, an object file and a linked executable, and how can a header create an ODR problem?

## Interview-ready answer
Preprocessing produces a translation unit; compilation turns that unit into an object file; linking combines object files and libraries while resolving symbols. A header is textually included into each including translation unit. A non-inline external definition placed in that header can therefore be emitted more than once and violate the ODR. Put ordinary non-inline definitions in one implementation file, use declarations in headers, and use inline definitions only where the language permits them. Build tools must track header dependencies so changes trigger the correct recompilation.

## Deeper technical discussion
A C++ translation unit is the result of processing one source file and the headers it includes after preprocessing. A typical toolchain performs preprocessing, compilation to an object file, then linking. The compiler checks a translation unit in isolation; the linker resolves external symbols across object files and libraries. A declaration tells a translation unit about an entity, while a definition supplies the entity. Header files commonly contain declarations, templates and inline definitions; non-inline function or variable definitions generally belong in one implementation file. Include guards or `#pragma once` prevent repeated inclusion within one translation unit, but do not solve duplicate external definitions across translation units. The One Definition Rule (ODR) is a program-wide constraint: violations can be ill-formed, sometimes with no diagnostic required. C++20 modules exist, but they do not erase the need to understand translation units, linkage or build dependencies.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
// greeting.hpp
#pragma once
#include <string>
std::string greeting(const std::string& name);

// greeting.cpp
#include "greeting.hpp"
std::string greeting(const std::string& name) { return "Hello, " + name; }

// main.cpp
#include "greeting.hpp"
#include <iostream>
int main() { std::cout << greeting("Ada") << '\n'; }
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. What is the difference between a translation unit, an object file and a linked executable, and how can a header create an ODR problem?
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
Split the example into `main.cpp`, `greeting.cpp` and `greeting.hpp`. Compile each `.cpp` separately with `-std=c++20 -Wall -Wextra -Wpedantic`, then link the object files. Repeat with a clean build. Change a declaration without rebuilding its dependants to demonstrate why dependency tracking matters. Add a second translation unit that calls the same function. Finally, deliberately place a non-inline function definition in a header included by both translation units and inspect the duplicate-definition link failure; keep this negative experiment separate from the passing build.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 5.1 Separate translation; 5.2 Phases of translation; 6.3 One-definition rule; 6.6 Program and linkage; 10 Modules (C++20 modules overview).
- [C++ working draft — [lex.separate] Separate translation](https://eel.is/c++draft/lex.separate) — [lex.separate] Separate translation; translation units and separate translation.
- [GCC — Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior.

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

- [C++ working draft — [lex.separate] Separate translation](https://eel.is/c++draft/lex.separate) — [lex.separate] Separate translation; translation units and separate translation..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [lex.separate] Separate translation](https://eel.is/c++draft/lex.separate) — [lex.separate] Separate translation; translation units and separate translation..
