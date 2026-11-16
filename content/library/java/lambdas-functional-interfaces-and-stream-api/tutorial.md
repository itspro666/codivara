# Practical lab: Lambdas, functional interfaces and Stream API in Java 21

## Measurable outcome
Build readable stream pipelines and identify laziness, terminal consumption, side-effect and parallelism boundaries.

## Prerequisites
Generics, collections, interfaces, lambdas and method references.

## Example to compile and inspect
```java
import java.util.List;

class StreamPipelineDemo {
    public static void main(String[] args) {
        List<Integer> scores = List.of(80, 55, 92, 80);
        int totalPassed = scores.stream()
                .filter(score -> score >= 60)
                .mapToInt(Integer::intValue)
                .sum();
        System.out.println(totalPassed);
    }
}
```

## Lab steps
1. Run the pipeline and calculate its output manually.
2. Add `peek` only for temporary diagnostics and explain why it should not carry business logic.
3. Attempt to reuse the same stream and observe the single-use contract.
4. Compare sequential and parallel execution without asserting a speedup.
5. Rewrite a side-effecting operation as a pure transformation.

## Challenge
Build a report pipeline that filters valid orders, groups by customer, and computes totals. Define null/invalid-data policy, ensure no shared mutation and compare the result with a simple loop implementation.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 9 — Functional Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html) — §9.8 functional interfaces; function descriptors and inherited abstract methods.
- [JLS Chapter 15 — Lambda Expressions and Method References](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html) — §15.13 method references; §15.27 lambda expressions; target typing.
- [Stream (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html) — Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
