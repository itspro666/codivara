# Practical lab: Classes, objects, constructors and records in Java 21

## Measurable outcome
Choose appropriately between classes and records, and enforce constructor invariants at object creation.

## Prerequisites
Methods, fields, constructors, object references and immutable value types.

## Example to compile and inspect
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

## Lab steps
1. Compile the record example with Java 21.
2. Try a null currency and a negative amount and inspect the exception.
3. Compare two equal Money values with `equals`.
4. Add a mutable component and demonstrate why final component references do not imply deep immutability.
5. Design defensive-copy rules for a record that holds a collection.

## Challenge
Model an immutable `ProductPrice` value with currency and amount. Define scale/rounding policy explicitly, validate inputs in the canonical constructor, and add tests for null, negative and unsupported currency values.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
