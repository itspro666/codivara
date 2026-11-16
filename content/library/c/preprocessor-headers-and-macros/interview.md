# Preprocessor, headers and macros — C interview guide

## Core question
Why can a function-like macro behave differently from an inline function even when their expressions look identical?

## Short answer
A macro substitutes tokens and may evaluate an argument multiple times without type checking. An inline function has typed parameters and evaluates each argument once before entering the function.

## Detailed answer
Macro expansion is lexical and occurs before ordinary semantic analysis. Parentheses reduce precedence surprises but cannot prevent repeated evaluation. Use `do { ... } while (0)` for statement-like macros only when a macro is justified, and avoid side effects in arguments. Include guards protect against repeated inclusion in a translation unit; external definitions still belong in one implementation file or a standards-compliant inline design.

## Code to reason about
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

## Follow-up questions
1. What does the preprocessor do before compilation?
2. Why is `SQUARE(i++)` unsafe?
3. What problem does `do { ... } while (0)` solve?
4. Do include guards prevent duplicate linker symbols?

## Practical scenario
Create a header with include guards, a public declaration and a feature-test macro. Ensure the header can be included from two separate source files without duplicate external definitions.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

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
