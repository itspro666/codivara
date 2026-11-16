# Practical lab — Compilation, translation units and build model (C++20)

## Outcomes
After completing this lab, the learner should be able to: (1) explain the central contract, (2) implement a small representative program, (3) identify the topic's principal failure modes, and (4) produce reproducible evidence without overstating what a local run proves.

## Prerequisites and environment
Use a disposable project directory and a C++20-conforming compiler. Record `g++ --version` or `clang++ --version`, the standard library, target architecture and operating system. Compile with `-std=c++20 -Wall -Wextra -Wpedantic`; add diagnostic or sanitizer flags only when supported and record them exactly. A compiler's acceptance of a construct does not independently establish conformance to the published C++20 edition.

## Starter specimen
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

## Guided implementation
1. Read the example and write down the invariant or language rule it demonstrates.
2. Build the smallest passing version with the stated C++20 mode. Preserve the command and complete diagnostics.
3. Extend it with this topic-specific exercise: **Split the example into `main.cpp`, `greeting.cpp` and `greeting.hpp`. Compile each `.cpp` separately with `-std=c++20 -Wall -Wextra -Wpedantic`, then link the object files. Repeat with a clean build. Change a declaration without rebuilding its dependants to demonstrate why dependency tracking matters. Add a second translation unit that calls the same function. Finally, deliberately place a non-inline function definition in a header included by both translation units and inspect the duplicate-definition link failure; keep this negative experiment separate from the passing build.**
4. Keep intentionally ill-formed or undefined-behavior demonstrations in separate files/processes; do not mix them into the passing example.
5. Add assertions or tests for the observable contract rather than for incidental implementation details.
6. Review cleanup, object lifetime, error propagation and resource bounds.
7. Rebuild from a clean directory and compare the evidence.

## Topic-specific test plan
Check (1) clean compile and link, (2) incremental rebuild after changing a header, (3) missing definition, (4) duplicate external definition, (5) mismatched declaration/definition, and (6) include-cycle or repeated-include protection. Capture the exact compiler and linker commands, object-file list, exit codes and diagnostics. A successful single-file compile is not evidence that a multi-translation-unit program links or obeys the ODR.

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
