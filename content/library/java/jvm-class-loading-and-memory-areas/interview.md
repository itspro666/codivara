# JVM, class loading and memory areas — Java interview guide

## Interview question
What are the JVM runtime data areas, and how does class loading differ from initialization?

## Short answer
The JVM specification models per-thread PC registers and JVM stacks plus shared heap and method-area/runtime-constant-pool structures. Loading obtains the class representation; linking verifies and prepares it; initialization executes class initialization code. Physical memory layout is implementation-specific.

## Detailed answer
The JVMS defines an abstract machine, not a single HotSpot memory diagram. Class loaders create runtime class identity; linking includes verification, preparation and resolution; initialization runs class initialization methods under specified synchronization rules. Heap objects are shared, while stacks and frames are per-thread. Native implementation structures and JIT code caches are not interchangeable with JVMS terms.

## Example to discuss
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

## Follow-up questions
1. Which data areas are per-thread?
2. What happens during verification and preparation?
3. Why does class-loader identity matter?
4. Is the JVM method area the same as Metaspace?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
