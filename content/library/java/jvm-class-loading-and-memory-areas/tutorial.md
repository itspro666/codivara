# Practical lab: JVM, class loading and memory areas in Java 21

## Measurable outcome
Explain the JVM lifecycle and runtime data-area model without confusing specification guarantees with HotSpot implementation details.

## Prerequisites
Class files, class loaders, object references and basic process memory concepts.

## Example to compile and inspect
```java
class ClassIdentityDemo {
    public static void main(String[] args) {
        Class<?> textType = String.class;
        ClassLoader loader = textType.getClassLoader();
        System.out.println(textType.getName());
        System.out.println(loader == null ? "bootstrap loader" : loader.getName());
    }
}
```

## Lab steps
1. Run the class identity example on the target JDK.
2. Read the JVM specification’s runtime data-area section and list which areas are per-thread.
3. Draw loading, linking, verification, preparation and initialization as distinct lifecycle stages.
4. Explain why two class loaders can define distinct types with the same binary name.
5. Inspect class-loader diagnostics for a real application without claiming that one output reveals the full memory layout.

## Challenge
Create an isolated class-loading experiment with two class loaders that define the same binary class name from separate byte arrays. Record class identity and type-cast behavior; run only in a disposable lab because custom class loaders require careful lifecycle design.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JVM Specification Chapter 2 — Runtime Data Areas](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html) — §2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool.
- [JVM Specification Chapter 5 — Loading, Linking and Initializing](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html) — §5.3 loading; §5.4 linking/verification; §5.5 initialization.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
