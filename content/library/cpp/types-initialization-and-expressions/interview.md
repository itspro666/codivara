# Types, initialization and expressions — C++20 interview guide

## Core question
Why can `int` and `unsigned` comparisons surprise you, and when is list-initialization useful?

## Interview-ready answer
The usual arithmetic conversions can convert a signed operand to an unsigned type, so a negative value may become a large unsigned value before comparison. Validate sign and range in the original domain before converting. List-initialization is useful because it rejects many narrowing conversions at compile time, making accidental loss of information visible. It is not a substitute for runtime validation of external input, nor does it make every conversion safe.

## Deeper technical discussion
C++ has fundamental types, compound types and user-defined types. The type system determines which operations are valid and how expressions are evaluated, but it does not automatically validate external data or prevent every narrowing conversion. Initialization syntax matters: `T x;` default-initializes, `T x{};` value/list-initializes according to the type, and `T x{expr};` uses list-initialization rules that reject many narrowing conversions. Copy-initialization (`T x = expr`) and direct-initialization (`T x(expr)`) can select different constructors and conversion paths. `auto` deduces a type from an initializer; `decltype` follows its own rules. Integer promotions, usual arithmetic conversions, signed/unsigned interactions and floating-point representation can change results. An expression has a type and value category; precedence and sequencing are separate questions. Prefer explicit conversions at meaningful boundaries and validate ranges before converting.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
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

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. Why can `int` and `unsigned` comparisons surprise you, and when is list-initialization useful?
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
Write a function that accepts a signed quantity, rejects negative values and values above a configured maximum, then converts to an unsigned storage type only after validation. Compare brace initialization with copy initialization using a deliberately narrowing conversion in a separate expected-failure file. Add `auto` and `decltype` probes and record the deduced types using `static_assert` with type traits. Explain why a cast does not make an out-of-range conversion semantically safe.

## Source map (review pending)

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


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [basic.types] Types](https://eel.is/c++draft/basic.types) — [basic.types] Fundamental and compound types..
- [C++ working draft — [dcl.init] Initializers](https://eel.is/c++draft/dcl.init) — [dcl.init] General initialization and list-initialization..
- [C++ working draft — [expr] Expressions](https://eel.is/c++draft/expr) — [expr] Expression rules; edition-specific reconciliation pending..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — [basic.types] Types](https://eel.is/c++draft/basic.types) — [basic.types] Fundamental and compound types..
- [C++ working draft — [dcl.init] Initializers](https://eel.is/c++draft/dcl.init) — [dcl.init] General initialization and list-initialization..
- [C++ working draft — [expr] Expressions](https://eel.is/c++draft/expr) — [expr] Expression rules; edition-specific reconciliation pending..
