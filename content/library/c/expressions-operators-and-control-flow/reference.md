# Expressions, operators and control flow — C reference

## Core contract
C expressions have precedence, associativity, value category and sequencing rules. Parentheses clarify grouping but do not create sequencing between unsequenced side effects. The logical operators && and || sequence their left operand before the right and short-circuit; the comma operator sequences its left operand before its right. A condition must be reasoned about using both its type conversions and side effects.

## Worked example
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

## Why the example works
The left operand of && is evaluated first. Since value is zero, the right operand is not evaluated, so the division by zero is avoided. The for loop initializes, tests, executes and increments in a defined sequence.

## Boundaries and failure modes
Expressions such as `i = i++ + 1` have undefined behavior in C17 because modifications are unsequenced relative to the read. Operator precedence is not evaluation order. A conditional expression evaluates only one branch; short-circuit behavior should be used deliberately, not as a substitute for clear control flow. Never infer execution order from precedence alone. Avoid multiple modifications of one scalar in a full expression unless sequencing is guaranteed. Division/remainder by zero and signed minimum divided by -1 are undefined. Switch fall-through must be intentional and documented.

## Common mistakes
- Treating precedence as an evaluation-order guarantee.
- Writing multiple unsequenced modifications to the same scalar.
- Assuming every branch of a conditional or logical expression is evaluated.

## Engineering checklist
- State C edition, compiler, target and relevant flags.
- Validate external values and pointer/length contracts.
- Keep ownership and object lifetime explicit.
- Test valid, boundary and invalid cases.
- Preserve exact commands, diagnostics, exit status and source hashes.

## Review prompts
- Which behavior is guaranteed by ISO C?
- Which behavior depends on the implementation or host?
- What defect could remain invisible in one successful run?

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
