# JDK, source files and program execution — Java reference

## Core contract
The JDK supplies the compiler, launcher, diagnostic and packaging tools; the JVM executes class files. `javac` translates source into class files, while `java` launches a class or module. Java 21 also supports source-file mode for a single source file. A reproducible build records the JDK vendor/build, `--release` target, dependencies, encoding and compiler flags.

## Worked example
```java
class HelloCodivara {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Codivara" : args[0];
        System.out.println("Hello, " + name);
    }
}
```

## Why the example works
The program has one entry point and no external dependencies. Compile with `javac --release 21 -d out HelloCodivara.java`, then run with `java -cp out HelloCodivara learner`. The source-file shortcut is `java HelloCodivara.java learner`; it does not replace a reproducible multi-module build.

## Boundary and failure analysis
A local JDK may be newer than the deployment runtime. Use `--release 21` to constrain language/API compatibility for Java 21, and test the produced artifact on the actual runtime image. Class path and module path are different resolution mechanisms; a dependency being available to the compiler does not guarantee that the runtime can resolve it.

## Common misconceptions
- Confusing the JDK with the JVM; the JDK contains development tools in addition to runtime components.
- Using a newer compiler without an explicit target and assuming the output runs on every older JVM.
- Treating IDE success as proof that CI and production use the same dependency graph and flags.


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

Code SHA-256: `447ecddf85571983f573af78303993f13c7e6f54d4a4d1f02a67d00b3f30a9ff`

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
