# Practical lab — Undefined behavior, optimization and tooling (C++20)

## Outcomes
After completing this lab, the learner should be able to: (1) explain the central contract, (2) implement a small representative program, (3) identify the topic's principal failure modes, and (4) produce reproducible evidence without overstating what a local run proves.

## Prerequisites and environment
Use a disposable project directory and a C++20-conforming compiler. Record `g++ --version` or `clang++ --version`, the standard library, target architecture and operating system. Compile with `-std=c++20 -Wall -Wextra -Wpedantic`; add diagnostic or sanitizer flags only when supported and record them exactly. A compiler's acceptance of a construct does not independently establish conformance to the published C++20 edition.

## Starter specimen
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

## Guided implementation
1. Read the example and write down the invariant or language rule it demonstrates.
2. Build the smallest passing version with the stated C++20 mode. Preserve the command and complete diagnostics.
3. Extend it with this topic-specific exercise: **Create three isolated probes: signed overflow, out-of-bounds vector access and use-after-free. Compile with warnings and the relevant sanitizer in a disposable directory. Record which issue each tool detects and which it does not. Then repair each defect by changing the program’s invariant rather than suppressing diagnostics. Compare debug and optimized builds only to demonstrate that UB has no stable expected behavior.**
4. Keep intentionally ill-formed or undefined-behavior demonstrations in separate files/processes; do not mix them into the passing example.
5. Add assertions or tests for the observable contract rather than for incidental implementation details.
6. Review cleanup, object lifetime, error propagation and resource bounds.
7. Rebuild from a clean directory and compare the evidence.

## Topic-specific test plan
Run clean builds with `-Wall -Wextra -Wpedantic` and selected sanitizer flags supported by the compiler. Include boundary inputs and fuzz a parser or index calculation with bounded input. Preserve exact compiler version, flags, stdout, stderr and exit code. A sanitizer report is actionable evidence; a clean run is not proof that every path is defined.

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
