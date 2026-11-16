# Practical lab: Inheritance, interfaces and polymorphism in Java 21

## Measurable outcome
Design interface-based polymorphism and distinguish runtime overriding from compile-time overload selection.

## Prerequisites
Classes, interfaces, method signatures and object references.

## Example to compile and inspect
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

## Lab steps
1. Compile and run the payment example.
2. Add a second implementation without changing `process`.
3. Add an overloaded method and show that overload selection depends on compile-time types.
4. Write a contract for invalid amount handling and ensure both implementations obey it.
5. Explain why a payment provider that requires extra mandatory state may not be a safe subtype of a generic payment method.

## Challenge
Design a shipping-rate interface with two implementations. Keep policy selection separate from the calculation and test both through the interface without downcasting.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
