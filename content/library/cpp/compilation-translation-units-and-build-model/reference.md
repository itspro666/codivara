# Compilation, translation units and build model — C++20 reference

## Learning contract
Explain how source files become a linked program and design a build that is deterministic, incremental and free of accidental one-definition-rule violations.

## Language model
A C++ translation unit is the result of processing one source file and the headers it includes after preprocessing. A typical toolchain performs preprocessing, compilation to an object file, then linking. The compiler checks a translation unit in isolation; the linker resolves external symbols across object files and libraries. A declaration tells a translation unit about an entity, while a definition supplies the entity. Header files commonly contain declarations, templates and inline definitions; non-inline function or variable definitions generally belong in one implementation file. Include guards or `#pragma once` prevent repeated inclusion within one translation unit, but do not solve duplicate external definitions across translation units. The One Definition Rule (ODR) is a program-wide constraint: violations can be ill-formed, sometimes with no diagnostic required. C++20 modules exist, but they do not erase the need to understand translation units, linkage or build dependencies.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Confusing compilation with linking; putting non-inline definitions in widely included headers; assuming include guards prevent cross-translation-unit duplicates; omitting header dependencies from build rules; relying on unspecified filesystem or link order; and treating compiler-specific flags as C++ language rules.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
