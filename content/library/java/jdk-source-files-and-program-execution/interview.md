# JDK, source files and program execution — Java interview guide

## Interview question
What is the difference between the JDK, `javac`, class files and the JVM, and how do you make a build target reproducible?

## Short answer
The JDK is the development kit; `javac` compiles source into class files; the `java` launcher starts the selected class/module on a JVM. Pin the JDK and dependencies, compile with `--release 21`, record flags and test the resulting artifact on the intended runtime.

## Detailed answer
Compilation and execution are separate stages. The compiler resolves source types and dependencies, then emits class files. At launch, the JVM loads, links and initializes classes as required. Class-path and module-path resolution affect both compilation and execution. A reliable pipeline starts from a clean checkout, uses a pinned JDK 21 toolchain, a deterministic dependency lock/versions policy, explicit compiler flags and the same runtime baseline used in deployment.

## Example to discuss
```java
class HelloCodivara {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Codivara" : args[0];
        System.out.println("Hello, " + name);
    }
}
```

## Follow-up questions
1. What does `javac --release 21` constrain?
2. When should dependencies be placed on the class path versus module path?
3. What is different about Java source-file mode?
4. Why can code compile locally and still fail at launch?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [The javac Command — Configuring a Compilation](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html) — Configuring a Compilation; source files; output directory; class path and module path.
- [The java Command — Source-File Mode](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) — Using Source-File Mode to Launch Single-File Source-Code Programs; launcher options and source-version selection.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
