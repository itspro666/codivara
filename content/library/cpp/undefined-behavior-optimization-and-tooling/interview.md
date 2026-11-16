# Undefined behavior, optimization and tooling — C++20 interview guide

## Core question
How is undefined behavior different from implementation-defined behavior, and why can optimization expose a latent bug?

## Interview-ready answer
For undefined behavior the standard imposes no requirements, while implementation-defined behavior requires the implementation to document its choice. The optimizer may assume UB never occurs in a well-defined program and transform code accordingly. A defect can therefore behave differently under optimization, compiler versions or apparently unrelated code changes. Use prevention, warnings, static analysis, sanitizers and tests together; none alone proves correctness.

## Deeper technical discussion
Undefined behavior (UB) means the C++ standard imposes no requirements for that execution. Examples include signed integer overflow, out-of-bounds access, dereferencing invalid pointers, accessing objects outside their lifetime and data races. UB is not the same as an implementation-defined choice, where the implementation documents its choice, or unspecified behavior, where the standard permits one of several outcomes without requiring documentation. Compilers optimize under the assumption that a well-defined program does not execute UB; therefore, a bug may change behavior at different optimization levels or disappear under a debugger. Sanitizers can detect selected classes of errors in executed paths: AddressSanitizer targets memory errors, UndefinedBehaviorSanitizer instruments selected UB cases, and ThreadSanitizer detects many data races. They do not prove the absence of defects and may not be combined in every toolchain configuration. Warnings, static analysis, fuzzing and code review complement runtime instrumentation.

A strong answer connects the language rule to design decisions, observable behavior and failure modes. The candidate should identify which claims are guaranteed by C++20, which belong to the standard library, and which depend on the compiler, ABI, operating system or runtime. They should not infer a normative guarantee from a single successful execution.

## Code reasoning prompt
```cpp
#include <climits>
#include <iostream>
#include <limits>

int main() {
    int value = INT_MAX;
    if (value == std::numeric_limits<int>::max()) {
        std::cout << "limit reached; refusing increment\n";
        return 0;
    }
    ++value; // guarded: no signed overflow on this path
    std::cout << value << '\n';
}
```

Ask the candidate to explain each relevant operation, state its preconditions, identify what the code does not prove, and propose a test that would catch a realistic defect. If a negative example is discussed, distinguish a compile-time diagnostic from runtime behavior and undefined behavior.

## Follow-up questions
1. How is undefined behavior different from implementation-defined behavior, and why can optimization expose a latent bug?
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
Create three isolated probes: signed overflow, out-of-bounds vector access and use-after-free. Compile with warnings and the relevant sanitizer in a disposable directory. Record which issue each tool detects and which it does not. Then repair each defect by changing the program’s invariant rather than suppressing diagnostics. Compare debug and optimized builds only to demonstrate that UB has no stable expected behavior.

## Source map (review pending)

- [WG21 N4860 — Draft International Standard, Programming Languages — C++](https://isocpp.org/files/papers/N4860.pdf) — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition.

**C++20 clause candidates in N4860:** 6.7.3 Lifetime; 6.9.2 Multi-threaded executions and data races; 7 Expressions and conversion clauses (case-specific UB rules); Annex C compatibility notes where relevant; Annexes are not a substitute for normative clauses.
- [C++ working draft — Annex F [ub] Core undefined behavior](https://eel.is/c++draft/ub) — Annex F [ub] is informative; it indexes core undefined behavior explicitly called out in normative clauses.
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Lifetime rules; the actual normative rule is in the main clauses, not Annex F.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee.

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

- [C++ working draft — Annex F [ub] Core undefined behavior](https://eel.is/c++draft/ub) — Annex F [ub] is informative; it indexes core undefined behavior explicitly called out in normative clauses..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Lifetime rules; the actual normative rule is in the main clauses, not Annex F..


## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [C++ working draft — Annex F [ub] Core undefined behavior](https://eel.is/c++draft/ub) — Annex F [ub] is informative; it indexes core undefined behavior explicitly called out in normative clauses..
- [C++ working draft — [basic.life] Lifetime](https://eel.is/c++draft/basic.life) — [basic.life] Lifetime rules; the actual normative rule is in the main clauses, not Annex F..
