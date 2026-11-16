# Inheritance, interfaces and polymorphism — Java reference

## Core contract
Java classes have single class inheritance and may implement multiple interfaces. Instance method dispatch is dynamically selected according to the runtime class, while field access and static method hiding follow different rules. Interfaces model capabilities/contracts; composition is often preferable when reuse does not represent a true subtype relationship.

## Worked example
```java
interface PaymentMethod {
    String authorize(int amountInPaise);
}

final class CardPayment implements PaymentMethod {
    public String authorize(int amountInPaise) {
        return "CARD:" + amountInPaise;
    }
}

final class UpiPayment implements PaymentMethod {
    public String authorize(int amountInPaise) {
        return "UPI:" + amountInPaise;
    }
}

class DispatchDemo {
    static String process(PaymentMethod method) { return method.authorize(5000); }
    public static void main(String[] args) {
        PaymentMethod selected = new UpiPayment();
        System.out.println(process(selected));
    }
}
```

## Why the example works
The variable and method parameter use the interface type, so callers depend on the capability contract. At runtime the implementation of `authorize` is selected from the object’s actual class.

## Boundary and failure analysis
Substitutability requires behavioral compatibility, not merely matching method signatures. Implementations should preserve documented preconditions, postconditions and failure behavior. Do not use inheritance just to share code when the subtype cannot safely stand in for its parent.

## Common misconceptions
- Confusing overloading with overriding.
- Assuming static methods are dynamically dispatched.
- Using inheritance for code reuse without checking the Liskov substitution expectation.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 8 — Inheritance and Overriding](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html) — §8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding.
- [JLS Chapter 9 — Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html) — §9.1 interface declarations; §9.4 method declarations; §9.4.1 inheritance and overriding.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `4b158d49754f8e0f0822a2cf2a85efafb8655a1ac351fa0f4850573bcb2ba4d2`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
