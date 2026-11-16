# Control flow, arrays and strings — Java reference

## Core contract
Branching and loops select control paths; arrays are fixed-length objects whose indices are checked at runtime. `String` is immutable, so operations that appear to modify text return a new value. Use `StringBuilder` for repeated construction and explicit locale/charset choices when text crosses system boundaries.

## Worked example
```java
import java.util.Arrays;

class ArraysAndStrings {
    public static void main(String[] args) {
        int[] scores = {8, 5, 10};
        int total = 0;
        for (int score : scores) {
            if (score >= 6) total += score;
        }
        String label = "java";
        label.toUpperCase(); // The returned String is intentionally ignored.
        String normalized = label.toUpperCase(java.util.Locale.ROOT);
        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));
    }
}
```

## Why the example works
The enhanced for loop visits each array element. The call to `toUpperCase` does not mutate `label`; the returned String is captured in `normalized`. `Locale.ROOT` avoids language-specific casing changes for identifiers/protocol-like text.

## Boundary and failure analysis
Array indexing outside `[0, length)` throws `ArrayIndexOutOfBoundsException`; empty arrays need explicit handling. Text is Unicode, not simply a sequence of bytes or necessarily one UTF-16 code unit per user-perceived character. Charset decoding can fail or replace malformed input depending on the chosen API.

## Common misconceptions
- Expecting a String method to mutate the receiver.
- Using an array index without checking its range.
- Treating UTF-16 `char` units as complete Unicode code points or grapheme clusters.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 14 — Blocks and Statements](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html) — §14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return.
- [JLS Chapter 10 — Arrays](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html) — §10.1 array component types; §10.2 array variables; §10.4 array access.
- [String (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html) — String immutability; equality, substring and character sequence methods.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `533430932eb3804854f4e5203207d9d5c5ba7b1885570fa774e90d896f76d86c`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
