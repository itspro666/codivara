# Practical lab: Undefined behavior, alignment and portability in C17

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
        printf("bits=%u top=%u\n", bits, top_bit);
    }
    printf("CHAR_BIT=%d sizeof(unsigned int)=%zu\n", CHAR_BIT, sizeof value);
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
