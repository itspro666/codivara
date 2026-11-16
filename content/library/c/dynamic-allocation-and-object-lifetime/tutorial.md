# Practical lab: Dynamic allocation and object lifetime in C17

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
    putchar('\n');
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
