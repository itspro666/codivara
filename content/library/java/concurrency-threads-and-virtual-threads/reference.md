# Concurrency, threads and virtual threads — Java reference

## Core contract
Concurrency concerns overlapping tasks; parallelism concerns simultaneous execution. Shared mutable state requires a correctness mechanism such as confinement, immutability, locks, atomics or concurrent collections. Java 21 virtual threads are lightweight threads suited to high-concurrency tasks that spend much of their time blocked on I/O; they do not make CPU-bound computation faster.

## Worked example
```java
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class VirtualThreadDemo {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            Future<String> first = executor.submit(() -> "catalog");
            Future<String> second = executor.submit(() -> "orders");
            System.out.println(first.get() + ":" + second.get());
        }
    }
}
```

## Why the example works
The executor creates a virtual thread for each submitted task. `Future.get` waits for completion and propagates task failure through an execution exception. Closing the executor waits for submitted work according to the ExecutorService lifecycle contract.

## Boundary and failure analysis
Virtual threads improve scalability for blocking I/O workloads, not CPU throughput. They are not a reason to remove back-pressure: limit access to scarce downstream resources with semaphores, connection pools and request limits. Interruption and cancellation must propagate intentionally.

## Common misconceptions
- Calling virtual threads “faster threads”.
- Pooling virtual threads as though they were scarce platform threads.
- Assuming a virtual thread removes database connection, API quota or memory limits.
- Sharing mutable state without a happens-before/synchronization strategy.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Java Concurrency Tutorial](https://docs.oracle.com/en/java/javase/21/core/concurrency.html) — Concurrency utilities: executors, synchronization, locks, atomics and task execution.
- [Virtual Threads (Java SE 21)](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) — What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency.
- [Thread (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) — Platform and virtual thread lifecycle; builders and thread state.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `6d71932c9744ba238ff8ff6be73d110f3762a6dae62ea2034cf3896ea868424b`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
