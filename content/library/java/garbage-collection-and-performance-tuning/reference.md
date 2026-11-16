# Garbage collection and performance tuning — Java reference

## Core contract
Garbage collection reclaims heap memory that is no longer reachable under the collector’s reachability model. It does not close files, sockets or database connections and does not guarantee when memory is reclaimed. Performance tuning starts with an objective (latency, throughput, footprint), representative workload, logs/profiles and a repeatable baseline—not with random flag changes.

## Worked example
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

## Why the example works
The code samples coarse JVM management counters without forcing collection. Values are point-in-time observations and can change immediately; collection counts may be unavailable from a bean and are normalized only for display.

## Boundary and failure analysis
Heap usage is not total process memory. Native memory, metaspace, thread stacks, direct buffers and mapped files also matter. GC counters and time are collector-specific approximations. Use unified GC logs, Java Flight Recorder and workload-level latency/throughput metrics before changing collector settings.

## Common misconceptions
- Calling `System.gc()` as a production tuning strategy.
- Assuming a lower heap-used snapshot proves a faster application.
- Treating garbage collection as deterministic resource cleanup.
- Tuning from a microbenchmark that does not represent production allocation and concurrency.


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

Code SHA-256: `313528b2e36e06ae9337fee849803e7be73cb6132bcf50fc892c7dea2493c42f`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
