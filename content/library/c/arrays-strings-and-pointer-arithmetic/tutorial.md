# Practical lab: Arrays, strings and pointer arithmetic in C17

## Measurable outcome
Use arrays and pointer ranges without crossing object bounds, and write string code with explicit capacity.

## Prerequisites
Array declarations, pointers, sizeof, size_t and null-terminated strings.

## Starter example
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

## Guided procedure
1. Compute an array length only where the object is still an array; compare with sizeof on a function parameter.
2. Iterate using begin/end pointers and verify that end is never dereferenced.
3. Pass a pointer and element count to a function; test zero length and null pointer according to the chosen contract.
4. Allocate a string buffer including its terminator and test exact-fit and too-small capacities.
5. Use compiler warnings and AddressSanitizer in a local test build when available; preserve the sanitizer output.

## Challenge
Implement a bounded string-copy helper that accepts destination capacity, always terminates when capacity is nonzero, and reports truncation. Test empty input, exact fit, truncation and zero capacity.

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
Source sections: mapped; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
