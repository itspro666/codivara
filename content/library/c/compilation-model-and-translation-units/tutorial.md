# Practical lab: Compilation model and translation units in C17

## Measurable outcome
Build a two-translation-unit program, explain the role of declarations and definitions, and diagnose a deliberate missing-symbol or duplicate-definition link failure.

## Prerequisites
Basic C syntax, function declarations and command-line use of a compiler.

## Starter example
```c
/* main.c */
#include <stdio.h>
int add(int, int); /* declaration shared with another translation unit */
int main(void) { printf("%d\n", add(2, 3)); return 0; }
/* add.c: int add(int a, int b) { return a + b; } */
```

## Guided procedure
1. Create add.h with an include guard and the function prototype; create add.c with exactly one external definition; create main.c with the call.
2. Compile each .c file separately with -std=c17 -Wall -Wextra -Wpedantic -Werror -c.
3. Link the object files and run the executable; record every command and exit status.
4. Remove add.c from the link command and capture the unresolved-symbol diagnostic.
5. Add a second non-static definition and observe the multiple-definition failure; restore the one-definition design.

## Challenge
Add a private helper with internal linkage in add.c and show that main.c cannot link against it. Then create a clean Makefile with explicit dependencies and verify a clean rebuild.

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
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases and source-file processing.
- [WG14 N2176 — 6.2.2 Linkages of identifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External and internal linkage.
- [WG14 N2176 — 6.9 External definitions](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — External object and function definitions.
- [GCC — Options controlling the kind of output](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — -E, -S, -c and link-stage behavior.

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
