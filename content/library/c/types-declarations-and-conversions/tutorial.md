# Practical lab: Types, declarations and conversions in C17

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
    printf("wrapped=%" PRIu8 " comparison=%d\n", wrapped,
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
