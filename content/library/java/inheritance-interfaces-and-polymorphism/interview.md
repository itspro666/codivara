# Inheritance, interfaces and polymorphism — Java interview guide

## Interview question
How does dynamic dispatch work in Java, and how is overriding different from overloading and static method hiding?

## Short answer
For an overridden instance method, the runtime class determines the implementation. Overloading is resolved at compile time based on available signatures and argument types. Static methods are hidden rather than dynamically overridden.

## Detailed answer
A reference may have an interface or superclass compile-time type while pointing at a concrete subtype. A virtual instance method call dispatches to the most specific applicable override. Overload resolution occurs during compilation, and static method selection is based on the qualifying type. Safe polymorphism also requires each implementation to honor the shared behavioral contract.

## Example to discuss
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

## Follow-up questions
1. Can Java classes inherit from two concrete classes?
2. How do default interface methods participate in method conflicts?
3. Why is composition often safer than inheritance?
4. What is the Liskov Substitution Principle?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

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
