# Exceptions, packages and access control — Java reference

## Core contract
Checked exceptions are part of compile-time exception analysis; unchecked exceptions include RuntimeException and Error families. Catch only failures a layer can handle or translate with context. Packages group declarations; access modifiers define visibility, while modules can additionally control which packages are exported to other modules.

## Worked example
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

## Why the example works
Try-with-resources closes the reader automatically. The method declares the checked IOException, while malformed numeric input remains an unchecked NumberFormatException and absent input is reported as an argument contract violation.

## Boundary and failure analysis
Do not catch `Exception` broadly and silently continue. Preserve the original cause when translating errors. Access control is not authorization: package-private or private members do not replace service-level authentication, authorization and input validation.

## Common misconceptions
- Swallowing exceptions or logging and returning a success-shaped value.
- Treating every failure as checked or every RuntimeException as a programming bug.
- Assuming Java access modifiers secure HTTP endpoints or database rows.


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

Code SHA-256: `292a5aea48ab59c87e5a42d29ad4ec3a6ffd80193a655ded9bcbac11edbcaaad`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
