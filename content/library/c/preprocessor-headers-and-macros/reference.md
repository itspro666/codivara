# Preprocessor, headers and macros — C reference

## Core contract
The preprocessor performs directive processing before the compiler parses C declarations and statements. Object-like and function-like macros perform token substitution, not typed function calls. Parenthesize macro parameters and the full replacement expression, but prefer inline functions or constants when type checking and single evaluation matter. Include guards prevent repeated inclusion within a translation unit.

## Worked example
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

## Why the example works
The macro is safe for this simple argument because n has no side effects and the replacement is fully parenthesized. The inline function evaluates its argument once and has a declared parameter type. The function still needs a range contract if multiplication could overflow.

## Boundaries and failure modes
`SQUARE(i++)` evaluates the argument twice and causes undefined behavior due to unsequenced modifications. Macros do not obey C scope/type rules in the same way as declarations. Include guards do not prevent duplicate definitions across different translation units. Use macros for conditional compilation, token-level facilities and include guards; use inline functions for ordinary computation. Avoid macro arguments with side effects and keep macros namespaced.

## Common mistakes
- Assuming macros are typed functions.
- Passing expressions with side effects to macros that evaluate arguments more than once.
- Putting ordinary external function definitions in widely included headers.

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
- [WG14 N2176 — 6.10 Preprocessing directives](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Macro replacement, conditional inclusion and include directives.
- [WG14 N2176 — 6.10.3 Macro replacement](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Function-like macro argument substitution.
- [WG14 N2176 — 6.7.4 Function specifiers](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — inline function specifier.
- [GCC — Preprocessor Options](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html) — -E, -include and -imacros preprocessor controls.
- [GCC — Directory Options](https://gcc.gnu.org/onlinedocs/gcc/Directory-Options.html) — -I, -iquote, -isystem and -idirafter header search paths and lookup order.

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
