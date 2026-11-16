# Expressions, operators and control flow — C interview guide

## Core question
Why do operator precedence and evaluation order describe different properties in C?

## Short answer
Precedence and associativity determine how tokens are grouped into an expression. Sequencing rules determine when side effects and value computations occur. Parentheses can change grouping but do not generally sequence operands. Logical && and || provide left-to-right sequencing and short-circuit evaluation.

## Detailed answer
C has a formal expression grammar, but not every operator guarantees left-to-right operand evaluation. The language defines sequence points and, in modern wording, sequenced-before relationships. Modifying a scalar object more than once without an intervening sequence point can cause undefined behavior. Use explicit statements to express order. Short-circuit operators are special: the left operand is evaluated first, and the right operand is conditionally evaluated only when needed.

## Code to reason about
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

## Follow-up questions
1. Does `f() + g()` guarantee which function runs first?
2. What does short-circuit evaluation guarantee?
3. Can parentheses fix unsequenced side effects?
4. What is the difference between `&&` and bitwise `&`?

## Practical scenario
Rewrite a function that currently combines increments and reads in one expression into separate sequenced statements. Add tests for both branches and the boundary input.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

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
