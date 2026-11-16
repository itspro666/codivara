# Function pointers and callbacks — C interview guide

## Core question
How can a C callback carry state, and what lifetime rule must its context pointer obey?

## Short answer
C passes a function pointer and a separate context pointer, often void *. The context must remain valid for every callback invocation; synchronous calls may borrow a stack object, while retained/asynchronous callbacks need longer-lived owned or otherwise guaranteed storage.

## Detailed answer
Function pointer compatibility is based on the function type, including parameter and return types. A callback contract must state invocation timing, reentrancy, thread behavior, cancellation and ownership. `void *` can transport an object pointer, but it is not a closure and does not manage the pointed-to object. Avoid storing borrowed stack contexts beyond their lifetime. Do not cast incompatible callback signatures to suppress diagnostics.

## Code to reason about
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

## Follow-up questions
1. Can object pointers and function pointers be freely interchanged?
2. Why is a void * context useful?
3. What changes when a callback is asynchronous?
4. Why is calling through an incompatible function pointer undefined?

## Practical scenario
Implement a collection visitor callback with context, early termination and error reporting. Specify whether the collection owns the context and whether callbacks may re-enter or mutate the collection.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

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
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
