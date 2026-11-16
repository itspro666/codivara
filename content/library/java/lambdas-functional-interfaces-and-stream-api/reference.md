# Lambdas, functional interfaces and Stream API — Java reference

## Core contract
A lambda expression is target-typed to a functional interface. A stream pipeline is a declarative aggregate computation with a source, zero or more intermediate operations and a terminal operation. Streams are not collections; pipelines are generally lazy until a terminal operation is invoked and should avoid interfering with their source or relying on side effects.

## Worked example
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

## Why the example works
The predicate is a lambda targeting Predicate<Integer>; the method reference maps an Integer to an int; the terminal sum evaluates the pipeline. Primitive specialization avoids boxing each mapped result into a Stream<Integer>.

## Boundary and failure analysis
A stream should not be consumed twice. Do not mutate the stream source while traversing it or depend on execution order in parallel operations. Parallel streams are not automatically faster; benchmark under realistic data size and work granularity.

## Common misconceptions
- Treating intermediate operations as immediately executed.
- Using shared mutable state inside `map` or `forEach`.
- Assuming parallel streams always improve throughput or preserve encounter order in every terminal operation.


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

Code SHA-256: `b0a8ed1d56b98a1fff7ff61ef55c513fba6bf0a2a34e53875f81e17cc3f86478`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
