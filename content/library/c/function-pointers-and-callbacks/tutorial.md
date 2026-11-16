# Practical lab: Function pointers and callbacks in C17

## Measurable outcome
Implement a typed callback with context and explain the context object lifetime.

## Prerequisites
Function declarations, typedefs, void pointers and object lifetime.

## Starter example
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

## Guided procedure
1. Define a callback typedef with a precise return and parameter contract.
2. Implement a synchronous callback and pass context through void *.
3. Change the callback to retain the context for later and explain why the stack object is no longer sufficient.
4. Add a cancellation or error return convention and test null callback behavior.
5. Compile with strict prototype and incompatible-pointer warnings.

## Challenge
Implement a collection visitor callback with context, early termination and error reporting. Specify whether the collection owns the context and whether callbacks may re-enter or mutate the collection.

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
