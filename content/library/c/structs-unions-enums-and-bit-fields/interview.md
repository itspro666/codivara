# Structs, unions, enums and bit-fields — C interview guide

## Core question
Why should C structures and bit-fields not be treated as portable serialized wire formats?

## Short answer
Compilers may insert padding, align members differently and choose implementation-defined bit-field layout. Endianness and integer representation also affect raw bytes. Portable serialization requires explicit field encoding, widths, byte order and versioning.

## Detailed answer
Structures provide a source-level aggregate contract, not a fixed cross-platform byte layout. Unions overlap storage and require a protocol for which member is meaningful. Enums are integer types with named constants, but untrusted integer values still need validation. Bit-field layout is implementation-defined. `offsetof`, sizeof and static assertions help document a particular ABI but do not make it universal.

## Code to reason about
```c
#include <stdio.h>
enum OrderState { ORDER_NEW, ORDER_PAID, ORDER_CANCELLED };
struct Order { unsigned id; enum OrderState state; double total; };
union Payload { unsigned number; unsigned char bytes[sizeof(unsigned)]; };
int main(void) {
    struct Order order = { .id = 7u, .state = ORDER_PAID, .total = 19.50 };
    union Payload payload = { .number = 0x1234u };
    const unsigned char *raw = (const unsigned char *)&payload.number;
    printf("%u %d %.2f first-byte=%u\n", order.id, order.state,
           order.total, (unsigned)raw[0]);
    return 0;
}
```

## Follow-up questions
1. Can a struct contain padding?
2. What does a union guarantee about storage?
3. Can an enum object contain a value not listed as an enumerator?
4. Why are bit-fields risky for hardware registers or network protocols?

## Practical scenario
Design a network message with explicit-width integer fields, byte-order conversion and versioning. Explain why neither bit-fields nor writing a struct directly to disk is a portable encoding.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.7.2.1 Structure and union specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Structure, union, padding and bit-field rules.
- [WG14 N2176 — 6.7.2.2 Enumeration specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Enumeration constants and compatible integer type.
- [WG14 N2176 — 6.7.9 Initialization](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Aggregate and designated initialization.
- [WG14 N2176 — 6.5.3.4 sizeof and _Alignof](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Object size and alignment operators.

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
