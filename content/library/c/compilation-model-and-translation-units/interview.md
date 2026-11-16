# Compilation model and translation units — C interview guide

## Core question
What is the difference between a translation unit, a declaration, a definition and a linked program?

## Short answer
A translation unit is the source after preprocessing. A declaration introduces an identifier and its type/linkage; a definition supplies the entity or function body. Multiple translation units are compiled and then linked, with externally linked entities requiring compatible declarations and the required definition count.

## Detailed answer
Preprocessing handles directives and includes before translation. The compiler translates each translation unit independently, while the linker resolves external symbols and constructs the executable or library. Headers usually contain declarations, types, macros and carefully designed inline definitions. Include guards solve repeated inclusion in one translation unit, not duplicate definitions across translation units. Build flags, ABI, linker diagnostics and startup behavior depend on the selected toolchain and target.

## Code to reason about
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\n", add(2, 3)); return 0; }
/* add.c: int add(int a, int b) { return a + b; } */
```

## Follow-up questions
1. Why does an include guard not prevent duplicate symbols across .c files?
2. What does static mean at file scope?
3. Why can a missing prototype be a serious defect?
4. What belongs in a header versus one .c definition?

## Practical scenario
Add a private helper with internal linkage in add.c and show that main.c cannot link against it. Then create a clean Makefile with explicit dependencies and verify a clean rebuild.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases and source-file processing.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External and internal linkage.
- [WG14 N2176 — 6.9 External definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External object and function definitions.
- [GCC — Options controlling the kind of output](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — -E, -S, -c and link-stage behavior.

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
