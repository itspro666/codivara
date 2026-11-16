# Practical lab: Primitive types, references and operators in Java 21

## Measurable outcome
Explain Java value semantics precisely and identify conversion/overflow boundaries in code.

## Prerequisites
Variables, methods, primitive types and basic object construction.

## Example to compile and inspect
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

## Lab steps
1. Run the program and record its output.
2. Explain why `count` remains unchanged while the list gains an element.
3. Add a null `Integer` and observe the unboxing boundary.
4. Try integer arithmetic near `Integer.MAX_VALUE` and check for wraparound.
5. Replace a floating-point price example with `BigDecimal` constructed from a decimal string.

## Challenge
Write a method that updates a mutable `Order` object but cannot replace the caller’s reference. Add tests for null input, maximum integer values and exact money calculations.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
