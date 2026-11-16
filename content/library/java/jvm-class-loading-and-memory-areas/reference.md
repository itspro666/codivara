# JVM, class loading and memory areas — Java reference

## Core contract
The JVM specification describes class-file structure and abstract runtime data areas. A JVM loads classes through class loaders, links them (including verification and preparation) and initializes them according to specified rules. Heap, per-thread stacks and method-area concepts are specification-level abstractions; concrete memory layout is implementation-specific.

## Worked example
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

## Why the example works
The example inspects the runtime Class object and its defining loader. A null loader for bootstrap-loaded classes is an API convention, not evidence that the class has no loader. It does not claim to measure heap or method-area layout.

## Boundary and failure analysis
The JVM specification intentionally leaves many implementation choices open. Do not equate the specification’s method area with a specific HotSpot native-memory region or assume every JVM uses the same object layout. Class identity includes both binary name and defining class loader.

## Common misconceptions
- Treating heap/stack diagrams as exact physical process memory maps.
- Assuming classes with the same binary name are always the same runtime type.
- Confusing loading, linking and initialization as one instantaneous action.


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

Code SHA-256: `f3668fc4f958f0758e8e3600ee52ec6894682e999271f69e0786bf8bc9e0cb7a`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
