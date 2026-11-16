# Practical lab: Exceptions, packages and access control in Java 21

## Measurable outcome
Design clear failure contracts, deterministic resource cleanup and appropriate package/access boundaries.

## Prerequisites
Methods, packages, checked/unchecked exceptions and basic file/resource handling.

## Example to compile and inspect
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

## Lab steps
1. Run the sample with valid and malformed input.
2. Trace the checked IOException declaration and unchecked NumberFormatException path.
3. Force an empty input and inspect the explicit argument exception.
4. Replace the in-memory reader with a file reader and add a test for a missing file.
5. Review a package API and decide which types should be public, package-private or private.

## Challenge
Create a repository adapter that distinguishes “not found” from infrastructure failure. Preserve the SQL exception as a cause, translate it at the application boundary and verify resources are always closed.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
