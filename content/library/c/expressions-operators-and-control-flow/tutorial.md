# Practical lab: Expressions, operators and control flow in C17

## Measurable outcome
Reason about operator grouping, sequencing and branch behavior; remove undefined side-effect patterns.

## Prerequisites
Integer expressions, boolean-like conditions and basic loops.

## Starter example
```c
#include <stdio.h>
int main(void) {
    int value = 0;
    if (value != 0 && 10 / value > 1) {
        puts("unreachable");
    } else {
        puts("short-circuited safely");
    }
    for (int i = 0; i < 3; ++i) printf("%d ", i);
    putchar('\n');
    return 0;
}
```

## Guided procedure
1. Draw the parse tree for mixed arithmetic, comparison and logical operators; add parentheses to make intent explicit.
2. Trace && and || with left operands that are true and false; confirm when the right operand is skipped.
3. Compile a deliberately unsequenced expression with warnings and explain why a warning-free build is not proof of defined behavior.
4. Test zero divisors and boundary values using explicit guards.
5. Review a switch statement for intentional fall-through and exhaustive handling.

## Challenge
Rewrite a function that currently combines increments and reads in one expression into separate sequenced statements. Add tests for both branches and the boundary input.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Expected normal input/build path | Output, exit status and source hash |
| Boundary | Zero, maximum, exact capacity, lifetime or target edge | Diagnostic/result with compiler and target recorded |
| Invalid | Deliberate bad input, compile/link error or allocation/I/O failure | Failure evidence, stderr and cleanup |

## Evidence to capture
- Exact source files and SHA-256 hashes
- Compiler version, target triple, C standard mode and all flags
- Exact compile/link/run commands, stdout, stderr and exit codes
- Test inputs and expected/actual results
- Trusted-runner identity and independent reviewer sign-off; local compilation is not publication approval

## Safety note
Use a disposable working directory and test data. Do not run destructive filesystem or database operations against user data.

## Source sections checked
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Operator precedence, sequencing and expression semantics.
- [WG14 N2176 — 6.8 Statements](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Compound, selection and iteration statements.
- [WG14 N2176 — 6.5.13 Logical AND operator](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Left-to-right evaluation and short-circuit.
- [WG14 N2176 — 6.5.14 Logical OR operator](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Left-to-right evaluation and short-circuit.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
