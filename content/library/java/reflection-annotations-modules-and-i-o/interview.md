# Reflection, annotations, modules and I/O — Java interview guide

## Interview question
How do annotation retention, reflection and the Java module system interact?

## Short answer
Reflection exposes runtime type/member metadata. Annotations are available at runtime only when retained with `RetentionPolicy.RUNTIME`. JPMS readability, exports and opens govern access to packages and reflective access; reflection is not a universal bypass.

## Detailed answer
Annotations are metadata interpreted by compilers, tools or frameworks; the annotation does not enforce authorization by itself. Reflection uses Class and member APIs subject to access checks and module encapsulation. `exports` makes public types accessible to dependent modules, while `opens` supports deep reflective access to a package. I/O should use explicit encodings and deterministic resource closure, with path validation at trust boundaries.

## Example to discuss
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

## Follow-up questions
1. What does `RetentionPolicy.RUNTIME` do?
2. What is the difference between exports and opens?
3. Why can setAccessible fail across modules?
4. Why should file streams be closed explicitly?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
