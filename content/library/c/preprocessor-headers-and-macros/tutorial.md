# Practical lab: Preprocessor, headers and macros in C17

## Measurable outcome
Write safe include guards and distinguish token substitution from typed function behavior.

## Prerequisites
Basic C expressions, function declarations and #include.

## Starter example
```c
#include <stdio.h>
#define SQUARE(x) ((x) * (x))
static inline int square_int(int value) { return value * value; }
int main(void) {
    int n = 4;
    printf("macro=%d function=%d\n", SQUARE(n), square_int(n));
    return 0;
}
```

## Guided procedure
1. Run the preprocessor with -E and inspect the expanded output.
2. Add an include guard to a header and include it twice in one translation unit.
3. Demonstrate why a macro that evaluates its argument twice is unsafe with a side-effecting argument; do not rely on its output.
4. Replace the macro with an inline function and compare diagnostics and call behavior.
5. Use #if defined to select a platform-specific implementation and document the macro source.

## Challenge
Create a header with include guards, a public declaration and a feature-test macro. Ensure the header can be included from two separate source files without duplicate external definitions.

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
- [WG14 N2176 — 6.10 Preprocessing directives](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Macro replacement, conditional inclusion and include directives.
- [WG14 N2176 — 6.10.3 Macro replacement](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function-like macro argument substitution.
- [WG14 N2176 — 6.7.4 Function specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — inline function specifier.
- [GCC — Preprocessor Options](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html) — -E and include-path/preprocessor controls.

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
