# Garbage collection and performance tuning — Java interview guide

## Interview question
Why is garbage collection not a replacement for closing resources, and how should GC tuning begin?

## Short answer
GC reclaims unreachable heap objects but does not guarantee deterministic cleanup of external resources. Tuning should begin with measurable goals, representative workload, GC logs/profiling and a repeatable baseline; tune one variable and validate the whole service.

## Detailed answer
Garbage collection controls heap object reclamation, not file/socket/transaction lifecycles. Use try-with-resources and explicit close semantics for external resources. Heap-used metrics alone do not show process memory or user experience. Collect pauses, allocation rate, live-set and service latency under realistic load. Compare collector and heap settings against the same workload and preserve rollback capability.

## Example to discuss
```java
import java.lang.management.ManagementFactory;

class HeapSnapshot {
    public static void main(String[] args) {
        var runtime = Runtime.getRuntime();
        long used = runtime.totalMemory() - runtime.freeMemory();
        long max = runtime.maxMemory();
        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()
                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))
                .sum();
        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);
    }
}
```

## Follow-up questions
1. What is the difference between heap and process memory?
2. Why is System.gc not a reliable cleanup mechanism?
3. Which metrics matter for GC tuning?
4. How can Java Flight Recorder help diagnose allocation pressure?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Introduction to Garbage Collection Tuning (Java SE 21)](https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html) — What a garbage collector does; collector goals and selection.
- [The java Command — Garbage Collection Options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) — Advanced Garbage Collection Options; unified logging and diagnostic options.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
