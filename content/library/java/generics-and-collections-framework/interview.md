# Generics and Collections Framework — Java interview guide

## Interview question
What is type erasure, and how should a developer choose between List, Set and Map?

## Short answer
Type erasure translates most generic type information into non-parameterized runtime forms while retaining compile-time checks and necessary casts. Choose List for ordered sequences/duplicates, Set for uniqueness, and Map for key-to-value associations; then select an implementation based on ordering, performance, null and concurrency contracts.

## Detailed answer
Generics move many type errors to compile time, but Java does not generally retain `List<String>` as a distinct runtime class from `List<Integer>`. This affects generic arrays, `instanceof` and overload design. Collection interfaces express behavior, while implementations define iteration/order/performance and concurrency details. A correct design documents ownership, mutation, null policy and synchronization.

## Example to discuss
```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class CollectionsDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));
        Map<String, Integer> counts = new HashMap<>();
        for (String name : names) counts.merge(name, 1, Integer::sum);
        System.out.println(counts);
    }
}
```

## Follow-up questions
1. Why are generic arrays restricted?
2. What is heap pollution?
3. How does `? extends T` differ from `? super T`?
4. When should ConcurrentHashMap be selected?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS §4.5 — Parameterized Types and Type Erasure](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) — §4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types.
- [The Collections Framework Overview](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html) — Framework interfaces, implementations, algorithms and design goals.
- [Map (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html) — Key uniqueness, value mapping, default methods and null behavior by implementation.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
