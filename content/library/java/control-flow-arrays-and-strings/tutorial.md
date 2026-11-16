# Practical lab: Control flow, arrays and strings in Java 21

## Measurable outcome
Write predictable branch/loop logic and distinguish array bounds, String immutability and Unicode representation.

## Prerequisites
Basic Java expressions, loops, arrays and String methods.

## Example to compile and inspect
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

## Lab steps
1. Run the program and verify the selected-score total.
2. Assign the result of `toUpperCase` and compare it with the ignored call.
3. Test an empty array and an out-of-range index.
4. Build a string in a loop with `StringBuilder` and compare the intended content.
5. Add a supplementary Unicode code point and explain why `String.length()` counts UTF-16 code units.

## Challenge
Implement a summary function for an integer array that handles null, empty and large inputs, then write a text-normalization method that documents its locale and Unicode assumptions.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
