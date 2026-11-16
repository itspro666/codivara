# Practical lab: Functions, linkage and storage duration in C17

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
    if (add_checked(4, 5, &total)) printf("%d\n", total);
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
