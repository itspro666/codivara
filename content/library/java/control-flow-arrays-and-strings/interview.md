# Control flow, arrays and strings — Java interview guide

## Interview question
Why does calling `String.toUpperCase()` not change the original string, and what boundary matters when iterating Unicode text?

## Short answer
`String` is immutable; transformation methods return a new String. Unicode text is encoded in UTF-16 code units in Java strings, so a `char` is not always a full code point and a code point is not necessarily a grapheme cluster.

## Detailed answer
Immutability prevents a String instance from changing after construction. Callers must keep the returned value. For user-facing text, code-point-aware iteration may be necessary, and even that may not align with grapheme clusters such as combining marks or joined emoji. Arrays are fixed length and index checked; code must handle empty inputs and bounds explicitly.

## Example to discuss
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

## Follow-up questions
1. What is the difference between `==` and `equals` for String?
2. When is StringBuilder appropriate?
3. What does String.length count?
4. How should a service choose a charset when reading external text?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
