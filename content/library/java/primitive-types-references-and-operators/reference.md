# Primitive types, references and operators — Java reference

## Core contract
Java is statically typed. Primitive variables hold primitive values; reference variables hold references to objects or `null`. Java passes every argument by value: for an object parameter, the copied value is the reference, so a method can mutate the referenced object but cannot reassign the caller’s variable. Numeric promotion, narrowing conversion, boxing and unboxing are context-defined.

## Worked example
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

## Why the example works
The method receives copies of `count` and the list reference. Reassigning local parameters does not reassign the caller’s variables; mutating the object reached through the copied reference remains visible to the caller.

## Boundary and failure analysis
Unboxing a null wrapper throws `NullPointerException`; integer arithmetic can overflow without an exception; floating-point values have rounding and special-value semantics. Use explicit range checks, exact decimal arithmetic such as `BigDecimal` for monetary values, and avoid assuming a cast validates input.

## Common misconceptions
- Saying Java passes objects by reference; it passes the reference value by value.
- Assuming `final` makes a referenced object immutable.
- Ignoring unboxing null, integer overflow and floating-point rounding.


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

Code SHA-256: `bb04dd449fe11e99793ed0a6849068146f2bf71489c14a9f62bf152e8dc9f705`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
