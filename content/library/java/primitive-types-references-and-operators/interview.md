# Primitive types, references and operators — Java interview guide

## Interview question
Does Java pass objects by reference or by value? Demonstrate what happens when a method mutates an object and reassigns its parameter.

## Short answer
Java always passes arguments by value. For an object, the argument value is a copy of the reference. Mutations through that reference can be observed by the caller, but assigning the parameter to a new object does not change the caller’s variable.

## Detailed answer
The method receives a new local parameter variable. For primitives it contains a copied primitive value; for objects it contains a copied reference value. Both variables may initially refer to the same object. Mutating that object changes shared state, while rebinding the local parameter changes only the local variable. Strong answers also discuss unboxing null, numeric overflow and the conversion contexts defined by the JLS.

## Example to discuss
```java
import java.util.ArrayList;
import java.util.List;

class ValueSemantics {
    static void change(int number, List<String> labels) {
        number = 99;
        labels.add("inside");
        labels = new ArrayList<>();
        labels.add("replacement");
    }

    public static void main(String[] args) {
        int count = 3;
        List<String> labels = new ArrayList<>();
        change(count, labels);
        System.out.println(count + ":" + labels);
    }
}
```

## Follow-up questions
1. What does `final List<String>` guarantee and what does it not guarantee?
2. What happens when a nullable wrapper is unboxed?
3. How can integer overflow be detected?
4. Why is `new BigDecimal(double)` often unsuitable for decimal money input?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 4 — Types, Values, and Variables](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) — §4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables.
- [JLS Chapter 5 — Conversions and Contexts](https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html) — §5.1 primitive/reference conversions; §5.2 assignment context; §5.6 numeric contexts.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
