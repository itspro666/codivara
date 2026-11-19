# Dynamic allocation and object lifetime — C reference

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
    putchar('\n');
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
- [CERT C — MEM31-C](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/memory-management-mem/mem31-c/) — Release dynamically allocated memory when no longer needed.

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
