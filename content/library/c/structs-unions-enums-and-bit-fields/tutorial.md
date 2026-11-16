# Practical lab: Structs, unions, enums and bit-fields in C17

## Measurable outcome
Model a record with a struct and enum, and explain why raw memory layout is not a portable protocol.

## Prerequisites
Struct declarations, initialization, enum constants and integer types.

## Starter example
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

## Guided procedure
1. Add an enum validation function for values received from an external source.
2. Use designated initializers and demonstrate omitted members receive zero initialization in the aggregate case.
3. Inspect sizeof and offsetof for a struct, then explain why these values are target-specific.
4. Create a union with an explicit tag field and ensure reads follow the active tag.
5. Replace raw struct fwrite serialization with explicit field-by-field encoding.

## Challenge
Design a network message with explicit-width integer fields, byte-order conversion and versioning. Explain why neither bit-fields nor writing a struct directly to disk is a portable encoding.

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
