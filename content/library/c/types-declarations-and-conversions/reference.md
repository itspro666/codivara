# Types, declarations and conversions — C reference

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
    printf("wrapped=%" PRIu8 " comparison=%d\n", wrapped,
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
