# Reflection, annotations, modules and I/O — Java reference

## Core contract
Reflection inspects runtime classes, constructors, fields, methods and annotations. Annotation visibility depends on retention policy; runtime frameworks commonly require `RetentionPolicy.RUNTIME`. The module system controls readability and package exports/opens. I/O resources should be closed deterministically with try-with-resources; paths and serialized metadata remain trust boundaries.

## Worked example
```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@interface Audited { String value(); }

class AccountService {
    @Audited("read-account")
    public void readAccount() { }
}

class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Method method = AccountService.class.getMethod("readAccount");
        Audited marker = method.getAnnotation(Audited.class);
        System.out.println(marker.value());
    }
}
```

## Why the example works
Runtime retention makes the annotation available through reflection. The method is public and discoverable through `getMethod`; a non-public member or a non-open module can impose additional reflective-access constraints.

## Boundary and failure analysis
Do not assume reflection can bypass module encapsulation or security checks. Avoid using arbitrary user input as a class name or file path. Annotation metadata is not authorization by itself; the consuming framework must validate it and enforce policy.

## Common misconceptions
- Using SOURCE or CLASS retention when runtime reflection is required.
- Assuming deep reflection always works across module boundaries.
- Treating annotations as executable policy without validating the framework that interprets them.
- Failing to close streams or validate paths.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility.
- [AnnotatedElement (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html) — Runtime-visible annotations and annotation lookup methods.
- [Files (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) — File read/write APIs; resource and path handling.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `b515178a0068f365ac24db9b94c1cfb16d86a9194093aba42c9a18ed779d1afe`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
