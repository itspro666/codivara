# Functions, linkage and storage duration — C interview guide

## Core question
How are scope, linkage and storage duration different, and how does C pass function arguments?

## Short answer
Scope controls where an identifier can be used; linkage determines whether declarations in different scopes or translation units denote the same entity; storage duration determines an object’s lifetime. C passes every argument by value, including pointer values.

## Detailed answer
Function APIs should specify valid inputs, output behavior, side effects, ownership and failure signaling. A pointer parameter is a copied address value; mutation through it affects the designated object, but rebinding the local pointer does not change the caller pointer. Automatic objects normally end their lifetime when the block exits. Static storage duration lasts for the entire execution. Returning pointers to expired automatic objects is invalid. External linkage requires compatible declarations and a coherent definition strategy.

## Code to reason about
```c
#include <stddef.h>
#include <stdio.h>
static int add_checked(int a, int b, int *out) {
    if (out == NULL) return 0;
    *out = a + b;
    return 1;
}
int main(void) {
    int total = 0;
    if (add_checked(4, 5, &total)) printf("%d\n", total);
    return 0;
}
```

## Follow-up questions
1. Does C have pass-by-reference?
2. Can a static local variable be accessed from another function?
3. What is the difference between static storage duration and internal linkage?
4. Why is returning a pointer to a local array invalid?

## Practical scenario
Design a function that fills a caller-provided buffer. State capacity, required length, truncation behavior, null-pointer handling and whether the function owns or borrows the buffer.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.2.1 Scopes of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Block, file and function scope.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External, internal and no linkage.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Automatic, static, thread and allocated duration.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function parameter type lists and prototypes.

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
