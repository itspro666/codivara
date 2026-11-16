# Undefined behavior, alignment and portability — C reference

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
        printf("bits=%u top=%u\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\n", CHAR_BIT, sizeof value);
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
