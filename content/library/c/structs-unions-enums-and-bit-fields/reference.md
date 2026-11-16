# Structs, unions, enums and bit-fields — C reference

## Core contract
Structures group named members, each with its own storage; unions provide overlapping storage where at most one stored member representation is generally active for portable reasoning. Enumerations define integer constants and an implementation-selected compatible integer type. Bit-field allocation order, storage unit and alignment are implementation-defined, so bit-fields are not a portable wire-format specification.

## Worked example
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

## Why the example works
The designated initializers make member intent explicit. The union is initialized through number; reading the character-array member inspects the object representation, which is permitted through a character type, but the byte value and endianness are implementation-dependent and must not be asserted as portable.

## Boundaries and failure modes
Padding bytes can exist in structures and object representations are not stable serialization formats. Enum values can be converted from integers that do not name enumerators; validate external values. Do not assume union type-punning has the same guarantees as character access. Bit-field signedness and allocation details are implementation-defined. Use structs for named data, enums for validated state labels, and unions only with an explicit active-member protocol. Serialize fields explicitly rather than dumping raw struct bytes.

## Common mistakes
- Assuming struct members have no padding or stable cross-platform offsets.
- Assuming a union automatically tracks which member is active.
- Using bit-fields as a portable external binary format.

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
