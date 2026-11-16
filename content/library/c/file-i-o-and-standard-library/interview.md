# File I/O and standard library — C interview guide

## Core question
Why must robust C file I/O check fclose as well as fopen and fprintf?

## Short answer
Buffered output may not be written to the underlying stream until flush or close. A write error can therefore be reported by fclose even when fprintf appeared to succeed. Each operation’s return value is part of the I/O contract.

## Detailed answer
Standard I/O streams buffer data and abstract host files, but they do not guarantee that all writes succeed. Check fopen, read/write operations, flush and close. For parsing, read bounded records first and use conversion functions such as strtol with errno, end-pointer and range checks. Define whether the format is text or binary, specify encoding and delimiters, and handle partial records and I/O errors. Filesystem permissions, path syntax and durability are not fully specified by ISO C.

## Code to reason about
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const char *path = "codivara-lab.txt";
    FILE *file = fopen(path, "w");
    if (file == NULL) { perror("fopen"); return EXIT_FAILURE; }
    if (fprintf(file, "%s %d\n", "items", 3) < 0) {
        perror("fprintf"); fclose(file); return EXIT_FAILURE;
    }
    if (fclose(file) == EOF) { perror("fclose"); return EXIT_FAILURE; }
    return EXIT_SUCCESS;
}
```

## Follow-up questions
1. Why is fgets often safer than an unbounded line read?
2. What do errno, endptr and ERANGE tell you for strtol?
3. Can fclose report a write failure?
4. Does fflush guarantee durable storage?

## Practical scenario
Build a line-oriented import tool that reads an integer and label per record. Reject overflow, trailing garbage, overlong lines and duplicate IDs; report line numbers without leaking resources.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 7.21 Input/output](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Streams, buffering, formatted and file I/O.
- [WG14 N2176 — 7.21.5.3 The fopen function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Opening streams and failure result.
- [WG14 N2176 — 7.21.5.1 The fclose function](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Flush/close behavior and EOF result.
- [WG14 N2176 — 7.22.1 Numeric conversion functions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — strtol conversion and range handling.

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
