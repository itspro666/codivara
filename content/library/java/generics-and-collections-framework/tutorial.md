# Practical lab: Generics and Collections Framework in Java 21

## Measurable outcome
Select the right collection abstraction and explain generic type safety, erasure and collection ownership.

## Prerequisites
Interfaces, arrays, type parameters and basic algorithmic complexity.

## Example to compile and inspect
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

## Lab steps
1. Run the frequency counter and inspect the count values.
2. Replace HashMap with LinkedHashMap if encounter order is a real requirement.
3. Try to add an integer to `List<String>` and observe the compile-time error.
4. Discuss why an array of parameterized List<String> cannot be created directly.
5. Add concurrent updates and select a suitable concurrency strategy.

## Challenge
Implement a typed in-memory index from user ID to user record. Document null policy, iteration-order needs, lookup complexity, mutability, defensive-copy behavior and concurrency assumptions.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
