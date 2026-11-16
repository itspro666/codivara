# Practical lab: Garbage collection and performance tuning in Java 21

## Measurable outcome
Establish evidence-driven GC diagnosis and distinguish heap reachability from deterministic resource lifecycle.

## Prerequisites
JVM memory model, application metrics and basic performance measurement.

## Example to compile and inspect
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

## Lab steps
1. Run the snapshot repeatedly and observe that values vary.
2. Capture a baseline under a representative workload.
3. Enable unified GC logging in a test environment and relate pauses to request latency.
4. Record allocation rate, live-set size, pause distribution, throughput and process RSS.
5. Change one collector/heap parameter at a time and compare with the same workload and warm-up.

## Challenge
Prepare a GC investigation report for a service that experiences latency spikes. Define an objective, capture GC logs and JFR under load, correlate allocation and pause behavior with p95/p99 latency, and recommend a reversible change only if the evidence supports it.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
