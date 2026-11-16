# Types, declarations and conversions — C interview guide

## Core question
How do integer promotions and the usual arithmetic conversions affect mixed signed and unsigned expressions?

## Short answer
Integer types narrower than int are usually promoted before arithmetic. The usual arithmetic conversions then choose a common type; a signed operand may be converted to unsigned, changing comparisons involving negative values. Signed overflow is undefined, while unsigned arithmetic wraps modulo 2 to the type width.

## Detailed answer
Declarations specify object and expression types, but the type of an expression is determined by the language conversion rules. Integer promotions apply to many small integer types. The usual arithmetic conversions select a common real or integer type for binary operators. This can make `-1 < 1u` false on common implementations because -1 converts to a large unsigned value. Explicit casts do not prove range safety; validate before narrowing. Exact-width integer typedefs are available only when supported by the implementation.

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
    printf("wrapped=%" PRIu8 " comparison=%d\n", wrapped,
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
