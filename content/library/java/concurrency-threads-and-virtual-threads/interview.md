# Concurrency, threads and virtual threads — Java interview guide

## Interview question
When should Java 21 virtual threads be used, and what problems do they not solve?

## Short answer
Virtual threads are appropriate for high-throughput applications with many concurrent tasks that spend much of their time blocked, especially on I/O. They improve scalability/throughput rather than CPU speed or per-request latency, and they do not remove the need for resource limits, cancellation and synchronization.

## Detailed answer
A virtual thread is a `Thread` scheduled by the Java runtime and not permanently tied to one OS thread. Blocking operations can suspend the virtual thread so its carrier can do other work. Use one virtual thread per task rather than pooling them. Bound database connections, remote quotas and memory separately, usually with semaphores or resource pools. Keep shared-state access correct and make shutdown/cancellation observable.

## Example to discuss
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

## Follow-up questions
1. What is a carrier thread?
2. Why are virtual threads not a CPU speed optimization?
3. How should a downstream connection limit be enforced?
4. How do interruption and cancellation differ from merely timing out a caller?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
