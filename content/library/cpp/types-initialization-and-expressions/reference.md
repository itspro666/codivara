# Types, initialization and expressions — C++20 reference

## Learning contract
Choose types deliberately, understand initialization forms and conversions, and reason about expression values without relying on accidental implicit behavior.

## Language model
C++ has fundamental types, compound types and user-defined types. The type system determines which operations are valid and how expressions are evaluated, but it does not automatically validate external data or prevent every narrowing conversion. Initialization syntax matters: `T x;` default-initializes, `T x{};` value/list-initializes according to the type, and `T x{expr};` uses list-initialization rules that reject many narrowing conversions. Copy-initialization (`T x = expr`) and direct-initialization (`T x(expr)`) can select different constructors and conversion paths. `auto` deduces a type from an initializer; `decltype` follows its own rules. Integer promotions, usual arithmetic conversions, signed/unsigned interactions and floating-point representation can change results. An expression has a type and value category; precedence and sequencing are separate questions. Prefer explicit conversions at meaningful boundaries and validate ranges before converting.

## Worked example
```cpp
#include <iostream>
#include <limits>
#include <optional>

int main() {
    const int count{3};
    const double ratio = static_cast<double>(count) / 2.0;
    const unsigned limit{10};
    const int requested{7};
    const bool accepted = requested >= 0 &&
        static_cast<unsigned>(requested) <= limit;
    std::cout << ratio << ' ' << accepted << '\n';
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
Assuming braces always mean the same initialization; mixing signed and unsigned values; narrowing silently through casts; assuming `auto` always preserves references or top-level cv-qualification; confusing operator precedence with evaluation order; and assuming a successful compile proves an input value is in range.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 6.8 Types; 7 Expressions; 7.3 Standard conversions; 7.4 Usual arithmetic conversions; 9.4 Initializers.
- [C++ working draft — [basic.types] Types](https://eel.is/c++draft/basic.types) — [basic.types] Fundamental and compound types.
- [C++ working draft — [dcl.init] Initializers](https://eel.is/c++draft/dcl.init) — [dcl.init] General initialization and list-initialization.
- [C++ working draft — [expr] Expressions](https://eel.is/c++draft/expr) — [expr] Expression rules; edition-specific reconciliation pending.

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
