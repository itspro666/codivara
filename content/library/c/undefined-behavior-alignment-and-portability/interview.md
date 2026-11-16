# Undefined behavior, alignment and portability — C interview guide

## Core question
What is the difference between undefined behavior, implementation-defined behavior and unspecified behavior?

## Short answer
Undefined behavior has no requirements imposed by the standard. Implementation-defined behavior must be documented by the implementation. Unspecified behavior is one of several permitted possibilities and the implementation need not document which one is chosen each time.

## Detailed answer
Undefined behavior invalidates assumptions about the affected execution; compilers optimize based on the premise that defined programs do not trigger it. Implementation-defined behavior is a documented choice such as aspects of integer representation or plain char signedness. Unspecified behavior permits a choice among alternatives without requiring documentation. Sanitizers are dynamic detectors, not proofs. Alignment, effective type, object lifetime, integer overflow and pointer bounds all require careful reasoning.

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
        printf("bits=%u top=%u\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\n", CHAR_BIT, sizeof value);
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
