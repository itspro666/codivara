# Undefined behavior, optimization and tooling — C++20 reference

## Learning contract
Recognize undefined behavior, understand why optimizer assumptions matter and build a repeatable diagnostic workflow.

## Language model
Undefined behavior (UB) means the C++ standard imposes no requirements for that execution. Examples include signed integer overflow, out-of-bounds access, dereferencing invalid pointers, accessing objects outside their lifetime and data races. UB is not the same as an implementation-defined choice, where the implementation documents its choice, or unspecified behavior, where the standard permits one of several outcomes without requiring documentation. Compilers optimize under the assumption that a well-defined program does not execute UB; therefore, a bug may change behavior at different optimization levels or disappear under a debugger. Sanitizers can detect selected classes of errors in executed paths: AddressSanitizer targets memory errors, UndefinedBehaviorSanitizer instruments selected UB cases, and ThreadSanitizer detects many data races. They do not prove the absence of defects and may not be combined in every toolchain configuration. Warnings, static analysis, fuzzing and code review complement runtime instrumentation.

## Worked example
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

The example is a focused teaching specimen, not evidence that every edge case or compiler/standard-library combination has been validated. Explain each declaration, lifetime, operation and error path before adapting it. Where a behavior depends on a library or toolchain, name that dependency rather than attributing it to the core language.

## Design and correctness checklist
- State the preconditions and postconditions of each public operation.
- Identify object ownership, lifetime, mutability and invalidation rules.
- Separate compile-time constraints from runtime validation.
- State complexity and resource limits where the topic affects performance.
- Distinguish normative C++20 rules from standard-library contracts and implementation behavior.
- Keep examples minimal enough that one central concept can be reviewed independently.

## Failure modes to investigate
Treating UB as a predictable crash; assuming debug behavior is normative; confusing UB with implementation-defined behavior; suppressing warnings without review; claiming sanitizers prove correctness; and running destructive memory probes outside a disposable process/directory.

## Source map (V75 claim-to-source review completed; independent editorial review pending)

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
