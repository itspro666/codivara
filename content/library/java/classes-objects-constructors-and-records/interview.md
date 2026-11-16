# Classes, objects, constructors and records — Java interview guide

## Interview question
What does a Java record generate, and why is it not automatically deeply immutable?

## Short answer
A record provides final component fields, accessors and value-oriented `equals`, `hashCode` and `toString` by default. Its component references are final, but referenced objects may be mutable; defensive copying is needed when deep immutability is required.

## Detailed answer
Records are nominal data carriers with a restricted class model. A compact canonical constructor can validate parameters before the compiler assigns the component fields. Records cannot extend arbitrary classes but can implement interfaces. Their final fields do not freeze mutable objects stored in those fields, so defensive copies and immutable component types matter for safe value semantics.

## Example to discuss
```java
import java.math.BigDecimal;
import java.util.Objects;

record Money(String currency, BigDecimal amount) {
    Money {
        Objects.requireNonNull(currency, "currency");
        Objects.requireNonNull(amount, "amount");
        if (!currency.matches("[A-Z]{3}")) throw new IllegalArgumentException("currency");
        if (amount.signum() < 0) throw new IllegalArgumentException("amount");
    }
}

class RecordInvariantDemo {
    public static void main(String[] args) {
        Money price = new Money("INR", new BigDecimal("125.00"));
        System.out.println(price.currency() + " " + price.amount());
    }
}
```

## Follow-up questions
1. When should a normal class be preferred over a record?
2. What can a compact constructor validate?
3. Are record components deeply immutable?
4. How does equality differ from object identity?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 8 — Class Declarations and Constructors](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html) — §8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes.
- [Record (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html) — Record superclass contract and generated record members.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
