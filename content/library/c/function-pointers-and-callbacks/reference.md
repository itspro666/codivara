# Function pointers and callbacks — C reference

## Core contract
A function pointer has a function type and may point to a compatible function. Calling through an incompatible function pointer type is undefined behavior. A callback API should define argument meaning, callback lifetime, error/stop behavior and any context pointer. C has no closure object: state is commonly passed through a separate void pointer whose lifetime and type must be managed by the caller.

## Worked example
```c
#include <stddef.h>
#include <stdio.h>
typedef int (*Transform)(int value, void *context);
static int add_offset(int value, void *context) {
    const int *offset = context;
    return value + *offset;
}
static int apply(int value, Transform transform, void *context) {
    if (transform == NULL) return value;
    return transform(value, context);
}
int main(void) {
    int offset = 5;
    printf("%d\n", apply(7, add_offset, &offset));
    return 0;
}
```

## Why the example works
The typedef makes the callback signature explicit. The context pointer carries state that a closure would otherwise capture. The stack variable remains alive for the synchronous call; an asynchronous API would need a longer-lived context and an explicit ownership/lifetime rule.

## Boundaries and failure modes
Converting between incompatible function pointer types and calling through the result is undefined. A callback retained after the caller’s stack context expires creates a dangling pointer. Calling conventions, variadic callbacks and cross-language ABI boundaries require exact compatible declarations. Keep callback signatures exact, pass context explicitly and state whether the callee invokes synchronously or stores the callback for later.

## Common mistakes
- Casting incompatible function pointers and calling through them.
- Retaining a context pointer after its object lifetime ends.
- Failing to document callback reentrancy, concurrency or cancellation behavior.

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
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function designator conversion.
- [WG14 N2176 — 6.5.2.2 Function calls](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function call compatibility.
- [WG14 N2176 — 6.7.6.3 Function declarators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Compatible function types and parameter lists.
- [WG14 N2176 — 6.2.4 Storage durations of objects](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Lifetime of callback context objects.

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
