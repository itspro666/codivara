# Dynamic allocation and object lifetime — C interview guide

## Core question
Why should realloc be assigned to a temporary pointer, and what ownership invariants should surround malloc/free?

## Short answer
realloc can fail and return NULL while leaving the original allocation valid. Assigning directly to the only owning pointer would lose the address and leak the original block. Ownership requires exactly one clear release responsibility, no use after free and no double free.

## Detailed answer
C allocation APIs operate on raw storage and do not track ownership or object aliases. Validate multiplication before calculating byte counts, check every allocation result, and keep the old pointer until realloc succeeds. A successful realloc may move the block, invalidating old aliases. Functions should document whether they borrow, mutate or consume ownership. Cleanup should cover all error exits; sanitizers can detect many memory errors but do not prove correctness.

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
    putchar('\n');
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
Publication: NOT_PUBLISHED
Language: C
Version baseline: C17 portable baseline; identify C23-only features separately; GCC 14.2.0 used only for local example checks
Primary source: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
