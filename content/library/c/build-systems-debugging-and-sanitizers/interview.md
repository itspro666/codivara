# Build systems, debugging and sanitizers — C interview guide

## Core question
Which build facts must be pinned to make a C executable reproducible, and what do sanitizers actually establish?

## Short answer
Record compiler/version, target, language mode, flags, dependencies, build commands and environment. Sanitizers detect selected classes of defects on executed paths; they do not prove the absence of all bugs or undefined behavior.

## Detailed answer
The build pipeline preprocesses, compiles, assembles and links, although drivers may combine stages. `-c` stops before linking; link errors therefore differ from compile diagnostics. Debug symbols and optimization influence debugging. Sanitizers instrument code and runtime checks but only observe executed paths and may not detect every invalid behavior. Pin toolchain versions and dependency inputs, clean generated outputs, and preserve artifacts/logs for reproducibility.

## Code to reason about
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

## Follow-up questions
1. What does -c do?
2. Why can debug and optimized builds behave differently during debugging?
3. What is the difference between a warning and a linker error?
4. Why is a sanitizer pass not a proof?

## Practical scenario
Create a minimal Makefile with separate object compilation and linking, dependency tracking for headers and a clean target. Capture a clean build transcript and compare it with an incremental rebuild after touching a header.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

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
