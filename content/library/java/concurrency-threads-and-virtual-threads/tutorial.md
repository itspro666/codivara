# Practical lab: Concurrency, threads and virtual threads in Java 21

## Measurable outcome
Use Java 21 virtual threads appropriately and reason about shared-state visibility, cancellation and external resource limits.

## Prerequisites
Java 21 JDK, ExecutorService, exceptions and basic blocking I/O concepts.

## Example to compile and inspect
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

## Lab steps
1. Run the example on Java 21 or later.
2. Submit one task that throws and inspect how `Future.get` reports it.
3. Add a semaphore around a simulated limited downstream service.
4. Compare the design with a fixed platform-thread pool for the same blocking workload.
5. Write down how interruption, task cancellation, timeout and executor shutdown are handled.

## Challenge
Build a fan-out service that requests three independent resources concurrently using virtual threads, applies an overall deadline, limits a downstream service to a fixed number of concurrent requests, and cancels remaining tasks after failure.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
