# Exceptions, packages and access control — Java interview guide

## Interview question
How do checked and unchecked exceptions differ, and what is the role of try-with-resources?

## Short answer
Checked exceptions are subject to compile-time handling/declaration rules; unchecked exceptions are RuntimeException or Error subtypes and are not required to be declared. Try-with-resources closes AutoCloseable resources even when the body fails, while preserving suppressed close failures.

## Detailed answer
Use checked exceptions where callers are expected to make an explicit recovery decision, and unchecked exceptions for violated preconditions or failures that callers generally cannot reasonably recover from at that level. Translate exceptions at architectural boundaries while retaining the cause. Packages and modules organise APIs and access; they do not replace runtime security controls or endpoint authorization.

## Example to discuss
```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.StringReader;

class ExceptionBoundary {
    static int parseFirstLine(String text) throws IOException {
        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {
            String line = reader.readLine();
            if (line == null) throw new IllegalArgumentException("missing value");
            return Integer.parseInt(line);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(parseFirstLine("42\n"));
        } catch (IOException ex) {
            throw new IllegalStateException("in-memory read failed", ex);
        }
    }
}
```

## Follow-up questions
1. What is the difference between `throw` and `throws`?
2. How are suppressed exceptions exposed?
3. When should an exception be translated?
4. Can Java package visibility enforce application authorization?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 11 — Exceptions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html) — §11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling.
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.1 compilation units; §7.4 package declarations; §7.7 module declarations.
- [JLS Chapter 6 — Names and Accessibility](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html) — §6.6 access control; accessible members and types.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
