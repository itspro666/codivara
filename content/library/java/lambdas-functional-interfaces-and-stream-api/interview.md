# Lambdas, functional interfaces and Stream API — Java interview guide

## Interview question
What makes an interface functional, and how does a Stream pipeline execute?

## Short answer
A functional interface has one logical abstract method (excluding public Object methods), so lambdas and method references can target it. A stream pipeline combines a source, lazy intermediate operations and a terminal operation that triggers traversal and produces a result or side effect.

## Detailed answer
The compiler uses target typing to determine the functional interface and its function descriptor. Stream intermediate operations build a pipeline description; a terminal operation triggers evaluation. Streams are single-use and should not be interfered with while being queried. Parallel execution changes scheduling and can expose unsafe side effects, so prefer stateless operations and measure before opting into parallelism.

## Example to discuss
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

## Follow-up questions
1. What is a functional interface?
2. Why is a stream single-use?
3. When are intermediate operations evaluated?
4. What makes a parallel stream operation unsafe?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
