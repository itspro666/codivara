# Classes, objects, constructors and records — Java reference

## Core contract
A class declares state and behavior; each object has its own instance state. Constructors establish class invariants before the instance is used. A record is a restricted class intended as a transparent data aggregate: its component fields are final, accessors and value-oriented `equals`/`hashCode`/`toString` are generated unless explicitly declared. A record is shallowly immutable, not automatically deeply immutable.

## Worked example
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

## Why the example works
The compact canonical constructor validates record components before the record is fully constructed. `BigDecimal` provides decimal arithmetic, and the record exposes a concise value-oriented API.

## Boundary and failure analysis
A record containing a mutable list or mutable date-like object can still expose mutable state. Defensive copying may be required. Constructor validation should establish invariants once; do not rely only on front-end validation or setters that can be bypassed.

## Common misconceptions
- Treating records as ordinary mutable JavaBeans.
- Assuming record immutability is deep.
- Performing validation only in controllers instead of protecting invariants at domain boundaries.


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

Code SHA-256: `ca8f558e6a6b2b568ecd1bb053f19c18068b0b162112008c947785de536c90a1`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
