-- Codivara V45: substantive C17 learning-track drafts; UPDATE-only.
-- Existing DRAFT content and PENDING source rows only. No inserts, deletes, schema changes or publication promotion.
SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compilation model and translation units — C reference', x.content_markdown='# Compilation model and translation units — C reference

## Core contract
C translation proceeds through preprocessing, translation-unit analysis, translation and linking before program startup. A header supplies declarations and shared type definitions; it should not accidentally define externally linked objects or non-inline functions in multiple translation units. File-scope static gives internal linkage; an ordinary external definition must have one program-wide definition. The linker resolves symbols, not C type safety across independently compiled interfaces.

## Worked example
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\\n", add(2, 3)); return 0; }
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='compilation-model-and-translation-units' AND x.slug='compilation-model-and-translation-units-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases and source-file processing', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='compilation-model-and-translation-units-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compilation model and translation units — C tutorial', x.content_markdown='# Practical lab: Compilation model and translation units in C17

## Measurable outcome
Build a two-translation-unit program, explain the role of declarations and definitions, and diagnose a deliberate missing-symbol or duplicate-definition link failure.

## Prerequisites
Basic C syntax, function declarations and command-line use of a compiler.

## Starter example
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\\n", add(2, 3)); return 0; }
/* add.c: int add(int a, int b) { return a + b; } */
```

## Guided procedure
1. Create add.h with an include guard and the function prototype; create add.c with exactly one external definition; create main.c with the call.
2. Compile each .c file separately with -std=c17 -Wall -Wextra -Wpedantic -Werror -c.
3. Link the object files and run the executable; record every command and exit status.
4. Remove add.c from the link command and capture the unresolved-symbol diagnostic.
5. Add a second non-static definition and observe the multiple-definition failure; restore the one-definition design.

## Challenge
Add a private helper with internal linkage in add.c and show that main.c cannot link against it. Then create a clean Makefile with explicit dependencies and verify a clean rebuild.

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
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases and source-file processing.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External and internal linkage.
- [WG14 N2176 — 6.9 External definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External object and function definitions.
- [GCC — Options controlling the kind of output](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — -E, -S, -c and link-stage behavior.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='compilation-model-and-translation-units' AND x.slug='compilation-model-and-translation-units-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases and source-file processing', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='compilation-model-and-translation-units-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Compilation model and translation units — C interview', x.question_text='What is the difference between a translation unit, a declaration, a definition and a linked program?',
    x.short_answer='A translation unit is the source after preprocessing. A declaration introduces an identifier and its type/linkage; a definition supplies the entity or function body. Multiple translation units are compiled and then linked, with externally linked entities requiring compatible declarations and the required definition count.',
    x.detailed_answer='Preprocessing handles directives and includes before translation. The compiler translates each translation unit independently, while the linker resolves external symbols and constructs the executable or library. Headers usually contain declarations, types, macros and carefully designed inline definitions. Include guards solve repeated inclusion in one translation unit, not duplicate definitions across translation units. Build flags, ABI, linker diagnostics and startup behavior depend on the selected toolchain and target.

## Code to reason about
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\\n", add(2, 3)); return 0; }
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\\n", add(2, 3)); return 0; }
/* add.c: int add(int a, int b) { return a + b; } */
```',
    x.follow_up_questions='1. Why does an include guard not prevent duplicate symbols across .c files?
2. What does static mean at file scope?
3. Why can a missing prototype be a serious defect?
4. What belongs in a header versus one .c definition?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='compilation-model-and-translation-units' AND x.slug='compilation-model-and-translation-units-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases and source-file processing', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='compilation-model-and-translation-units-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Types, declarations and conversions — C reference', x.content_markdown='# Types, declarations and conversions — C reference

## Core contract
C declarations bind identifiers to types, storage duration and linkage. Integer promotions and the usual arithmetic conversions determine expression types before operations; signed overflow is undefined, while unsigned arithmetic is modulo the type range. Narrowing conversions can lose information, and the range of plain char and several integer types is implementation-defined. Use <stdint.h> types when exact-width requirements are available and verify their presence on the target.

## Worked example
```c
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    uint8_t small = 250;
    uint8_t wrapped = (uint8_t)(small + 10u);
    int signed_value = -3;
    unsigned int unsigned_value = 1u;
    printf("wrapped=%" PRIu8 " comparison=%d\\n", wrapped,
           signed_value < (int)unsigned_value);
    return 0;
}
```

## Why the example works
The addition is evaluated after integer promotion, then explicitly converted to uint8_t; where uint8_t exists, the result is reduced to its 8-bit unsigned range. The comparison is deliberately kept in signed int domain. The format macro matches the exact-width integer type without assuming its underlying typedef spelling.

## Boundaries and failure modes
Exact-width typedefs are optional when the implementation cannot provide the required representation. Plain char signedness, integer widths and representation are implementation-defined. Converting an out-of-range unsigned value to a signed type is not a portable wraparound technique. Avoid mixing signed and unsigned values in comparisons and sizes. Integer promotions can surprise even small integer types; usual arithmetic conversions may convert a negative signed operand to unsigned. Signed overflow must never be used as a wraparound contract. Record CHAR_BIT, sizeof and compiler target when representation matters.

## Common mistakes
- Assuming every integer type has a fixed width on every C implementation.
- Using signed overflow as a wraparound mechanism.
- Casting before checking whether a value is representable.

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
- [WG14 N2176 — 6.2.5 Types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer types, ranges and representations.
- [WG14 N2176 — 6.3 Conversions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer promotions and usual arithmetic conversions.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Expression type and evaluation rules.
- [WG14 N2176 — 7.20 Integer types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — stdint.h exact-width and limit macros.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='types-declarations-and-conversions' AND x.slug='types-declarations-and-conversions-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.5 Types', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Integer types, ranges and representations', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='types-declarations-and-conversions-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Types, declarations and conversions — C tutorial', x.content_markdown='# Practical lab: Types, declarations and conversions in C17

## Measurable outcome
Predict the type and value of expressions, choose integer types deliberately, and detect unsafe signed/unsigned conversions.

## Prerequisites
Basic declarations, integer literals, operators and printf.

## Starter example
```c
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    uint8_t small = 250;
    uint8_t wrapped = (uint8_t)(small + 10u);
    int signed_value = -3;
    unsigned int unsigned_value = 1u;
    printf("wrapped=%" PRIu8 " comparison=%d\\n", wrapped,
           signed_value < (int)unsigned_value);
    return 0;
}
```

## Guided procedure
1. Compile with -Wconversion -Wsign-conversion in addition to the standard warning set and inspect diagnostics.
2. Print sizeof and limits from <limits.h>/<stdint.h> for the selected target; do not assume a width not guaranteed by the implementation.
3. Compare a signed negative value with an unsigned value and explain the conversion using the usual arithmetic conversions.
4. Test boundary values around UINT8_MAX and INT_MAX using defined operations only.
5. Replace unsafe casts with range checks and document any intentional narrowing.

## Challenge
Write a checked conversion from long to uint16_t that rejects negative and out-of-range values before casting. Test minimum, maximum, one-beyond and negative input.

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
- [WG14 N2176 — 6.2.5 Types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer types, ranges and representations.
- [WG14 N2176 — 6.3 Conversions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer promotions and usual arithmetic conversions.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Expression type and evaluation rules.
- [WG14 N2176 — 7.20 Integer types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — stdint.h exact-width and limit macros.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='types-declarations-and-conversions' AND x.slug='types-declarations-and-conversions-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.5 Types', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Integer types, ranges and representations', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='types-declarations-and-conversions-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Types, declarations and conversions — C interview', x.question_text='How do integer promotions and the usual arithmetic conversions affect mixed signed and unsigned expressions?',
    x.short_answer='Integer types narrower than int are usually promoted before arithmetic. The usual arithmetic conversions then choose a common type; a signed operand may be converted to unsigned, changing comparisons involving negative values. Signed overflow is undefined, while unsigned arithmetic wraps modulo 2 to the type width.',
    x.detailed_answer='Declarations specify object and expression types, but the type of an expression is determined by the language conversion rules. Integer promotions apply to many small integer types. The usual arithmetic conversions select a common real or integer type for binary operators. This can make `-1 < 1u` false on common implementations because -1 converts to a large unsigned value. Explicit casts do not prove range safety; validate before narrowing. Exact-width integer typedefs are available only when supported by the implementation.

## Code to reason about
```c
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    uint8_t small = 250;
    uint8_t wrapped = (uint8_t)(small + 10u);
    int signed_value = -3;
    unsigned int unsigned_value = 1u;
    printf("wrapped=%" PRIu8 " comparison=%d\\n", wrapped,
           signed_value < (int)unsigned_value);
    return 0;
}
```

## Follow-up questions
1. Why can -1 compare greater than 1u?
2. What is the difference between signed overflow and unsigned wraparound?
3. Are uint32_t and uint_fast32_t interchangeable?
4. Why is a cast not a substitute for a range check?

## Practical scenario
Write a checked conversion from long to uint16_t that rejects negative and out-of-range values before casting. Test minimum, maximum, one-beyond and negative input.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.2.5 Types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer types, ranges and representations.
- [WG14 N2176 — 6.3 Conversions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Integer promotions and usual arithmetic conversions.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Expression type and evaluation rules.
- [WG14 N2176 — 7.20 Integer types](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — stdint.h exact-width and limit macros.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    uint8_t small = 250;
    uint8_t wrapped = (uint8_t)(small + 10u);
    int signed_value = -3;
    unsigned int unsigned_value = 1u;
    printf("wrapped=%" PRIu8 " comparison=%d\\n", wrapped,
           signed_value < (int)unsigned_value);
    return 0;
}
```',
    x.follow_up_questions='1. Why can -1 compare greater than 1u?
2. What is the difference between signed overflow and unsigned wraparound?
3. Are uint32_t and uint_fast32_t interchangeable?
4. Why is a cast not a substitute for a range check?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='types-declarations-and-conversions' AND x.slug='types-declarations-and-conversions-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.5 Types', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Integer types, ranges and representations', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='types-declarations-and-conversions-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Expressions, operators and control flow — C reference', x.content_markdown='# Expressions, operators and control flow — C reference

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
    putchar(''\\n'');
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5 Expressions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Operator precedence, sequencing and expression semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='expressions-operators-and-control-flow-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Expressions, operators and control flow — C tutorial', x.content_markdown='# Practical lab: Expressions, operators and control flow in C17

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
    putchar(''\\n'');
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5 Expressions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Operator precedence, sequencing and expression semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='expressions-operators-and-control-flow-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Expressions, operators and control flow — C interview', x.question_text='Why do operator precedence and evaluation order describe different properties in C?',
    x.short_answer='Precedence and associativity determine how tokens are grouped into an expression. Sequencing rules determine when side effects and value computations occur. Parentheses can change grouping but do not generally sequence operands. Logical && and || provide left-to-right sequencing and short-circuit evaluation.',
    x.detailed_answer='C has a formal expression grammar, but not every operator guarantees left-to-right operand evaluation. The language defines sequence points and, in modern wording, sequenced-before relationships. Modifying a scalar object more than once without an intervening sequence point can cause undefined behavior. Use explicit statements to express order. Short-circuit operators are special: the left operand is evaluated first, and the right operand is conditionally evaluated only when needed.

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
    putchar(''\\n'');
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
int main(void) {
    int value = 0;
    if (value != 0 && 10 / value > 1) {
        puts("unreachable");
    } else {
        puts("short-circuited safely");
    }
    for (int i = 0; i < 3; ++i) printf("%d ", i);
    putchar(''\\n'');
    return 0;
}
```',
    x.follow_up_questions='1. Does `f() + g()` guarantee which function runs first?
2. What does short-circuit evaluation guarantee?
3. Can parentheses fix unsequenced side effects?
4. What is the difference between `&&` and bitwise `&`?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5 Expressions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Operator precedence, sequencing and expression semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='expressions-operators-and-control-flow-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, linkage and storage duration — C reference', x.content_markdown='# Functions, linkage and storage duration — C reference

## Core contract
Function declarations establish parameter and return types; a prototype with void in its parameter list states that no arguments are accepted. C passes arguments by value, including pointer values. Objects have automatic, static, thread or allocated storage duration; identifiers have scope and linkage, which are distinct concepts. A pointer returned from a function is valid only if the pointed-to object outlives the use.

## Worked example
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
    if (add_checked(4, 5, &total)) printf("%d\\n", total);
    return 0;
}
```

## Why the example works
The function has internal linkage because it is declared static at file scope. Arguments are copied: the pointer value is passed by value, but dereferencing that copy lets the function update the caller-owned object. The output pointer contract is checked before use.

## Boundaries and failure modes
The example is safe for the shown values, but general signed addition can overflow and must be checked if inputs are unconstrained. Returning the address of an automatic local object creates a dangling pointer. Static local objects persist for the entire program and are shared across calls; they are not automatically thread-safe. Scope says where a name is visible; linkage says whether declarations refer to the same entity; storage duration says how long an object exists. These are not synonyms. A pointer parameter does not mean pass-by-reference: only the pointed-to object is indirectly modified.

## Common mistakes
- Calling pointer parameters pass-by-reference rather than pass-by-value.
- Returning an address to an object whose lifetime has ended.
- Confusing static storage duration with file-scope internal linkage.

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
- [WG14 N2176 — 6.2.1 Scopes of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Block, file and function scope.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External, internal and no linkage.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Automatic, static, thread and allocated duration.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function parameter type lists and prototypes.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='functions-linkage-and-storage-duration' AND x.slug='functions-linkage-and-storage-duration-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.1 Scopes of identifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Block, file and function scope', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='functions-linkage-and-storage-duration-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, linkage and storage duration — C tutorial', x.content_markdown='# Practical lab: Functions, linkage and storage duration in C17

## Measurable outcome
Design function contracts with explicit ownership, lifetime, error and output behavior; distinguish scope, linkage and storage duration.

## Prerequisites
Function prototypes, pointers, block scope and return values.

## Starter example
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
    if (add_checked(4, 5, &total)) printf("%d\\n", total);
    return 0;
}
```

## Guided procedure
1. Add a header declaration and a single definition; compare external and internal linkage.
2. Pass a scalar by value and show that changing the parameter does not change the caller variable.
3. Pass a pointer to caller-owned storage and document nullability and lifetime requirements.
4. Create a deliberately invalid function returning a local address; diagnose it and remove the defect.
5. Add checked arithmetic or a documented precondition to prevent signed overflow in the addition.

## Challenge
Design a function that fills a caller-provided buffer. State capacity, required length, truncation behavior, null-pointer handling and whether the function owns or borrows the buffer.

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
- [WG14 N2176 — 6.2.1 Scopes of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Block, file and function scope.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External, internal and no linkage.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Automatic, static, thread and allocated duration.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function parameter type lists and prototypes.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='functions-linkage-and-storage-duration' AND x.slug='functions-linkage-and-storage-duration-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.1 Scopes of identifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Block, file and function scope', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='functions-linkage-and-storage-duration-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Functions, linkage and storage duration — C interview', x.question_text='How are scope, linkage and storage duration different, and how does C pass function arguments?',
    x.short_answer='Scope controls where an identifier can be used; linkage determines whether declarations in different scopes or translation units denote the same entity; storage duration determines an object’s lifetime. C passes every argument by value, including pointer values.',
    x.detailed_answer='Function APIs should specify valid inputs, output behavior, side effects, ownership and failure signaling. A pointer parameter is a copied address value; mutation through it affects the designated object, but rebinding the local pointer does not change the caller pointer. Automatic objects normally end their lifetime when the block exits. Static storage duration lasts for the entire execution. Returning pointers to expired automatic objects is invalid. External linkage requires compatible declarations and a coherent definition strategy.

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
    if (add_checked(4, 5, &total)) printf("%d\\n", total);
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
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stddef.h>
#include <stdio.h>
static int add_checked(int a, int b, int *out) {
    if (out == NULL) return 0;
    *out = a + b;
    return 1;
}
int main(void) {
    int total = 0;
    if (add_checked(4, 5, &total)) printf("%d\\n", total);
    return 0;
}
```',
    x.follow_up_questions='1. Does C have pass-by-reference?
2. Can a static local variable be accessed from another function?
3. What is the difference between static storage duration and internal linkage?
4. Why is returning a pointer to a local array invalid?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='functions-linkage-and-storage-duration' AND x.slug='functions-linkage-and-storage-duration-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.1 Scopes of identifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Block, file and function scope', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='functions-linkage-and-storage-duration-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Arrays, strings and pointer arithmetic — C reference', x.content_markdown='# Arrays, strings and pointer arithmetic — C reference

## Core contract
An array is a contiguous sequence of elements; in most expressions an array expression is converted to a pointer to its first element, but arrays are not pointers. Pointer arithmetic is defined only within an array object or one past its final element, and the one-past pointer must not be dereferenced. A C string is a character sequence terminated by a null character; its storage must include that terminator.

## Worked example
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\\nlen=%zu\\n", strlen(name));
    return 0;
}
```

## Why the example works
The array-size expression works in the scope where values is an actual array, not a pointer parameter. `values + count` is a valid one-past pointer for comparison and iteration termination; the loop dereferences only pointers before end. The string array has six bytes including the terminating null character.

## Boundaries and failure modes
When an array parameter is declared, it is adjusted to a pointer parameter, so sizeof inside the function yields pointer size. Pointer subtraction is defined only for pointers into the same array object. `strlen` requires a valid null-terminated string and reads until the terminator; missing termination can cause an out-of-bounds read. Never dereference one-past pointers or perform arithmetic beyond the array object. Avoid unbounded string APIs when capacity is not proven. A pointer plus a length is often a clearer interface than relying on sentinel termination alone.

## Common mistakes
- Treating array parameters as preserving the original array length.
- Dereferencing one-past pointers or subtracting unrelated pointers.
- Calling string functions on buffers without a proven null terminator.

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
- [WG14 N2176 — 6.5.2.1 Array subscripting](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array subscripting semantics.
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array-to-pointer conversion and parameter adjustment.
- [WG14 N2176 — 6.5.6 Additive operators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Pointer arithmetic and one-past rule.
- [WG14 N2176 — 7.24 String handling](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — String library contracts.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='arrays-strings-and-pointer-arithmetic' AND x.slug='arrays-strings-and-pointer-arithmetic-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5.2.1 Array subscripting', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Array subscripting semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='arrays-strings-and-pointer-arithmetic-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Arrays, strings and pointer arithmetic — C tutorial', x.content_markdown='# Practical lab: Arrays, strings and pointer arithmetic in C17

## Measurable outcome
Use arrays and pointer ranges without crossing object bounds, and write string code with explicit capacity.

## Prerequisites
Array declarations, pointers, sizeof, size_t and null-terminated strings.

## Starter example
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\\nlen=%zu\\n", strlen(name));
    return 0;
}
```

## Guided procedure
1. Compute an array length only where the object is still an array; compare with sizeof on a function parameter.
2. Iterate using begin/end pointers and verify that end is never dereferenced.
3. Pass a pointer and element count to a function; test zero length and null pointer according to the chosen contract.
4. Allocate a string buffer including its terminator and test exact-fit and too-small capacities.
5. Use compiler warnings and AddressSanitizer in a local test build when available; preserve the sanitizer output.

## Challenge
Implement a bounded string-copy helper that accepts destination capacity, always terminates when capacity is nonzero, and reports truncation. Test empty input, exact fit, truncation and zero capacity.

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
- [WG14 N2176 — 6.5.2.1 Array subscripting](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array subscripting semantics.
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array-to-pointer conversion and parameter adjustment.
- [WG14 N2176 — 6.5.6 Additive operators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Pointer arithmetic and one-past rule.
- [WG14 N2176 — 7.24 String handling](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — String library contracts.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='arrays-strings-and-pointer-arithmetic' AND x.slug='arrays-strings-and-pointer-arithmetic-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5.2.1 Array subscripting', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Array subscripting semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='arrays-strings-and-pointer-arithmetic-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Arrays, strings and pointer arithmetic — C interview', x.question_text='Why are arrays and pointers related in C but not interchangeable?',
    x.short_answer='An array is an object containing a fixed number of contiguous elements. In most expressions it converts to a pointer to its first element, but it retains array type in contexts such as sizeof and unary &. A pointer is a separate object that stores an address.',
    x.detailed_answer='Array-to-pointer conversion explains many C interfaces, but does not erase the array’s object bounds. Function parameters written with array syntax are adjusted to pointer types. Pointer arithmetic must stay within the same array object or one past it; dereferencing one past is undefined. Strings add a convention: a null terminator marks the end, so all operations require a valid terminator within accessible storage. Pass lengths and capacities explicitly when possible.

## Code to reason about
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\\nlen=%zu\\n", strlen(name));
    return 0;
}
```

## Follow-up questions
1. Why does sizeof behave differently inside a function parameter?
2. Is a one-past pointer valid to compare or dereference?
3. What is the difference between a character array and a string?
4. Why must a destination capacity include space for the null terminator?

## Practical scenario
Implement a bounded string-copy helper that accepts destination capacity, always terminates when capacity is nonzero, and reports truncation. Test empty input, exact fit, truncation and zero capacity.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.5.2.1 Array subscripting](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array subscripting semantics.
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array-to-pointer conversion and parameter adjustment.
- [WG14 N2176 — 6.5.6 Additive operators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Pointer arithmetic and one-past rule.
- [WG14 N2176 — 7.24 String handling](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — String library contracts.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\\nlen=%zu\\n", strlen(name));
    return 0;
}
```',
    x.follow_up_questions='1. Why does sizeof behave differently inside a function parameter?
2. Is a one-past pointer valid to compare or dereference?
3. What is the difference between a character array and a string?
4. Why must a destination capacity include space for the null terminator?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='arrays-strings-and-pointer-arithmetic' AND x.slug='arrays-strings-and-pointer-arithmetic-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.5.2.1 Array subscripting', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Array subscripting semantics', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='arrays-strings-and-pointer-arithmetic-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Structs, unions, enums and bit-fields — C reference', x.content_markdown='# Structs, unions, enums and bit-fields — C reference

## Core contract
Structures group named members, each with its own storage; unions provide overlapping storage where at most one stored member representation is generally active for portable reasoning. Enumerations define integer constants and an implementation-selected compatible integer type. Bit-field allocation order, storage unit and alignment are implementation-defined, so bit-fields are not a portable wire-format specification.

## Worked example
```c
#include <stdio.h>
enum OrderState { ORDER_NEW, ORDER_PAID, ORDER_CANCELLED };
struct Order { unsigned id; enum OrderState state; double total; };
union Payload { unsigned number; unsigned char bytes[sizeof(unsigned)]; };
int main(void) {
    struct Order order = { .id = 7u, .state = ORDER_PAID, .total = 19.50 };
    union Payload payload = { .number = 0x1234u };
    const unsigned char *raw = (const unsigned char *)&payload.number;
    printf("%u %d %.2f first-byte=%u\\n", order.id, order.state,
           order.total, (unsigned)raw[0]);
    return 0;
}
```

## Why the example works
The designated initializers make member intent explicit. The union is initialized through number; reading the character-array member inspects the object representation, which is permitted through a character type, but the byte value and endianness are implementation-dependent and must not be asserted as portable.

## Boundaries and failure modes
Padding bytes can exist in structures and object representations are not stable serialization formats. Enum values can be converted from integers that do not name enumerators; validate external values. Do not assume union type-punning has the same guarantees as character access. Bit-field signedness and allocation details are implementation-defined. Use structs for named data, enums for validated state labels, and unions only with an explicit active-member protocol. Serialize fields explicitly rather than dumping raw struct bytes.

## Common mistakes
- Assuming struct members have no padding or stable cross-platform offsets.
- Assuming a union automatically tracks which member is active.
- Using bit-fields as a portable external binary format.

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
- [WG14 N2176 — 6.7.2.1 Structure and union specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Structure, union, padding and bit-field rules.
- [WG14 N2176 — 6.7.2.2 Enumeration specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Enumeration constants and compatible integer type.
- [WG14 N2176 — 6.7.9 Initialization](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Aggregate and designated initialization.
- [WG14 N2176 — 6.5.3.4 sizeof and _Alignof](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Object size and alignment operators.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='structs-unions-enums-and-bit-fields' AND x.slug='structs-unions-enums-and-bit-fields-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.7.2.1 Structure and union specifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Structure, union, padding and bit-field rules', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='structs-unions-enums-and-bit-fields-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Structs, unions, enums and bit-fields — C tutorial', x.content_markdown='# Practical lab: Structs, unions, enums and bit-fields in C17

## Measurable outcome
Model a record with a struct and enum, and explain why raw memory layout is not a portable protocol.

## Prerequisites
Struct declarations, initialization, enum constants and integer types.

## Starter example
```c
#include <stdio.h>
enum OrderState { ORDER_NEW, ORDER_PAID, ORDER_CANCELLED };
struct Order { unsigned id; enum OrderState state; double total; };
union Payload { unsigned number; unsigned char bytes[sizeof(unsigned)]; };
int main(void) {
    struct Order order = { .id = 7u, .state = ORDER_PAID, .total = 19.50 };
    union Payload payload = { .number = 0x1234u };
    const unsigned char *raw = (const unsigned char *)&payload.number;
    printf("%u %d %.2f first-byte=%u\\n", order.id, order.state,
           order.total, (unsigned)raw[0]);
    return 0;
}
```

## Guided procedure
1. Add an enum validation function for values received from an external source.
2. Use designated initializers and demonstrate omitted members receive zero initialization in the aggregate case.
3. Inspect sizeof and offsetof for a struct, then explain why these values are target-specific.
4. Create a union with an explicit tag field and ensure reads follow the active tag.
5. Replace raw struct fwrite serialization with explicit field-by-field encoding.

## Challenge
Design a network message with explicit-width integer fields, byte-order conversion and versioning. Explain why neither bit-fields nor writing a struct directly to disk is a portable encoding.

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
- [WG14 N2176 — 6.7.2.1 Structure and union specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Structure, union, padding and bit-field rules.
- [WG14 N2176 — 6.7.2.2 Enumeration specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Enumeration constants and compatible integer type.
- [WG14 N2176 — 6.7.9 Initialization](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Aggregate and designated initialization.
- [WG14 N2176 — 6.5.3.4 sizeof and _Alignof](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Object size and alignment operators.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='structs-unions-enums-and-bit-fields' AND x.slug='structs-unions-enums-and-bit-fields-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.7.2.1 Structure and union specifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Structure, union, padding and bit-field rules', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='structs-unions-enums-and-bit-fields-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Structs, unions, enums and bit-fields — C interview', x.question_text='Why should C structures and bit-fields not be treated as portable serialized wire formats?',
    x.short_answer='Compilers may insert padding, align members differently and choose implementation-defined bit-field layout. Endianness and integer representation also affect raw bytes. Portable serialization requires explicit field encoding, widths, byte order and versioning.',
    x.detailed_answer='Structures provide a source-level aggregate contract, not a fixed cross-platform byte layout. Unions overlap storage and require a protocol for which member is meaningful. Enums are integer types with named constants, but untrusted integer values still need validation. Bit-field layout is implementation-defined. `offsetof`, sizeof and static assertions help document a particular ABI but do not make it universal.

## Code to reason about
```c
#include <stdio.h>
enum OrderState { ORDER_NEW, ORDER_PAID, ORDER_CANCELLED };
struct Order { unsigned id; enum OrderState state; double total; };
union Payload { unsigned number; unsigned char bytes[sizeof(unsigned)]; };
int main(void) {
    struct Order order = { .id = 7u, .state = ORDER_PAID, .total = 19.50 };
    union Payload payload = { .number = 0x1234u };
    const unsigned char *raw = (const unsigned char *)&payload.number;
    printf("%u %d %.2f first-byte=%u\\n", order.id, order.state,
           order.total, (unsigned)raw[0]);
    return 0;
}
```

## Follow-up questions
1. Can a struct contain padding?
2. What does a union guarantee about storage?
3. Can an enum object contain a value not listed as an enumerator?
4. Why are bit-fields risky for hardware registers or network protocols?

## Practical scenario
Design a network message with explicit-width integer fields, byte-order conversion and versioning. Explain why neither bit-fields nor writing a struct directly to disk is a portable encoding.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.7.2.1 Structure and union specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Structure, union, padding and bit-field rules.
- [WG14 N2176 — 6.7.2.2 Enumeration specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Enumeration constants and compatible integer type.
- [WG14 N2176 — 6.7.9 Initialization](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Aggregate and designated initialization.
- [WG14 N2176 — 6.5.3.4 sizeof and _Alignof](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Object size and alignment operators.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
enum OrderState { ORDER_NEW, ORDER_PAID, ORDER_CANCELLED };
struct Order { unsigned id; enum OrderState state; double total; };
union Payload { unsigned number; unsigned char bytes[sizeof(unsigned)]; };
int main(void) {
    struct Order order = { .id = 7u, .state = ORDER_PAID, .total = 19.50 };
    union Payload payload = { .number = 0x1234u };
    const unsigned char *raw = (const unsigned char *)&payload.number;
    printf("%u %d %.2f first-byte=%u\\n", order.id, order.state,
           order.total, (unsigned)raw[0]);
    return 0;
}
```',
    x.follow_up_questions='1. Can a struct contain padding?
2. What does a union guarantee about storage?
3. Can an enum object contain a value not listed as an enumerator?
4. Why are bit-fields risky for hardware registers or network protocols?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='structs-unions-enums-and-bit-fields' AND x.slug='structs-unions-enums-and-bit-fields-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.7.2.1 Structure and union specifiers', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Structure, union, padding and bit-field rules', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='structs-unions-enums-and-bit-fields-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Dynamic allocation and object lifetime — C reference', x.content_markdown='# Dynamic allocation and object lifetime — C reference

## Core contract
The allocation functions in stdlib.h return suitably aligned storage or a null pointer on failure. Allocated storage has a lifetime that ends when it is released with free or reallocated according to realloc rules. Every successful allocation needs a clear owner and release path. Access after free, double free, invalid free and out-of-bounds access are undefined behavior.

## Worked example
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    size_t count = 4;
    int *items = malloc(count * sizeof *items);
    if (items == NULL) return EXIT_FAILURE;
    for (size_t i = 0; i < count; ++i) items[i] = (int)(i * 10u);
    for (size_t i = 0; i < count; ++i) printf("%d ", items[i]);
    putchar(''\\n'');
    free(items);
    items = NULL;
    return EXIT_SUCCESS;
}
```

## Why the example works
The allocation size is expressed as count times the pointed-to element size, and failure is checked before dereference. The loops stay within [0,count). free ends the allocation lifetime; assigning NULL prevents accidental reuse through this particular variable, but does not repair aliases elsewhere.

## Boundaries and failure modes
For attacker-controlled counts, multiplication can overflow size_t before allocation; check count against SIZE_MAX / sizeof *items. realloc failure leaves the original allocation valid, so assign to a temporary pointer. A freed pointer value must not be dereferenced or freed again. Ownership is a program design rule, not enforced by the C type system. Allocation success, size arithmetic, ownership, aliasing and cleanup must be considered together. Use a single cleanup path for multiple resources and document whether functions borrow or take ownership.

## Common mistakes
- Assigning realloc directly to the only owning pointer.
- Calculating allocation sizes without overflow checks.
- Assuming nulling one pointer invalidates all aliases.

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
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Allocated storage duration and lifetime.
- [WG14 N2176 — 7.22.3 Memory management functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — malloc, calloc, realloc and free contracts.
- [WG14 N2176 — 7.22.3.5 The realloc function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Reallocation success and failure behavior.
- [CERT C — MEM31-C](https://wiki.sei.cmu.edu/confluence/display/c/MEM31-C.+Free+dynamically+allocated+memory+when+no+longer+needed) — Release dynamically allocated memory when no longer needed.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='dynamic-allocation-and-object-lifetime' AND x.slug='dynamic-allocation-and-object-lifetime-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.4 Storage durations of objects', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Allocated storage duration and lifetime', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='dynamic-allocation-and-object-lifetime-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Dynamic allocation and object lifetime — C tutorial', x.content_markdown='# Practical lab: Dynamic allocation and object lifetime in C17

## Measurable outcome
Allocate and release dynamic storage safely, including allocation failure and size-overflow checks.

## Prerequisites
Pointers, size_t, malloc/free and conditional branches.

## Starter example
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    size_t count = 4;
    int *items = malloc(count * sizeof *items);
    if (items == NULL) return EXIT_FAILURE;
    for (size_t i = 0; i < count; ++i) items[i] = (int)(i * 10u);
    for (size_t i = 0; i < count; ++i) printf("%d ", items[i]);
    putchar(''\\n'');
    free(items);
    items = NULL;
    return EXIT_SUCCESS;
}
```

## Guided procedure
1. Add a guard `count > SIZE_MAX / sizeof *items` before multiplication.
2. Simulate allocation failure through an injectable allocator or test seam and confirm the error path.
3. Use a temporary pointer for realloc and preserve the original allocation on failure.
4. Run a local AddressSanitizer/UndefinedBehaviorSanitizer build when supported; capture exact compiler and flags.
5. Review all exits to prove every owned allocation is released exactly once.

## Challenge
Implement a growable integer buffer with capacity checks, safe realloc handling, append failure reporting and a single destroy function. Test empty, growth, overflow rejection and allocation failure.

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
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Allocated storage duration and lifetime.
- [WG14 N2176 — 7.22.3 Memory management functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — malloc, calloc, realloc and free contracts.
- [WG14 N2176 — 7.22.3.5 The realloc function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Reallocation success and failure behavior.
- [CERT C — MEM31-C](https://wiki.sei.cmu.edu/confluence/display/c/MEM31-C.+Free+dynamically+allocated+memory+when+no+longer+needed) — Release dynamically allocated memory when no longer needed.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='dynamic-allocation-and-object-lifetime' AND x.slug='dynamic-allocation-and-object-lifetime-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.4 Storage durations of objects', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Allocated storage duration and lifetime', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='dynamic-allocation-and-object-lifetime-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Dynamic allocation and object lifetime — C interview', x.question_text='Why should realloc be assigned to a temporary pointer, and what ownership invariants should surround malloc/free?',
    x.short_answer='realloc can fail and return NULL while leaving the original allocation valid. Assigning directly to the only owning pointer would lose the address and leak the original block. Ownership requires exactly one clear release responsibility, no use after free and no double free.',
    x.detailed_answer='C allocation APIs operate on raw storage and do not track ownership or object aliases. Validate multiplication before calculating byte counts, check every allocation result, and keep the old pointer until realloc succeeds. A successful realloc may move the block, invalidating old aliases. Functions should document whether they borrow, mutate or consume ownership. Cleanup should cover all error exits; sanitizers can detect many memory errors but do not prove correctness.

## Code to reason about
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    size_t count = 4;
    int *items = malloc(count * sizeof *items);
    if (items == NULL) return EXIT_FAILURE;
    for (size_t i = 0; i < count; ++i) items[i] = (int)(i * 10u);
    for (size_t i = 0; i < count; ++i) printf("%d ", items[i]);
    putchar(''\\n'');
    free(items);
    items = NULL;
    return EXIT_SUCCESS;
}
```

## Follow-up questions
1. What happens to the original block when realloc fails?
2. Why can count * sizeof(T) overflow?
3. Does setting one pointer to NULL invalidate other aliases?
4. What is the difference between a memory leak and use-after-free?

## Practical scenario
Implement a growable integer buffer with capacity checks, safe realloc handling, append failure reporting and a single destroy function. Test empty, growth, overflow rejection and allocation failure.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Allocated storage duration and lifetime.
- [WG14 N2176 — 7.22.3 Memory management functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — malloc, calloc, realloc and free contracts.
- [WG14 N2176 — 7.22.3.5 The realloc function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Reallocation success and failure behavior.
- [CERT C — MEM31-C](https://wiki.sei.cmu.edu/confluence/display/c/MEM31-C.+Free+dynamically+allocated+memory+when+no+longer+needed) — Release dynamically allocated memory when no longer needed.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    size_t count = 4;
    int *items = malloc(count * sizeof *items);
    if (items == NULL) return EXIT_FAILURE;
    for (size_t i = 0; i < count; ++i) items[i] = (int)(i * 10u);
    for (size_t i = 0; i < count; ++i) printf("%d ", items[i]);
    putchar(''\\n'');
    free(items);
    items = NULL;
    return EXIT_SUCCESS;
}
```',
    x.follow_up_questions='1. What happens to the original block when realloc fails?
2. Why can count * sizeof(T) overflow?
3. Does setting one pointer to NULL invalidate other aliases?
4. What is the difference between a memory leak and use-after-free?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='dynamic-allocation-and-object-lifetime' AND x.slug='dynamic-allocation-and-object-lifetime-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.2.4 Storage durations of objects', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Allocated storage duration and lifetime', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='dynamic-allocation-and-object-lifetime-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Preprocessor, headers and macros — C reference', x.content_markdown='# Preprocessor, headers and macros — C reference

## Core contract
The preprocessor performs directive processing before the compiler parses C declarations and statements. Object-like and function-like macros perform token substitution, not typed function calls. Parenthesize macro parameters and the full replacement expression, but prefer inline functions or constants when type checking and single evaluation matter. Include guards prevent repeated inclusion within a translation unit.

## Worked example
```c
#include <stdio.h>
#define SQUARE(x) ((x) * (x))
static inline int square_int(int value) { return value * value; }
int main(void) {
    int n = 4;
    printf("macro=%d function=%d\\n", SQUARE(n), square_int(n));
    return 0;
}
```

## Why the example works
The macro is safe for this simple argument because n has no side effects and the replacement is fully parenthesized. The inline function evaluates its argument once and has a declared parameter type. The function still needs a range contract if multiplication could overflow.

## Boundaries and failure modes
`SQUARE(i++)` evaluates the argument twice and causes undefined behavior due to unsequenced modifications. Macros do not obey C scope/type rules in the same way as declarations. Include guards do not prevent duplicate definitions across different translation units. Use macros for conditional compilation, token-level facilities and include guards; use inline functions for ordinary computation. Avoid macro arguments with side effects and keep macros namespaced.

## Common mistakes
- Assuming macros are typed functions.
- Passing expressions with side effects to macros that evaluate arguments more than once.
- Putting ordinary external function definitions in widely included headers.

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
- [WG14 N2176 — 6.10 Preprocessing directives](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Macro replacement, conditional inclusion and include directives.
- [WG14 N2176 — 6.10.3 Macro replacement](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function-like macro argument substitution.
- [WG14 N2176 — 6.7.4 Function specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — inline function specifier.
- [GCC — Preprocessor Options](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html) — -E and include-path/preprocessor controls.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='preprocessor-headers-and-macros' AND x.slug='preprocessor-headers-and-macros-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.10 Preprocessing directives', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Macro replacement, conditional inclusion and include directives', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='preprocessor-headers-and-macros-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Preprocessor, headers and macros — C tutorial', x.content_markdown='# Practical lab: Preprocessor, headers and macros in C17

## Measurable outcome
Write safe include guards and distinguish token substitution from typed function behavior.

## Prerequisites
Basic C expressions, function declarations and #include.

## Starter example
```c
#include <stdio.h>
#define SQUARE(x) ((x) * (x))
static inline int square_int(int value) { return value * value; }
int main(void) {
    int n = 4;
    printf("macro=%d function=%d\\n", SQUARE(n), square_int(n));
    return 0;
}
```

## Guided procedure
1. Run the preprocessor with -E and inspect the expanded output.
2. Add an include guard to a header and include it twice in one translation unit.
3. Demonstrate why a macro that evaluates its argument twice is unsafe with a side-effecting argument; do not rely on its output.
4. Replace the macro with an inline function and compare diagnostics and call behavior.
5. Use #if defined to select a platform-specific implementation and document the macro source.

## Challenge
Create a header with include guards, a public declaration and a feature-test macro. Ensure the header can be included from two separate source files without duplicate external definitions.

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
- [WG14 N2176 — 6.10 Preprocessing directives](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Macro replacement, conditional inclusion and include directives.
- [WG14 N2176 — 6.10.3 Macro replacement](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function-like macro argument substitution.
- [WG14 N2176 — 6.7.4 Function specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — inline function specifier.
- [GCC — Preprocessor Options](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html) — -E and include-path/preprocessor controls.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='preprocessor-headers-and-macros' AND x.slug='preprocessor-headers-and-macros-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.10 Preprocessing directives', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Macro replacement, conditional inclusion and include directives', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='preprocessor-headers-and-macros-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Preprocessor, headers and macros — C interview', x.question_text='Why can a function-like macro behave differently from an inline function even when their expressions look identical?',
    x.short_answer='A macro substitutes tokens and may evaluate an argument multiple times without type checking. An inline function has typed parameters and evaluates each argument once before entering the function.',
    x.detailed_answer='Macro expansion is lexical and occurs before ordinary semantic analysis. Parentheses reduce precedence surprises but cannot prevent repeated evaluation. Use `do { ... } while (0)` for statement-like macros only when a macro is justified, and avoid side effects in arguments. Include guards protect against repeated inclusion in a translation unit; external definitions still belong in one implementation file or a standards-compliant inline design.

## Code to reason about
```c
#include <stdio.h>
#define SQUARE(x) ((x) * (x))
static inline int square_int(int value) { return value * value; }
int main(void) {
    int n = 4;
    printf("macro=%d function=%d\\n", SQUARE(n), square_int(n));
    return 0;
}
```

## Follow-up questions
1. What does the preprocessor do before compilation?
2. Why is `SQUARE(i++)` unsafe?
3. What problem does `do { ... } while (0)` solve?
4. Do include guards prevent duplicate linker symbols?

## Practical scenario
Create a header with include guards, a public declaration and a feature-test macro. Ensure the header can be included from two separate source files without duplicate external definitions.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.10 Preprocessing directives](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Macro replacement, conditional inclusion and include directives.
- [WG14 N2176 — 6.10.3 Macro replacement](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function-like macro argument substitution.
- [WG14 N2176 — 6.7.4 Function specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — inline function specifier.
- [GCC — Preprocessor Options](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html) — -E and include-path/preprocessor controls.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
#define SQUARE(x) ((x) * (x))
static inline int square_int(int value) { return value * value; }
int main(void) {
    int n = 4;
    printf("macro=%d function=%d\\n", SQUARE(n), square_int(n));
    return 0;
}
```',
    x.follow_up_questions='1. What does the preprocessor do before compilation?
2. Why is `SQUARE(i++)` unsafe?
3. What problem does `do { ... } while (0)` solve?
4. Do include guards prevent duplicate linker symbols?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='preprocessor-headers-and-macros' AND x.slug='preprocessor-headers-and-macros-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.10 Preprocessing directives', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Macro replacement, conditional inclusion and include directives', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='preprocessor-headers-and-macros-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='File I/O and standard library — C reference', x.content_markdown='# File I/O and standard library — C reference

## Core contract
The C standard library exposes streams through FILE pointers. fopen can fail and returns a null pointer; formatted and binary I/O functions return status information that must be checked. Text and binary stream behavior can differ by implementation. Input parsing should distinguish end-of-file from conversion failure and should validate ranges before converting parsed values to narrower types.

## Worked example
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const char *path = "codivara-lab.txt";
    FILE *file = fopen(path, "w");
    if (file == NULL) { perror("fopen"); return EXIT_FAILURE; }
    if (fprintf(file, "%s %d\\n", "items", 3) < 0) {
        perror("fprintf"); fclose(file); return EXIT_FAILURE;
    }
    if (fclose(file) == EOF) { perror("fclose"); return EXIT_FAILURE; }
    return EXIT_SUCCESS;
}
```

## Why the example works
The program checks open, write and close results. Checking fclose matters because buffered output errors can surface during flush/close. The file is created in the current working directory, so the lab must use a disposable directory and remove the generated file after evidence capture.

## Boundaries and failure modes
Paths, permissions, encodings, newline translation, file locking and durability are host/environment concerns. `fscanf` can leave unread input and is often a poor choice for robust line parsing. Never assume a successful fprintf means data is durably stored on physical media; stdio buffering and filesystem semantics matter. Check every I/O result, define the file format and encoding, use bounded parsing and treat path/permission failures as normal outcomes.

## Common mistakes
- Ignoring fclose errors after buffered writes.
- Using unbounded input or assuming every line fits a fixed buffer.
- Treating ISO C file streams as a guarantee of filesystem durability.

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
- [WG14 N2176 — 7.21 Input/output](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Streams, buffering, formatted and file I/O.
- [WG14 N2176 — 7.21.5.3 The fopen function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Opening streams and failure result.
- [WG14 N2176 — 7.21.5.1 The fclose function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Flush/close behavior and EOF result.
- [WG14 N2176 — 7.22.1 Numeric conversion functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — strtol conversion and range handling.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='file-i-o-and-standard-library' AND x.slug='file-i-o-and-standard-library-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 7.21 Input/output', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Streams, buffering, formatted and file I/O', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='file-i-o-and-standard-library-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='File I/O and standard library — C tutorial', x.content_markdown='# Practical lab: File I/O and standard library in C17

## Measurable outcome
Write a file with checked error handling and design a parser that rejects malformed or out-of-range records.

## Prerequisites
Pointers, FILE streams, return codes and basic filesystem use.

## Starter example
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const char *path = "codivara-lab.txt";
    FILE *file = fopen(path, "w");
    if (file == NULL) { perror("fopen"); return EXIT_FAILURE; }
    if (fprintf(file, "%s %d\\n", "items", 3) < 0) {
        perror("fprintf"); fclose(file); return EXIT_FAILURE;
    }
    if (fclose(file) == EOF) { perror("fclose"); return EXIT_FAILURE; }
    return EXIT_SUCCESS;
}
```

## Guided procedure
1. Run in a temporary directory and record the working directory and file permissions.
2. Force an invalid path or permission failure and verify fopen handling.
3. Check fprintf and fclose return values; explain why close can report buffered write errors.
4. Read lines with fgets into a bounded buffer and parse fields with strtol, checking end pointers and ERANGE.
5. Test missing fields, extra characters, overlong lines, empty files and malformed numeric values.

## Challenge
Build a line-oriented import tool that reads an integer and label per record. Reject overflow, trailing garbage, overlong lines and duplicate IDs; report line numbers without leaking resources.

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
- [WG14 N2176 — 7.21 Input/output](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Streams, buffering, formatted and file I/O.
- [WG14 N2176 — 7.21.5.3 The fopen function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Opening streams and failure result.
- [WG14 N2176 — 7.21.5.1 The fclose function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Flush/close behavior and EOF result.
- [WG14 N2176 — 7.22.1 Numeric conversion functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — strtol conversion and range handling.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='file-i-o-and-standard-library' AND x.slug='file-i-o-and-standard-library-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 7.21 Input/output', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Streams, buffering, formatted and file I/O', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='file-i-o-and-standard-library-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='File I/O and standard library — C interview', x.question_text='Why must robust C file I/O check fclose as well as fopen and fprintf?',
    x.short_answer='Buffered output may not be written to the underlying stream until flush or close. A write error can therefore be reported by fclose even when fprintf appeared to succeed. Each operation’s return value is part of the I/O contract.',
    x.detailed_answer='Standard I/O streams buffer data and abstract host files, but they do not guarantee that all writes succeed. Check fopen, read/write operations, flush and close. For parsing, read bounded records first and use conversion functions such as strtol with errno, end-pointer and range checks. Define whether the format is text or binary, specify encoding and delimiters, and handle partial records and I/O errors. Filesystem permissions, path syntax and durability are not fully specified by ISO C.

## Code to reason about
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const char *path = "codivara-lab.txt";
    FILE *file = fopen(path, "w");
    if (file == NULL) { perror("fopen"); return EXIT_FAILURE; }
    if (fprintf(file, "%s %d\\n", "items", 3) < 0) {
        perror("fprintf"); fclose(file); return EXIT_FAILURE;
    }
    if (fclose(file) == EOF) { perror("fclose"); return EXIT_FAILURE; }
    return EXIT_SUCCESS;
}
```

## Follow-up questions
1. Why is fgets often safer than an unbounded line read?
2. What do errno, endptr and ERANGE tell you for strtol?
3. Can fclose report a write failure?
4. Does fflush guarantee durable storage?

## Practical scenario
Build a line-oriented import tool that reads an integer and label per record. Reject overflow, trailing garbage, overlong lines and duplicate IDs; report line numbers without leaking resources.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 7.21 Input/output](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Streams, buffering, formatted and file I/O.
- [WG14 N2176 — 7.21.5.3 The fopen function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Opening streams and failure result.
- [WG14 N2176 — 7.21.5.1 The fclose function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Flush/close behavior and EOF result.
- [WG14 N2176 — 7.22.1 Numeric conversion functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — strtol conversion and range handling.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const char *path = "codivara-lab.txt";
    FILE *file = fopen(path, "w");
    if (file == NULL) { perror("fopen"); return EXIT_FAILURE; }
    if (fprintf(file, "%s %d\\n", "items", 3) < 0) {
        perror("fprintf"); fclose(file); return EXIT_FAILURE;
    }
    if (fclose(file) == EOF) { perror("fclose"); return EXIT_FAILURE; }
    return EXIT_SUCCESS;
}
```',
    x.follow_up_questions='1. Why is fgets often safer than an unbounded line read?
2. What do errno, endptr and ERANGE tell you for strtol?
3. Can fclose report a write failure?
4. Does fflush guarantee durable storage?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='file-i-o-and-standard-library' AND x.slug='file-i-o-and-standard-library-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 7.21 Input/output', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Streams, buffering, formatted and file I/O', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='file-i-o-and-standard-library-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Undefined behavior, alignment and portability — C reference', x.content_markdown='# Undefined behavior, alignment and portability — C reference

## Core contract
Undefined behavior means the C standard imposes no requirements on the operation; a compiler may optimize under the assumption that undefined behavior does not occur. Misaligned pointer conversions and dereferences, out-of-bounds access, invalid shifts, signed overflow and use-after-lifetime are common hazards. Portability requires separating ISO C guarantees from implementation-defined choices and environment behavior.

## Worked example
```c
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    unsigned int value = 1u;
    unsigned int bits = (unsigned int)(sizeof value * CHAR_BIT);
    if (bits > 1u) {
        unsigned int top_bit = value << (bits - 1u);
        printf("bits=%u top=%u\\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\\n", CHAR_BIT, sizeof value);
    return 0;
}
```

## Why the example works
The shift count is strictly less than the width of the promoted left operand and the left operand is unsigned. The example reports target properties rather than assuming 8-bit bytes or a fixed int width. It is a probe, not a portable requirement that all targets have the same values.

## Boundaries and failure modes
Compiler warnings and sanitizers can expose defects but cannot prove absence of undefined behavior. Alignment requirements are implementation-dependent for types; converting an arbitrary byte pointer to a more strictly aligned pointer and dereferencing it may be invalid. C23 changes some language details, so examples must state their selected edition. Never use observed behavior from one build as evidence that undefined behavior is safe. Use memcpy for representation transfers when appropriate, check shifts and arithmetic bounds, and record ABI and compiler target for representation-sensitive code.

## Common mistakes
- Treating one compiler’s observed result as a language guarantee.
- Assuming sanitizers prove the absence of all undefined behavior.
- Casting arbitrary byte addresses to typed pointers without alignment and effective-type analysis.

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
- [WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Implementation-defined, undefined and unspecified behavior.
- [WG14 N2176 — 6.2.8 Alignment of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Alignment requirements.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Effective type, pointer and arithmetic constraints.
- [WG14 N2176 — Annex J.2 Undefined behavior](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Illustrative undefined-behavior cases.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — AddressSanitizer and UndefinedBehaviorSanitizer options.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='undefined-behavior-alignment-and-portability' AND x.slug='undefined-behavior-alignment-and-portability-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Implementation-defined, undefined and unspecified behavior', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='undefined-behavior-alignment-and-portability-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Undefined behavior, alignment and portability — C tutorial', x.content_markdown='# Practical lab: Undefined behavior, alignment and portability in C17

## Measurable outcome
Identify undefined behavior and implementation-defined behavior, then redesign code around defined operations and explicit target assumptions.

## Prerequisites
Integer ranges, pointers, sizeof, alignment and compiler diagnostics.

## Starter example
```c
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    unsigned int value = 1u;
    unsigned int bits = (unsigned int)(sizeof value * CHAR_BIT);
    if (bits > 1u) {
        unsigned int top_bit = value << (bits - 1u);
        printf("bits=%u top=%u\\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\\n", CHAR_BIT, sizeof value);
    return 0;
}
```

## Guided procedure
1. Compile with -Wall -Wextra -Wpedantic and add -fsanitize=address,undefined in a disposable local test build when supported.
2. Review signed arithmetic, shifts, pointer bounds, alignment and object lifetime in a supplied sample.
3. Replace unaligned typed loads from byte buffers with memcpy into a properly aligned object, then validate representation assumptions.
4. Record CHAR_BIT, sizeof and alignof results for the exact target; label them as implementation properties.
5. Compare C17 and C23 wording when using newer syntax or library features.

## Challenge
Create a portable binary decoder for a fixed-width unsigned field using byte-wise operations or memcpy plus explicit byte-order conversion. Test truncated buffers, maximum values and alignment-independent input addresses.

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
- [WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Implementation-defined, undefined and unspecified behavior.
- [WG14 N2176 — 6.2.8 Alignment of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Alignment requirements.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Effective type, pointer and arithmetic constraints.
- [WG14 N2176 — Annex J.2 Undefined behavior](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Illustrative undefined-behavior cases.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — AddressSanitizer and UndefinedBehaviorSanitizer options.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='undefined-behavior-alignment-and-portability' AND x.slug='undefined-behavior-alignment-and-portability-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Implementation-defined, undefined and unspecified behavior', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='undefined-behavior-alignment-and-portability-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Undefined behavior, alignment and portability — C interview', x.question_text='What is the difference between undefined behavior, implementation-defined behavior and unspecified behavior?',
    x.short_answer='Undefined behavior has no requirements imposed by the standard. Implementation-defined behavior must be documented by the implementation. Unspecified behavior is one of several permitted possibilities and the implementation need not document which one is chosen each time.',
    x.detailed_answer='Undefined behavior invalidates assumptions about the affected execution; compilers optimize based on the premise that defined programs do not trigger it. Implementation-defined behavior is a documented choice such as aspects of integer representation or plain char signedness. Unspecified behavior permits a choice among alternatives without requiring documentation. Sanitizers are dynamic detectors, not proofs. Alignment, effective type, object lifetime, integer overflow and pointer bounds all require careful reasoning.

## Code to reason about
```c
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    unsigned int value = 1u;
    unsigned int bits = (unsigned int)(sizeof value * CHAR_BIT);
    if (bits > 1u) {
        unsigned int top_bit = value << (bits - 1u);
        printf("bits=%u top=%u\\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\\n", CHAR_BIT, sizeof value);
    return 0;
}
```

## Follow-up questions
1. Does a sanitizer prove a program has no undefined behavior?
2. What is the difference between unspecified and implementation-defined?
3. Why can an unaligned load fault on one target but work on another?
4. When can memcpy be safer than pointer type-punning?

## Practical scenario
Create a portable binary decoder for a fixed-width unsigned field using byte-wise operations or memcpy plus explicit byte-order conversion. Test truncated buffers, maximum values and alignment-independent input addresses.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Implementation-defined, undefined and unspecified behavior.
- [WG14 N2176 — 6.2.8 Alignment of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Alignment requirements.
- [WG14 N2176 — 6.5 Expressions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Effective type, pointer and arithmetic constraints.
- [WG14 N2176 — Annex J.2 Undefined behavior](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Illustrative undefined-behavior cases.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — AddressSanitizer and UndefinedBehaviorSanitizer options.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    unsigned int value = 1u;
    unsigned int bits = (unsigned int)(sizeof value * CHAR_BIT);
    if (bits > 1u) {
        unsigned int top_bit = value << (bits - 1u);
        printf("bits=%u top=%u\\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\\n", CHAR_BIT, sizeof value);
    return 0;
}
```',
    x.follow_up_questions='1. Does a sanitizer prove a program has no undefined behavior?
2. What is the difference between unspecified and implementation-defined?
3. Why can an unaligned load fault on one target but work on another?
4. When can memcpy be safer than pointer type-punning?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='undefined-behavior-alignment-and-portability' AND x.slug='undefined-behavior-alignment-and-portability-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Implementation-defined, undefined and unspecified behavior', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='undefined-behavior-alignment-and-portability-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Function pointers and callbacks — C reference', x.content_markdown='# Function pointers and callbacks — C reference

## Core contract
A function pointer has a function type and may point to a compatible function. Calling through an incompatible function pointer type is undefined behavior. A callback API should define argument meaning, callback lifetime, error/stop behavior and any context pointer. C has no closure object: state is commonly passed through a separate void pointer whose lifetime and type must be managed by the caller.

## Worked example
```c
#include <stddef.h>
#include <stdio.h>
typedef int (*Transform)(int value, void *context);
static int add_offset(int value, void *context) {
    const int *offset = context;
    return value + *offset;
}
static int apply(int value, Transform transform, void *context) {
    if (transform == NULL) return value;
    return transform(value, context);
}
int main(void) {
    int offset = 5;
    printf("%d\\n", apply(7, add_offset, &offset));
    return 0;
}
```

## Why the example works
The typedef makes the callback signature explicit. The context pointer carries state that a closure would otherwise capture. The stack variable remains alive for the synchronous call; an asynchronous API would need a longer-lived context and an explicit ownership/lifetime rule.

## Boundaries and failure modes
Converting between incompatible function pointer types and calling through the result is undefined. A callback retained after the caller’s stack context expires creates a dangling pointer. Calling conventions, variadic callbacks and cross-language ABI boundaries require exact compatible declarations. Keep callback signatures exact, pass context explicitly and state whether the callee invokes synchronously or stores the callback for later.

## Common mistakes
- Casting incompatible function pointers and calling through them.
- Retaining a context pointer after its object lifetime ends.
- Failing to document callback reentrancy, concurrency or cancellation behavior.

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
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function designator conversion.
- [WG14 N2176 — 6.5.2.2 Function calls](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function call compatibility.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Compatible function types and parameter lists.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Lifetime of callback context objects.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='function-pointers-and-callbacks' AND x.slug='function-pointers-and-callbacks-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Function designator conversion', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='function-pointers-and-callbacks-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Function pointers and callbacks — C tutorial', x.content_markdown='# Practical lab: Function pointers and callbacks in C17

## Measurable outcome
Implement a typed callback with context and explain the context object lifetime.

## Prerequisites
Function declarations, typedefs, void pointers and object lifetime.

## Starter example
```c
#include <stddef.h>
#include <stdio.h>
typedef int (*Transform)(int value, void *context);
static int add_offset(int value, void *context) {
    const int *offset = context;
    return value + *offset;
}
static int apply(int value, Transform transform, void *context) {
    if (transform == NULL) return value;
    return transform(value, context);
}
int main(void) {
    int offset = 5;
    printf("%d\\n", apply(7, add_offset, &offset));
    return 0;
}
```

## Guided procedure
1. Define a callback typedef with a precise return and parameter contract.
2. Implement a synchronous callback and pass context through void *.
3. Change the callback to retain the context for later and explain why the stack object is no longer sufficient.
4. Add a cancellation or error return convention and test null callback behavior.
5. Compile with strict prototype and incompatible-pointer warnings.

## Challenge
Implement a collection visitor callback with context, early termination and error reporting. Specify whether the collection owns the context and whether callbacks may re-enter or mutate the collection.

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
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function designator conversion.
- [WG14 N2176 — 6.5.2.2 Function calls](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function call compatibility.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Compatible function types and parameter lists.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Lifetime of callback context objects.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='function-pointers-and-callbacks' AND x.slug='function-pointers-and-callbacks-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Function designator conversion', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='function-pointers-and-callbacks-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Function pointers and callbacks — C interview', x.question_text='How can a C callback carry state, and what lifetime rule must its context pointer obey?',
    x.short_answer='C passes a function pointer and a separate context pointer, often void *. The context must remain valid for every callback invocation; synchronous calls may borrow a stack object, while retained/asynchronous callbacks need longer-lived owned or otherwise guaranteed storage.',
    x.detailed_answer='Function pointer compatibility is based on the function type, including parameter and return types. A callback contract must state invocation timing, reentrancy, thread behavior, cancellation and ownership. `void *` can transport an object pointer, but it is not a closure and does not manage the pointed-to object. Avoid storing borrowed stack contexts beyond their lifetime. Do not cast incompatible callback signatures to suppress diagnostics.

## Code to reason about
```c
#include <stddef.h>
#include <stdio.h>
typedef int (*Transform)(int value, void *context);
static int add_offset(int value, void *context) {
    const int *offset = context;
    return value + *offset;
}
static int apply(int value, Transform transform, void *context) {
    if (transform == NULL) return value;
    return transform(value, context);
}
int main(void) {
    int offset = 5;
    printf("%d\\n", apply(7, add_offset, &offset));
    return 0;
}
```

## Follow-up questions
1. Can object pointers and function pointers be freely interchanged?
2. Why is a void * context useful?
3. What changes when a callback is asynchronous?
4. Why is calling through an incompatible function pointer undefined?

## Practical scenario
Implement a collection visitor callback with context, early termination and error reporting. Specify whether the collection owns the context and whether callbacks may re-enter or mutate the collection.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function designator conversion.
- [WG14 N2176 — 6.5.2.2 Function calls](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function call compatibility.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Compatible function types and parameter lists.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Lifetime of callback context objects.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
#include <stddef.h>
#include <stdio.h>
typedef int (*Transform)(int value, void *context);
static int add_offset(int value, void *context) {
    const int *offset = context;
    return value + *offset;
}
static int apply(int value, Transform transform, void *context) {
    if (transform == NULL) return value;
    return transform(value, context);
}
int main(void) {
    int offset = 5;
    printf("%d\\n", apply(7, add_offset, &offset));
    return 0;
}
```',
    x.follow_up_questions='1. Can object pointers and function pointers be freely interchanged?
2. Why is a void * context useful?
3. What changes when a callback is asynchronous?
4. Why is calling through an incompatible function pointer undefined?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='function-pointers-and-callbacks' AND x.slug='function-pointers-and-callbacks-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Function designator conversion', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='function-pointers-and-callbacks-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Build systems, debugging and sanitizers — C reference', x.content_markdown='# Build systems, debugging and sanitizers — C reference

## Core contract
A reproducible C build records the compiler identity, target, language edition, warning policy, include paths, macros, optimization, linker flags and dependencies. Compilation and linking are distinct stages. Debug symbols support source-level debugging; sanitizers instrument selected classes of runtime errors but add constraints and overhead. Build tools orchestrate commands but do not change the C language contract.

## Worked example
```c
/* build_probe.c */
#include <stdio.h>
int main(void) {
    puts("build probe: C17");
    return 0;
}
/* Reproducible baseline command:
   gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g \\
       -fno-omit-frame-pointer build_probe.c -o build_probe
*/
```

## Why the example works
The command explicitly selects C17, diagnostics, debug information, no optimization and frame pointers. Those flags describe this GCC build profile, not universal ISO C requirements. The executable must still be run on a compatible target environment.

## Boundaries and failure modes
Compiler flags differ across GCC, Clang and MSVC; sanitizer availability depends on compiler, runtime and target. A clean build should not rely on stale object files. Reproducible builds also need pinned dependency versions and a recorded environment. Never interpret sanitizer-clean tests as a proof of memory safety. Separate compile, link and runtime failures. Preserve complete commands, versions, stdout/stderr and exit status. Use clean builds and treat sanitizer findings as actionable defects.

## Common mistakes
- Assuming a successful compile also proves the link and runtime stages.
- Relying on stale object files or undeclared build dependencies.
- Treating sanitizer-clean test paths as proof of total memory safety.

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
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases.
- [GCC — Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — Compiler driver stages and -c.
- [GCC — Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — Diagnostic and warning policy.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — Sanitizer instrumentation.
- [GDB — Debugging with GDB](https://sourceware.org/gdb/current/onlinedocs/gdb/) — Source-level debugger workflow.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='build-systems-debugging-and-sanitizers' AND x.slug='build-systems-debugging-and-sanitizers-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='build-systems-debugging-and-sanitizers-reference') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Build systems, debugging and sanitizers — C tutorial', x.content_markdown='# Practical lab: Build systems, debugging and sanitizers in C17

## Measurable outcome
Create a clean C17 build, inspect compiler diagnostics and run a sanitizer-enabled test when supported.

## Prerequisites
Command-line basics, C source files and terminal use.

## Starter example
```c
/* build_probe.c */
#include <stdio.h>
int main(void) {
    puts("build probe: C17");
    return 0;
}
/* Reproducible baseline command:
   gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g \\
       -fno-omit-frame-pointer build_probe.c -o build_probe
*/
```

## Guided procedure
1. Record gcc --version, target triple, OS, architecture and exact command line.
2. Build from a clean directory with -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g.
3. Compile with -c to inspect the object stage, then link explicitly.
4. Run a separate AddressSanitizer/UndefinedBehaviorSanitizer build if the installed toolchain supports both; record limitations.
5. Introduce a controlled compile error and a missing-link-symbol error; distinguish the diagnostic stages.
6. Delete generated artifacts and repeat the build to confirm no stale object dependency.

## Challenge
Create a minimal Makefile with separate object compilation and linking, dependency tracking for headers and a clean target. Capture a clean build transcript and compare it with an incremental rebuild after touching a header.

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
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases.
- [GCC — Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — Compiler driver stages and -c.
- [GCC — Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — Diagnostic and warning policy.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — Sanitizer instrumentation.
- [GDB — Debugging with GDB](https://sourceware.org/gdb/current/onlinedocs/gdb/) — Source-level debugger workflow.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='build-systems-debugging-and-sanitizers' AND x.slug='build-systems-debugging-and-sanitizers-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='build-systems-debugging-and-sanitizers-practical-lab') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='Build systems, debugging and sanitizers — C interview', x.question_text='Which build facts must be pinned to make a C executable reproducible, and what do sanitizers actually establish?',
    x.short_answer='Record compiler/version, target, language mode, flags, dependencies, build commands and environment. Sanitizers detect selected classes of defects on executed paths; they do not prove the absence of all bugs or undefined behavior.',
    x.detailed_answer='The build pipeline preprocesses, compiles, assembles and links, although drivers may combine stages. `-c` stops before linking; link errors therefore differ from compile diagnostics. Debug symbols and optimization influence debugging. Sanitizers instrument code and runtime checks but only observe executed paths and may not detect every invalid behavior. Pin toolchain versions and dependency inputs, clean generated outputs, and preserve artifacts/logs for reproducibility.

## Code to reason about
```c
/* build_probe.c */
#include <stdio.h>
int main(void) {
    puts("build probe: C17");
    return 0;
}
/* Reproducible baseline command:
   gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g \\
       -fno-omit-frame-pointer build_probe.c -o build_probe
*/
```

## Follow-up questions
1. What does -c do?
2. Why can debug and optimized builds behave differently during debugging?
3. What is the difference between a warning and a linker error?
4. Why is a sanitizer pass not a proof?

## Practical scenario
Create a minimal Makefile with separate object compilation and linking, dependency tracking for headers and a clean target. Capture a clean build transcript and compare it with an incremental rebuild after touching a header.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases.
- [GCC — Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — Compiler driver stages and -c.
- [GCC — Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — Diagnostic and warning policy.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — Sanitizer instrumentation.
- [GDB — Debugging with GDB](https://sourceware.org/gdb/current/onlinedocs/gdb/) — Source-level debugger workflow.

Source edition: ISO/IEC 9899:2018 (C17) baseline; WG14 N2176 C17 ballot draft used for clause navigation; implementation-specific behavior is labelled; C23 differences called out separately.
Source-location research date: 2026-11-15. The cited WG14 N2176 is the C17 ballot draft intended to proceed to ballot; it is not represented as a substitute for the published ISO text. C17 editorial verification and independent review remain mandatory. GCC documentation is authoritative only for GCC-specific tool behavior.

---
Status: DRAFT
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW',
    x.code_example='```c
/* build_probe.c */
#include <stdio.h>
int main(void) {
    puts("build probe: C17");
    return 0;
}
/* Reproducible baseline command:
   gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g \\
       -fno-omit-frame-pointer build_probe.c -o build_probe
*/
```',
    x.follow_up_questions='1. What does -c do?
2. Why can debug and optimized builds behave differently during debugging?
3. What is the difference between a warning and a linker error?
4. Why is a sanitizer pass not a proof?', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='c' AND t.slug='build-systems-debugging-and-sanitizers' AND x.slug='build-systems-debugging-and-sanitizers-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s SET s.source_title='WG14 N2176 — 5.1.1.1 Program structure', s.source_url='https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf', s.source_section_hint='Translation phases', s.source_version='C17 baseline; WG14 N2176 clause navigation and current tool docs as applicable', s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='c') AND slug='build-systems-debugging-and-sanitizers-interview') AND s.source_review_status='PENDING' AND s.source_url='https://www.open-std.org/jtc1/sc22/wg14/';
