# Generics and Collections Framework — Java reference

## Core contract
Generics provide compile-time constraints and reusable abstractions. Most Java generic type arguments are erased at runtime, so parameterized types do not provide ordinary reified element-type checks. Choose a collection by its contract: List preserves order and permits duplicates, Set models uniqueness, and Map associates keys with values.

## Worked example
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

## Why the example works
The generic List and Map types constrain operations at compile time. `merge` expresses frequency accumulation without a separate contains/get/put sequence. HashMap iteration order is unspecified, so the printed key order is not a contract.

## Boundary and failure analysis
Type erasure means `new List<String>[10]` is not permitted as a general array creation and raw types can reintroduce heap pollution. `HashMap` does not promise iteration order or thread safety. Use immutable snapshots or concurrent collections when the ownership/concurrency model requires them.

## Common misconceptions
- Using raw collections and casting every element.
- Expecting generic type arguments to be directly available at runtime.
- Relying on HashMap iteration order or using a non-concurrent map across racing writers.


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

Code SHA-256: `aeb3180dd6d49cb45e255b475d7f940f1280f579b1490ae7245f4fe84fb144ad`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
