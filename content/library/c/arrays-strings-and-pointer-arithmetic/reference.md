# Arrays, strings and pointer arithmetic — C reference

## Core contract
An array is a contiguous sequence of elements; in most expressions an array expression is converted to a pointer to its first element, but arrays are not pointers. Pointer arithmetic is defined only within an array object or one past its final element, and the one-past pointer must not be dereferenced. A C string is a character sequence terminated by a null character; its storage must include that terminator.

## Worked example
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\nlen=%zu\n", strlen(name));
    return 0;
}
```

## Why the example works
The array-size expression works in the scope where values is an actual array, not a pointer parameter. `values + count` is a valid one-past pointer for comparison and iteration termination; the loop dereferences only pointers before end. The string array has six bytes including the terminating null character.

## Boundaries and failure modes
When an array parameter is declared, it is adjusted to a pointer parameter, so sizeof inside the function yields pointer size. Pointer subtraction is defined only for pointers into the same array object. `strlen` requires a valid null-terminated string and reads until the terminator; missing termination can cause an out-of-bounds read. Never dereference one-past pointers or perform arithmetic beyond the array object. Avoid unbounded string APIs when capacity is not proven. A pointer plus a length is often a clearer interface than relying on sentinel termination alone.

## Common mistakes
- Treating array parameters as preserving the original array length.
- Dereferencing one-past pointers or subtracting unrelated pointers.
- Calling string functions on buffers without a proven null terminator.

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
- [WG14 N2176 — 6.5.2.1 Array subscripting](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array subscripting semantics.
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array-to-pointer conversion and parameter adjustment.
- [WG14 N2176 — 6.5.6 Additive operators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Pointer arithmetic and one-past rule.
- [WG14 N2176 — 7.24 String handling](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — String library contracts.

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
