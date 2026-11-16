# Practical lab: File I/O and standard library in C17

## Measurable outcome
Write a file with checked error handling and design a parser that rejects malformed or out-of-range records.

## Prerequisites
Pointers, FILE streams, return codes and basic filesystem use.

## Starter example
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

## Guided procedure
1. Run in a temporary directory and record the working directory and file permissions.
2. Force an invalid path or permission failure and verify fopen handling.
3. Check fprintf and fclose return values; explain why close can report buffered write errors.
4. Read lines with fgets into a bounded buffer and parse fields with strtol, checking end pointers and ERANGE.
5. Test missing fields, extra characters, overlong lines, empty files and malformed numeric values.

## Challenge
Build a line-oriented import tool that reads an integer and label per record. Reject overflow, trailing garbage, overlong lines and duplicate IDs; report line numbers without leaking resources.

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
