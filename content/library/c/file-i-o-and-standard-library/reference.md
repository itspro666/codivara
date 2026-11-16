# File I/O and standard library — C reference

## Core contract
The C standard library exposes streams through FILE pointers. fopen can fail and returns a null pointer; formatted and binary I/O functions return status information that must be checked. Text and binary stream behavior can differ by implementation. Input parsing should distinguish end-of-file from conversion failure and should validate ranges before converting parsed values to narrower types.

## Worked example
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

## Why the example works
The program checks open, write and close results. Checking fclose matters because buffered output errors can surface during flush/close. The file is created in the current working directory, so the lab must use a disposable directory and remove the generated file after evidence capture.

## Boundaries and failure modes
Paths, permissions, encodings, newline translation, file locking and durability are host/environment concerns. `fscanf` can leave unread input and is often a poor choice for robust line parsing. Never assume a successful fprintf means data is durably stored on physical media; stdio buffering and filesystem semantics matter. Check every I/O result, define the file format and encoding, use bounded parsing and treat path/permission failures as normal outcomes.

## Common mistakes
- Ignoring fclose errors after buffered writes.
- Using unbounded input or assuming every line fits a fixed buffer.
- Treating ISO C file streams as a guarantee of filesystem durability.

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
