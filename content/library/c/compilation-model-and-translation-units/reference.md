# Compilation model and translation units — C reference

## Core contract
C translation proceeds through preprocessing, translation-unit analysis, translation and linking before program startup. A header supplies declarations and shared type definitions; it should not accidentally define externally linked objects or non-inline functions in multiple translation units. File-scope static gives internal linkage; an ordinary external definition must have one program-wide definition. The linker resolves symbols, not C type safety across independently compiled interfaces.

## Worked example
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\n", add(2, 3)); return 0; }
/* add.c: int add(int a, int b) { return a + b; } */
```

## Why the example works
The prototype lets main.c type-check the call without seeing the implementation. Compile both translation units and link them into one executable. The comment shows the separate definition that belongs in add.c; the lab must create the two files rather than paste both into one translation unit.

## Boundaries and failure modes
Header inclusion is textual preprocessing, not module import. Include guards prevent repeated inclusion within one translation unit but do not solve duplicate external definitions across translation units. ABI details, object format, symbol naming and linker behavior are implementation/toolchain concerns. C17 is the baseline; do not silently rely on C23 features.

## Common mistakes
- Treating #include as a compiled module boundary rather than textual inclusion.
- Defining non-static globals or functions in a header included by many translation units.
- Assuming the linker verifies that independently declared function signatures are semantically compatible.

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
