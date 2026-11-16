# Practical lab: Reflection, annotations, modules and I/O in Java 21

## Measurable outcome
Use reflection and runtime annotations deliberately while respecting modules, access rules and safe I/O lifecycle.

## Prerequisites
Classes, interfaces, annotations, packages and basic file operations.

## Example to compile and inspect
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

## Lab steps
1. Compile and run the annotation example.
2. Change retention to CLASS and observe runtime lookup behavior.
3. Replace `getMethod` with a private method and discuss accessible-object/module constraints.
4. Create a temporary file and read it with `Files.readString` using an explicit charset.
5. Document how an application allowlists reflective targets and confines filesystem paths.

## Challenge
Build a small annotation-driven handler registry that accepts only public methods on a fixed set of application classes. Add validation for duplicate routes and explicit file/resource cleanup; explain what module exports/opens are required.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
