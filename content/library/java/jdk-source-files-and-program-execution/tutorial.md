# Practical lab: JDK, source files and program execution in Java 21

## Measurable outcome
Trace Java source through compilation, class-file generation and launcher/runtime resolution, with a repeatable Java 21 command.

## Prerequisites
A terminal, a JDK 21 installation and basic familiarity with files and command-line arguments.

## Example to compile and inspect
```java
class HelloCodivara {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Codivara" : args[0];
        System.out.println("Hello, " + name);
    }
}
```

## Lab steps
1. Save the example as `HelloCodivara.java`.
2. Compile it with `javac --release 21 -d out HelloCodivara.java` and inspect the generated class file.
3. Run `java -cp out HelloCodivara learner` and record the output.
4. Run `java HelloCodivara.java learner` to compare source-file mode.
5. Change the compiler target or introduce a dependency and explain which tool resolves it and at what stage.

## Challenge
Create a two-package Java 21 project, compile it into a clean output directory, and write down the exact compiler and launcher commands. Add a third-party dependency only after recording whether it belongs on the class path or module path.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
