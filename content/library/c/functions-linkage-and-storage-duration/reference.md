# Functions, linkage and storage duration — C reference

## Core contract
Function declarations establish parameter and return types; a prototype with void in its parameter list states that no arguments are accepted. C passes arguments by value, including pointer values. Objects have automatic, static, thread or allocated storage duration; identifiers have scope and linkage, which are distinct concepts. A pointer returned from a function is valid only if the pointed-to object outlives the use.

## Worked example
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

## Why the example works
The function has internal linkage because it is declared static at file scope. Arguments are copied: the pointer value is passed by value, but dereferencing that copy lets the function update the caller-owned object. The output pointer contract is checked before use.

## Boundaries and failure modes
The example is safe for the shown values, but general signed addition can overflow and must be checked if inputs are unconstrained. Returning the address of an automatic local object creates a dangling pointer. Static local objects persist for the entire program and are shared across calls; they are not automatically thread-safe. Scope says where a name is visible; linkage says whether declarations refer to the same entity; storage duration says how long an object exists. These are not synonyms. A pointer parameter does not mean pass-by-reference: only the pointed-to object is indirectly modified.

## Common mistakes
- Calling pointer parameters pass-by-reference rather than pass-by-value.
- Returning an address to an object whose lifetime has ended.
- Confusing static storage duration with file-scope internal linkage.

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
