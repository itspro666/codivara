# Practical lab: Build systems, debugging and sanitizers in C17

## Measurable outcome
Create a clean C17 build, inspect compiler diagnostics and run a sanitizer-enabled test when supported.

## Prerequisites
Command-line basics, C source files and terminal use.

## Starter example
```c
/* build_probe.c */
#include <stdio.h>
int main(void) {
    puts("build probe: C17");
    return 0;
}
/* Reproducible baseline command:
   gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g \
       -fno-omit-frame-pointer build_probe.c -o build_probe
*/
```

## Guided procedure
1. Record gcc --version, target triple, OS, architecture and exact command line.
2. Build from a clean directory with -std=c17 -Wall -Wextra -Wpedantic -Werror -O0 -g.
3. Compile with -c to inspect the object stage, then link explicitly.
4. Run a separate AddressSanitizer/UndefinedBehaviorSanitizer build if the installed toolchain supports both; record limitations.
5. Introduce a controlled compile error and a missing-link-symbol error; distinguish the diagnostic stages.
6. Delete generated artifacts and repeat the build to confirm no stale object dependency.

## Challenge
Create a minimal Makefile with separate object compilation and linking, dependency tracking for headers and a clean target. Capture a clean build transcript and compare it with an incremental rebuild after touching a header.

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
- [WG14 N2176 — 5.1.1.1 Program structure](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Translation phases.
- [GCC — Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — Compiler driver stages and -c.
- [GCC — Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — Diagnostic and warning policy.
- [GCC — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) — Sanitizer instrumentation.
- [GDB — Debugging with GDB](https://sourceware.org/gdb/current/onlinedocs/gdb/) — Source-level debugger workflow.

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
