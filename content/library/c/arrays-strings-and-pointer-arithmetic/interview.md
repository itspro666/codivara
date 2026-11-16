# Arrays, strings and pointer arithmetic — C interview guide

## Core question
Why are arrays and pointers related in C but not interchangeable?

## Short answer
An array is an object containing a fixed number of contiguous elements. In most expressions it converts to a pointer to its first element, but it retains array type in contexts such as sizeof and unary &. A pointer is a separate object that stores an address.

## Detailed answer
Array-to-pointer conversion explains many C interfaces, but does not erase the array’s object bounds. Function parameters written with array syntax are adjusted to pointer types. Pointer arithmetic must stay within the same array object or one past it; dereferencing one past is undefined. Strings add a convention: a null terminator marks the end, so all operations require a valid terminator within accessible storage. Pass lengths and capacities explicitly when possible.

## Code to reason about
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    int values[] = {4, 8, 15, 16};
    size_t count = sizeof values / sizeof values[0];
    int *begin = values;
    int *end = values + count;
    for (int *p = begin; p != end; ++p) printf("%d ", *p);
    char name[6] = "Codex";
    printf("\nlen=%zu\n", strlen(name));
    return 0;
}
```

## Follow-up questions
1. Why does sizeof behave differently inside a function parameter?
2. Is a one-past pointer valid to compare or dereference?
3. What is the difference between a character array and a string?
4. Why must a destination capacity include space for the null terminator?

## Practical scenario
Implement a bounded string-copy helper that accepts destination capacity, always terminates when capacity is nonzero, and reports truncation. Test empty input, exact fit, truncation and zero capacity.

## Evaluation rubric
A strong answer states the C edition, explains the relevant language guarantee, distinguishes implementation-defined/tool behavior, identifies a concrete failure mode, and proposes a reproducible boundary test. Penalize reliance on observed undefined behavior or unqualified ABI assumptions.

## Source sections checked
- [WG14 N2176 — 6.5.2.1 Array subscripting](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array subscripting semantics.
- [WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Array-to-pointer conversion and parameter adjustment.
- [WG14 N2176 — 6.5.6 Additive operators](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — Pointer arithmetic and one-past rule.
- [WG14 N2176 — 7.24 String handling](https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf) — String library contracts.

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
