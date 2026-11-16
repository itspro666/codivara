# Build systems, debugging and sanitizers — C reference

## Core contract
A reproducible C build records the compiler identity, target, language edition, warning policy, include paths, macros, optimization, linker flags and dependencies. Compilation and linking are distinct stages. Debug symbols support source-level debugging; sanitizers instrument selected classes of runtime errors but add constraints and overhead. Build tools orchestrate commands but do not change the C language contract.

## Worked example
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

## Why the example works
The command explicitly selects C17, diagnostics, debug information, no optimization and frame pointers. Those flags describe this GCC build profile, not universal ISO C requirements. The executable must still be run on a compatible target environment.

## Boundaries and failure modes
Compiler flags differ across GCC, Clang and MSVC; sanitizer availability depends on compiler, runtime and target. A clean build should not rely on stale object files. Reproducible builds also need pinned dependency versions and a recorded environment. Never interpret sanitizer-clean tests as a proof of memory safety. Separate compile, link and runtime failures. Preserve complete commands, versions, stdout/stderr and exit status. Use clean builds and treat sanitizer findings as actionable defects.

## Common mistakes
- Assuming a successful compile also proves the link and runtime stages.
- Relying on stale object files or undeclared build dependencies.
- Treating sanitizer-clean test paths as proof of total memory safety.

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
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
