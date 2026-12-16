-- Codivara V41: topic-specific Java 21 reference, tutorial and interview drafts.

-- UPDATE-only: existing IDs and relationships are preserved; no inserts/deletes/schema changes.

-- All 36 records remain DRAFT; editorial and trusted-runner gates remain pending.

-- Rehearse against a backup and clean/existing schema before any application.

SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JDK, source files and program execution — Java reference',
    x.content_markdown='# JDK, source files and program execution — Java reference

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jdk-source-files-and-program-execution' AND x.slug='jdk-source-files-and-program-execution-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The javac Command — Configuring a Compilation', s.source_url='https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html', s.source_section_hint='Configuring a Compilation; source files; output directory; class path and module path',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jdk-source-files-and-program-execution-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JDK, source files and program execution — Java tutorial',
    x.content_markdown='# Practical lab: JDK, source files and program execution in Java 21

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jdk-source-files-and-program-execution' AND x.slug='jdk-source-files-and-program-execution-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The javac Command — Configuring a Compilation', s.source_url='https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html', s.source_section_hint='Configuring a Compilation; source files; output directory; class path and module path',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jdk-source-files-and-program-execution-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JDK, source files and program execution — Java interview',
    x.question_text='What is the difference between the JDK, `javac`, class files and the JVM, and how do you make a build target reproducible?',
    x.short_answer='The JDK is the development kit; `javac` compiles source into class files; the `java` launcher starts the selected class/module on a JVM. Pin the JDK and dependencies, compile with `--release 21`, record flags and test the resulting artifact on the intended runtime.',
    x.detailed_answer='Compilation and execution are separate stages. The compiler resolves source types and dependencies, then emits class files. At launch, the JVM loads, links and initializes classes as required. Class-path and module-path resolution affect both compilation and execution. A reliable pipeline starts from a clean checkout, uses a pinned JDK 21 toolchain, a deterministic dependency lock/versions policy, explicit compiler flags and the same runtime baseline used in deployment.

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

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
class HelloCodivara {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Codivara" : args[0];
        System.out.println("Hello, " + name);
    }
}
```',
    x.follow_up_questions='1. What does `javac --release 21` constrain?
2. When should dependencies be placed on the class path versus module path?
3. What is different about Java source-file mode?
4. Why can code compile locally and still fail at launch?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jdk-source-files-and-program-execution' AND x.slug='jdk-source-files-and-program-execution-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The javac Command — Configuring a Compilation', s.source_url='https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html', s.source_section_hint='Configuring a Compilation; source files; output directory; class path and module path',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jdk-source-files-and-program-execution-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Primitive types, references and operators — Java reference',
    x.content_markdown='# Primitive types, references and operators — Java reference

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='primitive-types-references-and-operators' AND x.slug='primitive-types-references-and-operators-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 4 — Types, Values, and Variables', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='primitive-types-references-and-operators-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Primitive types, references and operators — Java tutorial',
    x.content_markdown='# Practical lab: Primitive types, references and operators in Java 21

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='primitive-types-references-and-operators' AND x.slug='primitive-types-references-and-operators-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 4 — Types, Values, and Variables', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='primitive-types-references-and-operators-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Primitive types, references and operators — Java interview',
    x.question_text='Does Java pass objects by reference or by value? Demonstrate what happens when a method mutates an object and reassigns its parameter.',
    x.short_answer='Java always passes arguments by value. For an object, the argument value is a copy of the reference. Mutations through that reference can be observed by the caller, but assigning the parameter to a new object does not change the caller’s variable.',
    x.detailed_answer='The method receives a new local parameter variable. For primitives it contains a copied primitive value; for objects it contains a copied reference value. Both variables may initially refer to the same object. Mutating that object changes shared state, while rebinding the local parameter changes only the local variable. Strong answers also discuss unboxing null, numeric overflow and the conversion contexts defined by the JLS.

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

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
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
```',
    x.follow_up_questions='1. What does `final List<String>` guarantee and what does it not guarantee?
2. What happens when a nullable wrapper is unboxed?
3. How can integer overflow be detected?
4. Why is `new BigDecimal(double)` often unsuitable for decimal money input?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='primitive-types-references-and-operators' AND x.slug='primitive-types-references-and-operators-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 4 — Types, Values, and Variables', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='primitive-types-references-and-operators-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, arrays and strings — Java reference',
    x.content_markdown='# Control flow, arrays and strings — Java reference

## Core contract
Branching and loops select control paths; arrays are fixed-length objects whose indices are checked at runtime. `String` is immutable, so operations that appear to modify text return a new value. Use `StringBuilder` for repeated construction and explicit locale/charset choices when text crosses system boundaries.

## Worked example
```java
import java.util.Arrays;

class ArraysAndStrings {
    public static void main(String[] args) {
        int[] scores = {8, 5, 10};
        int total = 0;
        for (int score : scores) {
            if (score >= 6) total += score;
        }
        String label = "java";
        label.toUpperCase(); // The returned String is intentionally ignored.
        String normalized = label.toUpperCase(java.util.Locale.ROOT);
        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));
    }
}
```

## Why the example works
The enhanced for loop visits each array element. The call to `toUpperCase` does not mutate `label`; the returned String is captured in `normalized`. `Locale.ROOT` avoids language-specific casing changes for identifiers/protocol-like text.

## Boundary and failure analysis
Array indexing outside `[0, length)` throws `ArrayIndexOutOfBoundsException`; empty arrays need explicit handling. Text is Unicode, not simply a sequence of bytes or necessarily one UTF-16 code unit per user-perceived character. Charset decoding can fail or replace malformed input depending on the chosen API.

## Common misconceptions
- Expecting a String method to mutate the receiver.
- Using an array index without checking its range.
- Treating UTF-16 `char` units as complete Unicode code points or grapheme clusters.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 14 — Blocks and Statements](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html) — §14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return.
- [JLS Chapter 10 — Arrays](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html) — §10.1 array component types; §10.2 array variables; §10.4 array access.
- [String (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html) — String immutability; equality, substring and character sequence methods.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `533430932eb3804854f4e5203207d9d5c5ba7b1885570fa774e90d896f76d86c`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='control-flow-arrays-and-strings' AND x.slug='control-flow-arrays-and-strings-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 14 — Blocks and Statements', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html', s.source_section_hint='§14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='control-flow-arrays-and-strings-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, arrays and strings — Java tutorial',
    x.content_markdown='# Practical lab: Control flow, arrays and strings in Java 21

## Measurable outcome
Write predictable branch/loop logic and distinguish array bounds, String immutability and Unicode representation.

## Prerequisites
Basic Java expressions, loops, arrays and String methods.

## Example to compile and inspect
```java
import java.util.Arrays;

class ArraysAndStrings {
    public static void main(String[] args) {
        int[] scores = {8, 5, 10};
        int total = 0;
        for (int score : scores) {
            if (score >= 6) total += score;
        }
        String label = "java";
        label.toUpperCase(); // The returned String is intentionally ignored.
        String normalized = label.toUpperCase(java.util.Locale.ROOT);
        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));
    }
}
```

## Lab steps
1. Run the program and verify the selected-score total.
2. Assign the result of `toUpperCase` and compare it with the ignored call.
3. Test an empty array and an out-of-range index.
4. Build a string in a loop with `StringBuilder` and compare the intended content.
5. Add a supplementary Unicode code point and explain why `String.length()` counts UTF-16 code units.

## Challenge
Implement a summary function for an integer array that handles null, empty and large inputs, then write a text-normalization method that documents its locale and Unicode assumptions.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 14 — Blocks and Statements](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html) — §14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return.
- [JLS Chapter 10 — Arrays](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html) — §10.1 array component types; §10.2 array variables; §10.4 array access.
- [String (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html) — String immutability; equality, substring and character sequence methods.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='control-flow-arrays-and-strings' AND x.slug='control-flow-arrays-and-strings-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 14 — Blocks and Statements', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html', s.source_section_hint='§14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='control-flow-arrays-and-strings-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, arrays and strings — Java interview',
    x.question_text='Why does calling `String.toUpperCase()` not change the original string, and what boundary matters when iterating Unicode text?',
    x.short_answer='`String` is immutable; transformation methods return a new String. Unicode text is encoded in UTF-16 code units in Java strings, so a `char` is not always a full code point and a code point is not necessarily a grapheme cluster.',
    x.detailed_answer='Immutability prevents a String instance from changing after construction. Callers must keep the returned value. For user-facing text, code-point-aware iteration may be necessary, and even that may not align with grapheme clusters such as combining marks or joined emoji. Arrays are fixed length and index checked; code must handle empty inputs and bounds explicitly.

## Example to discuss
```java
import java.util.Arrays;

class ArraysAndStrings {
    public static void main(String[] args) {
        int[] scores = {8, 5, 10};
        int total = 0;
        for (int score : scores) {
            if (score >= 6) total += score;
        }
        String label = "java";
        label.toUpperCase(); // The returned String is intentionally ignored.
        String normalized = label.toUpperCase(java.util.Locale.ROOT);
        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));
    }
}
```

## Follow-up questions
1. What is the difference between `==` and `equals` for String?
2. When is StringBuilder appropriate?
3. What does String.length count?
4. How should a service choose a charset when reading external text?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 14 — Blocks and Statements](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html) — §14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return.
- [JLS Chapter 10 — Arrays](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html) — §10.1 array component types; §10.2 array variables; §10.4 array access.
- [String (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html) — String immutability; equality, substring and character sequence methods.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.util.Arrays;

class ArraysAndStrings {
    public static void main(String[] args) {
        int[] scores = {8, 5, 10};
        int total = 0;
        for (int score : scores) {
            if (score >= 6) total += score;
        }
        String label = "java";
        label.toUpperCase(); // The returned String is intentionally ignored.
        String normalized = label.toUpperCase(java.util.Locale.ROOT);
        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));
    }
}
```',
    x.follow_up_questions='1. What is the difference between `==` and `equals` for String?
2. When is StringBuilder appropriate?
3. What does String.length count?
4. How should a service choose a charset when reading external text?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='control-flow-arrays-and-strings' AND x.slug='control-flow-arrays-and-strings-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 14 — Blocks and Statements', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html', s.source_section_hint='§14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='control-flow-arrays-and-strings-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, objects, constructors and records — Java reference',
    x.content_markdown='# Classes, objects, constructors and records — Java reference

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='classes-objects-constructors-and-records' AND x.slug='classes-objects-constructors-and-records-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Class Declarations and Constructors', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='classes-objects-constructors-and-records-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, objects, constructors and records — Java tutorial',
    x.content_markdown='# Practical lab: Classes, objects, constructors and records in Java 21

## Measurable outcome
Choose appropriately between classes and records, and enforce constructor invariants at object creation.

## Prerequisites
Methods, fields, constructors, object references and immutable value types.

## Example to compile and inspect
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

## Lab steps
1. Compile the record example with Java 21.
2. Try a null currency and a negative amount and inspect the exception.
3. Compare two equal Money values with `equals`.
4. Add a mutable component and demonstrate why final component references do not imply deep immutability.
5. Design defensive-copy rules for a record that holds a collection.

## Challenge
Model an immutable `ProductPrice` value with currency and amount. Define scale/rounding policy explicitly, validate inputs in the canonical constructor, and add tests for null, negative and unsupported currency values.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='classes-objects-constructors-and-records' AND x.slug='classes-objects-constructors-and-records-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Class Declarations and Constructors', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='classes-objects-constructors-and-records-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, objects, constructors and records — Java interview',
    x.question_text='What does a Java record generate, and why is it not automatically deeply immutable?',
    x.short_answer='A record provides final component fields, accessors and value-oriented `equals`, `hashCode` and `toString` by default. Its component references are final, but referenced objects may be mutable; defensive copying is needed when deep immutability is required.',
    x.detailed_answer='Records are nominal data carriers with a restricted class model. A compact canonical constructor can validate parameters before the compiler assigns the component fields. Records cannot extend arbitrary classes but can implement interfaces. Their final fields do not freeze mutable objects stored in those fields, so defensive copies and immutable component types matter for safe value semantics.

## Example to discuss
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

## Follow-up questions
1. When should a normal class be preferred over a record?
2. What can a compact constructor validate?
3. Are record components deeply immutable?
4. How does equality differ from object identity?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 8 — Class Declarations and Constructors](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html) — §8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes.
- [Record (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html) — Record superclass contract and generated record members.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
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
```',
    x.follow_up_questions='1. When should a normal class be preferred over a record?
2. What can a compact constructor validate?
3. Are record components deeply immutable?
4. How does equality differ from object identity?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='classes-objects-constructors-and-records' AND x.slug='classes-objects-constructors-and-records-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Class Declarations and Constructors', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='classes-objects-constructors-and-records-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, interfaces and polymorphism — Java reference',
    x.content_markdown='# Inheritance, interfaces and polymorphism — Java reference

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='inheritance-interfaces-and-polymorphism' AND x.slug='inheritance-interfaces-and-polymorphism-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Inheritance and Overriding', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='inheritance-interfaces-and-polymorphism-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, interfaces and polymorphism — Java tutorial',
    x.content_markdown='# Practical lab: Inheritance, interfaces and polymorphism in Java 21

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='inheritance-interfaces-and-polymorphism' AND x.slug='inheritance-interfaces-and-polymorphism-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Inheritance and Overriding', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='inheritance-interfaces-and-polymorphism-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, interfaces and polymorphism — Java interview',
    x.question_text='How does dynamic dispatch work in Java, and how is overriding different from overloading and static method hiding?',
    x.short_answer='For an overridden instance method, the runtime class determines the implementation. Overloading is resolved at compile time based on available signatures and argument types. Static methods are hidden rather than dynamically overridden.',
    x.detailed_answer='A reference may have an interface or superclass compile-time type while pointing at a concrete subtype. A virtual instance method call dispatches to the most specific applicable override. Overload resolution occurs during compilation, and static method selection is based on the qualifying type. Safe polymorphism also requires each implementation to honor the shared behavioral contract.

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

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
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
```',
    x.follow_up_questions='1. Can Java classes inherit from two concrete classes?
2. How do default interface methods participate in method conflicts?
3. Why is composition often safer than inheritance?
4. What is the Liskov Substitution Principle?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='inheritance-interfaces-and-polymorphism' AND x.slug='inheritance-interfaces-and-polymorphism-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 8 — Inheritance and Overriding', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html', s.source_section_hint='§8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='inheritance-interfaces-and-polymorphism-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, packages and access control — Java reference',
    x.content_markdown='# Exceptions, packages and access control — Java reference

## Core contract
Checked exceptions are part of compile-time exception analysis; unchecked exceptions include RuntimeException and Error families. Catch only failures a layer can handle or translate with context. Packages group declarations; access modifiers define visibility, while modules can additionally control which packages are exported to other modules.

## Worked example
```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.StringReader;

class ExceptionBoundary {
    static int parseFirstLine(String text) throws IOException {
        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {
            String line = reader.readLine();
            if (line == null) throw new IllegalArgumentException("missing value");
            return Integer.parseInt(line);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(parseFirstLine("42\\n"));
        } catch (IOException ex) {
            throw new IllegalStateException("in-memory read failed", ex);
        }
    }
}
```

## Why the example works
Try-with-resources closes the reader automatically. The method declares the checked IOException, while malformed numeric input remains an unchecked NumberFormatException and absent input is reported as an argument contract violation.

## Boundary and failure analysis
Do not catch `Exception` broadly and silently continue. Preserve the original cause when translating errors. Access control is not authorization: package-private or private members do not replace service-level authentication, authorization and input validation.

## Common misconceptions
- Swallowing exceptions or logging and returning a success-shaped value.
- Treating every failure as checked or every RuntimeException as a programming bug.
- Assuming Java access modifiers secure HTTP endpoints or database rows.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 11 — Exceptions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html) — §11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling.
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.1 compilation units; §7.4 package declarations; §7.7 module declarations.
- [JLS Chapter 6 — Names and Accessibility](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html) — §6.6 access control; accessible members and types.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `292a5aea48ab59c87e5a42d29ad4ec3a6ffd80193a655ded9bcbac11edbcaaad`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='exceptions-packages-and-access-control' AND x.slug='exceptions-packages-and-access-control-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 11 — Exceptions', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html', s.source_section_hint='§11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='exceptions-packages-and-access-control-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, packages and access control — Java tutorial',
    x.content_markdown='# Practical lab: Exceptions, packages and access control in Java 21

## Measurable outcome
Design clear failure contracts, deterministic resource cleanup and appropriate package/access boundaries.

## Prerequisites
Methods, packages, checked/unchecked exceptions and basic file/resource handling.

## Example to compile and inspect
```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.StringReader;

class ExceptionBoundary {
    static int parseFirstLine(String text) throws IOException {
        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {
            String line = reader.readLine();
            if (line == null) throw new IllegalArgumentException("missing value");
            return Integer.parseInt(line);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(parseFirstLine("42\\n"));
        } catch (IOException ex) {
            throw new IllegalStateException("in-memory read failed", ex);
        }
    }
}
```

## Lab steps
1. Run the sample with valid and malformed input.
2. Trace the checked IOException declaration and unchecked NumberFormatException path.
3. Force an empty input and inspect the explicit argument exception.
4. Replace the in-memory reader with a file reader and add a test for a missing file.
5. Review a package API and decide which types should be public, package-private or private.

## Challenge
Create a repository adapter that distinguishes “not found” from infrastructure failure. Preserve the SQL exception as a cause, translate it at the application boundary and verify resources are always closed.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 11 — Exceptions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html) — §11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling.
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.1 compilation units; §7.4 package declarations; §7.7 module declarations.
- [JLS Chapter 6 — Names and Accessibility](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html) — §6.6 access control; accessible members and types.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='exceptions-packages-and-access-control' AND x.slug='exceptions-packages-and-access-control-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 11 — Exceptions', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html', s.source_section_hint='§11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='exceptions-packages-and-access-control-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, packages and access control — Java interview',
    x.question_text='How do checked and unchecked exceptions differ, and what is the role of try-with-resources?',
    x.short_answer='Checked exceptions are subject to compile-time handling/declaration rules; unchecked exceptions are RuntimeException or Error subtypes and are not required to be declared. Try-with-resources closes AutoCloseable resources even when the body fails, while preserving suppressed close failures.',
    x.detailed_answer='Use checked exceptions where callers are expected to make an explicit recovery decision, and unchecked exceptions for violated preconditions or failures that callers generally cannot reasonably recover from at that level. Translate exceptions at architectural boundaries while retaining the cause. Packages and modules organise APIs and access; they do not replace runtime security controls or endpoint authorization.

## Example to discuss
```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.StringReader;

class ExceptionBoundary {
    static int parseFirstLine(String text) throws IOException {
        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {
            String line = reader.readLine();
            if (line == null) throw new IllegalArgumentException("missing value");
            return Integer.parseInt(line);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(parseFirstLine("42\\n"));
        } catch (IOException ex) {
            throw new IllegalStateException("in-memory read failed", ex);
        }
    }
}
```

## Follow-up questions
1. What is the difference between `throw` and `throws`?
2. How are suppressed exceptions exposed?
3. When should an exception be translated?
4. Can Java package visibility enforce application authorization?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 11 — Exceptions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html) — §11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling.
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.1 compilation units; §7.4 package declarations; §7.7 module declarations.
- [JLS Chapter 6 — Names and Accessibility](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html) — §6.6 access control; accessible members and types.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.StringReader;

class ExceptionBoundary {
    static int parseFirstLine(String text) throws IOException {
        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {
            String line = reader.readLine();
            if (line == null) throw new IllegalArgumentException("missing value");
            return Integer.parseInt(line);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(parseFirstLine("42\\n"));
        } catch (IOException ex) {
            throw new IllegalStateException("in-memory read failed", ex);
        }
    }
}
```',
    x.follow_up_questions='1. What is the difference between `throw` and `throws`?
2. How are suppressed exceptions exposed?
3. When should an exception be translated?
4. Can Java package visibility enforce application authorization?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='exceptions-packages-and-access-control' AND x.slug='exceptions-packages-and-access-control-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 11 — Exceptions', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html', s.source_section_hint='§11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='exceptions-packages-and-access-control-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics and Collections Framework — Java reference',
    x.content_markdown='# Generics and Collections Framework — Java reference

## Core contract
Generics provide compile-time constraints and reusable abstractions. Most Java generic type arguments are erased at runtime, so parameterized types do not provide ordinary reified element-type checks. Choose a collection by its contract: List preserves order and permits duplicates, Set models uniqueness, and Map associates keys with values.

## Worked example
```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class CollectionsDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));
        Map<String, Integer> counts = new HashMap<>();
        for (String name : names) counts.merge(name, 1, Integer::sum);
        System.out.println(counts);
    }
}
```

## Why the example works
The generic List and Map types constrain operations at compile time. `merge` expresses frequency accumulation without a separate contains/get/put sequence. HashMap iteration order is unspecified, so the printed key order is not a contract.

## Boundary and failure analysis
Type erasure means `new List<String>[10]` is not permitted as a general array creation and raw types can reintroduce heap pollution. `HashMap` does not promise iteration order or thread safety. Use immutable snapshots or concurrent collections when the ownership/concurrency model requires them.

## Common misconceptions
- Using raw collections and casting every element.
- Expecting generic type arguments to be directly available at runtime.
- Relying on HashMap iteration order or using a non-concurrent map across racing writers.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS §4.5 — Parameterized Types and Type Erasure](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) — §4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types.
- [The Collections Framework Overview](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html) — Framework interfaces, implementations, algorithms and design goals.
- [Map (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html) — Key uniqueness, value mapping, default methods and null behavior by implementation.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `aeb3180dd6d49cb45e255b475d7f940f1280f579b1490ae7245f4fe84fb144ad`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='generics-and-collections-framework' AND x.slug='generics-and-collections-framework-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS §4.5 — Parameterized Types and Type Erasure', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='generics-and-collections-framework-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics and Collections Framework — Java tutorial',
    x.content_markdown='# Practical lab: Generics and Collections Framework in Java 21

## Measurable outcome
Select the right collection abstraction and explain generic type safety, erasure and collection ownership.

## Prerequisites
Interfaces, arrays, type parameters and basic algorithmic complexity.

## Example to compile and inspect
```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class CollectionsDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));
        Map<String, Integer> counts = new HashMap<>();
        for (String name : names) counts.merge(name, 1, Integer::sum);
        System.out.println(counts);
    }
}
```

## Lab steps
1. Run the frequency counter and inspect the count values.
2. Replace HashMap with LinkedHashMap if encounter order is a real requirement.
3. Try to add an integer to `List<String>` and observe the compile-time error.
4. Discuss why an array of parameterized List<String> cannot be created directly.
5. Add concurrent updates and select a suitable concurrency strategy.

## Challenge
Implement a typed in-memory index from user ID to user record. Document null policy, iteration-order needs, lookup complexity, mutability, defensive-copy behavior and concurrency assumptions.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS §4.5 — Parameterized Types and Type Erasure](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) — §4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types.
- [The Collections Framework Overview](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html) — Framework interfaces, implementations, algorithms and design goals.
- [Map (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html) — Key uniqueness, value mapping, default methods and null behavior by implementation.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='generics-and-collections-framework' AND x.slug='generics-and-collections-framework-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS §4.5 — Parameterized Types and Type Erasure', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='generics-and-collections-framework-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics and Collections Framework — Java interview',
    x.question_text='What is type erasure, and how should a developer choose between List, Set and Map?',
    x.short_answer='Type erasure translates most generic type information into non-parameterized runtime forms while retaining compile-time checks and necessary casts. Choose List for ordered sequences/duplicates, Set for uniqueness, and Map for key-to-value associations; then select an implementation based on ordering, performance, null and concurrency contracts.',
    x.detailed_answer='Generics move many type errors to compile time, but Java does not generally retain `List<String>` as a distinct runtime class from `List<Integer>`. This affects generic arrays, `instanceof` and overload design. Collection interfaces express behavior, while implementations define iteration/order/performance and concurrency details. A correct design documents ownership, mutation, null policy and synchronization.

## Example to discuss
```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class CollectionsDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));
        Map<String, Integer> counts = new HashMap<>();
        for (String name : names) counts.merge(name, 1, Integer::sum);
        System.out.println(counts);
    }
}
```

## Follow-up questions
1. Why are generic arrays restricted?
2. What is heap pollution?
3. How does `? extends T` differ from `? super T`?
4. When should ConcurrentHashMap be selected?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS §4.5 — Parameterized Types and Type Erasure](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) — §4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types.
- [The Collections Framework Overview](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html) — Framework interfaces, implementations, algorithms and design goals.
- [Map (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html) — Key uniqueness, value mapping, default methods and null behavior by implementation.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class CollectionsDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));
        Map<String, Integer> counts = new HashMap<>();
        for (String name : names) counts.merge(name, 1, Integer::sum);
        System.out.println(counts);
    }
}
```',
    x.follow_up_questions='1. Why are generic arrays restricted?
2. What is heap pollution?
3. How does `? extends T` differ from `? super T`?
4. When should ConcurrentHashMap be selected?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='generics-and-collections-framework' AND x.slug='generics-and-collections-framework-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS §4.5 — Parameterized Types and Type Erasure', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html', s.source_section_hint='§4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='generics-and-collections-framework-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Lambdas, functional interfaces and Stream API — Java reference',
    x.content_markdown='# Lambdas, functional interfaces and Stream API — Java reference

## Core contract
A lambda expression is target-typed to a functional interface. A stream pipeline is a declarative aggregate computation with a source, zero or more intermediate operations and a terminal operation. Streams are not collections; pipelines are generally lazy until a terminal operation is invoked and should avoid interfering with their source or relying on side effects.

## Worked example
```java
import java.util.List;

class StreamPipelineDemo {
    public static void main(String[] args) {
        List<Integer> scores = List.of(80, 55, 92, 80);
        int totalPassed = scores.stream()
                .filter(score -> score >= 60)
                .mapToInt(Integer::intValue)
                .sum();
        System.out.println(totalPassed);
    }
}
```

## Why the example works
The predicate is a lambda targeting Predicate<Integer>; the method reference maps an Integer to an int; the terminal sum evaluates the pipeline. Primitive specialization avoids boxing each mapped result into a Stream<Integer>.

## Boundary and failure analysis
A stream should not be consumed twice. Do not mutate the stream source while traversing it or depend on execution order in parallel operations. Parallel streams are not automatically faster; benchmark under realistic data size and work granularity.

## Common misconceptions
- Treating intermediate operations as immediately executed.
- Using shared mutable state inside `map` or `forEach`.
- Assuming parallel streams always improve throughput or preserve encounter order in every terminal operation.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 9 — Functional Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html) — §9.8 functional interfaces; function descriptors and inherited abstract methods.
- [JLS Chapter 15 — Lambda Expressions and Method References](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html) — §15.13 method references; §15.27 lambda expressions; target typing.
- [Stream (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html) — Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `b0a8ed1d56b98a1fff7ff61ef55c513fba6bf0a2a34e53875f81e17cc3f86478`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='lambdas-functional-interfaces-and-stream-api' AND x.slug='lambdas-functional-interfaces-and-stream-api-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 9 — Functional Interfaces', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html', s.source_section_hint='§9.8 functional interfaces; function descriptors and inherited abstract methods',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='lambdas-functional-interfaces-and-stream-api-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Lambdas, functional interfaces and Stream API — Java tutorial',
    x.content_markdown='# Practical lab: Lambdas, functional interfaces and Stream API in Java 21

## Measurable outcome
Build readable stream pipelines and identify laziness, terminal consumption, side-effect and parallelism boundaries.

## Prerequisites
Generics, collections, interfaces, lambdas and method references.

## Example to compile and inspect
```java
import java.util.List;

class StreamPipelineDemo {
    public static void main(String[] args) {
        List<Integer> scores = List.of(80, 55, 92, 80);
        int totalPassed = scores.stream()
                .filter(score -> score >= 60)
                .mapToInt(Integer::intValue)
                .sum();
        System.out.println(totalPassed);
    }
}
```

## Lab steps
1. Run the pipeline and calculate its output manually.
2. Add `peek` only for temporary diagnostics and explain why it should not carry business logic.
3. Attempt to reuse the same stream and observe the single-use contract.
4. Compare sequential and parallel execution without asserting a speedup.
5. Rewrite a side-effecting operation as a pure transformation.

## Challenge
Build a report pipeline that filters valid orders, groups by customer, and computes totals. Define null/invalid-data policy, ensure no shared mutation and compare the result with a simple loop implementation.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 9 — Functional Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html) — §9.8 functional interfaces; function descriptors and inherited abstract methods.
- [JLS Chapter 15 — Lambda Expressions and Method References](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html) — §15.13 method references; §15.27 lambda expressions; target typing.
- [Stream (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html) — Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='lambdas-functional-interfaces-and-stream-api' AND x.slug='lambdas-functional-interfaces-and-stream-api-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 9 — Functional Interfaces', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html', s.source_section_hint='§9.8 functional interfaces; function descriptors and inherited abstract methods',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='lambdas-functional-interfaces-and-stream-api-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Lambdas, functional interfaces and Stream API — Java interview',
    x.question_text='What makes an interface functional, and how does a Stream pipeline execute?',
    x.short_answer='A functional interface has one logical abstract method (excluding public Object methods), so lambdas and method references can target it. A stream pipeline combines a source, lazy intermediate operations and a terminal operation that triggers traversal and produces a result or side effect.',
    x.detailed_answer='The compiler uses target typing to determine the functional interface and its function descriptor. Stream intermediate operations build a pipeline description; a terminal operation triggers evaluation. Streams are single-use and should not be interfered with while being queried. Parallel execution changes scheduling and can expose unsafe side effects, so prefer stateless operations and measure before opting into parallelism.

## Example to discuss
```java
import java.util.List;

class StreamPipelineDemo {
    public static void main(String[] args) {
        List<Integer> scores = List.of(80, 55, 92, 80);
        int totalPassed = scores.stream()
                .filter(score -> score >= 60)
                .mapToInt(Integer::intValue)
                .sum();
        System.out.println(totalPassed);
    }
}
```

## Follow-up questions
1. What is a functional interface?
2. Why is a stream single-use?
3. When are intermediate operations evaluated?
4. What makes a parallel stream operation unsafe?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 9 — Functional Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html) — §9.8 functional interfaces; function descriptors and inherited abstract methods.
- [JLS Chapter 15 — Lambda Expressions and Method References](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html) — §15.13 method references; §15.27 lambda expressions; target typing.
- [Stream (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html) — Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.util.List;

class StreamPipelineDemo {
    public static void main(String[] args) {
        List<Integer> scores = List.of(80, 55, 92, 80);
        int totalPassed = scores.stream()
                .filter(score -> score >= 60)
                .mapToInt(Integer::intValue)
                .sum();
        System.out.println(totalPassed);
    }
}
```',
    x.follow_up_questions='1. What is a functional interface?
2. Why is a stream single-use?
3. When are intermediate operations evaluated?
4. What makes a parallel stream operation unsafe?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='lambdas-functional-interfaces-and-stream-api' AND x.slug='lambdas-functional-interfaces-and-stream-api-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 9 — Functional Interfaces', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html', s.source_section_hint='§9.8 functional interfaces; function descriptors and inherited abstract methods',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='lambdas-functional-interfaces-and-stream-api-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Concurrency, threads and virtual threads — Java reference',
    x.content_markdown='# Concurrency, threads and virtual threads — Java reference

## Core contract
Concurrency concerns overlapping tasks; parallelism concerns simultaneous execution. Shared mutable state requires a correctness mechanism such as confinement, immutability, locks, atomics or concurrent collections. Java 21 virtual threads are lightweight threads suited to high-concurrency tasks that spend much of their time blocked on I/O; they do not make CPU-bound computation faster.

## Worked example
```java
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class VirtualThreadDemo {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            Future<String> first = executor.submit(() -> "catalog");
            Future<String> second = executor.submit(() -> "orders");
            System.out.println(first.get() + ":" + second.get());
        }
    }
}
```

## Why the example works
The executor creates a virtual thread for each submitted task. `Future.get` waits for completion and propagates task failure through an execution exception. Closing the executor waits for submitted work according to the ExecutorService lifecycle contract.

## Boundary and failure analysis
Virtual threads improve scalability for blocking I/O workloads, not CPU throughput. They are not a reason to remove back-pressure: limit access to scarce downstream resources with semaphores, connection pools and request limits. Interruption and cancellation must propagate intentionally.

## Common misconceptions
- Calling virtual threads “faster threads”.
- Pooling virtual threads as though they were scarce platform threads.
- Assuming a virtual thread removes database connection, API quota or memory limits.
- Sharing mutable state without a happens-before/synchronization strategy.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Java Concurrency Tutorial](https://docs.oracle.com/en/java/javase/21/core/concurrency.html) — Concurrency utilities: executors, synchronization, locks, atomics and task execution.
- [Virtual Threads (Java SE 21)](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) — What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency.
- [Thread (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) — Platform and virtual thread lifecycle; builders and thread state.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `6d71932c9744ba238ff8ff6be73d110f3762a6dae62ea2034cf3896ea868424b`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='concurrency-threads-and-virtual-threads' AND x.slug='concurrency-threads-and-virtual-threads-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Java Concurrency Tutorial', s.source_url='https://docs.oracle.com/en/java/javase/21/core/concurrency.html', s.source_section_hint='Concurrency utilities: executors, synchronization, locks, atomics and task execution',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='concurrency-threads-and-virtual-threads-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Concurrency, threads and virtual threads — Java tutorial',
    x.content_markdown='# Practical lab: Concurrency, threads and virtual threads in Java 21

## Measurable outcome
Use Java 21 virtual threads appropriately and reason about shared-state visibility, cancellation and external resource limits.

## Prerequisites
Java 21 JDK, ExecutorService, exceptions and basic blocking I/O concepts.

## Example to compile and inspect
```java
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class VirtualThreadDemo {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            Future<String> first = executor.submit(() -> "catalog");
            Future<String> second = executor.submit(() -> "orders");
            System.out.println(first.get() + ":" + second.get());
        }
    }
}
```

## Lab steps
1. Run the example on Java 21 or later.
2. Submit one task that throws and inspect how `Future.get` reports it.
3. Add a semaphore around a simulated limited downstream service.
4. Compare the design with a fixed platform-thread pool for the same blocking workload.
5. Write down how interruption, task cancellation, timeout and executor shutdown are handled.

## Challenge
Build a fan-out service that requests three independent resources concurrently using virtual threads, applies an overall deadline, limits a downstream service to a fixed number of concurrent requests, and cancels remaining tasks after failure.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Java Concurrency Tutorial](https://docs.oracle.com/en/java/javase/21/core/concurrency.html) — Concurrency utilities: executors, synchronization, locks, atomics and task execution.
- [Virtual Threads (Java SE 21)](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) — What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency.
- [Thread (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) — Platform and virtual thread lifecycle; builders and thread state.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='concurrency-threads-and-virtual-threads' AND x.slug='concurrency-threads-and-virtual-threads-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Java Concurrency Tutorial', s.source_url='https://docs.oracle.com/en/java/javase/21/core/concurrency.html', s.source_section_hint='Concurrency utilities: executors, synchronization, locks, atomics and task execution',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='concurrency-threads-and-virtual-threads-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Concurrency, threads and virtual threads — Java interview',
    x.question_text='When should Java 21 virtual threads be used, and what problems do they not solve?',
    x.short_answer='Virtual threads are appropriate for high-throughput applications with many concurrent tasks that spend much of their time blocked, especially on I/O. They improve scalability/throughput rather than CPU speed or per-request latency, and they do not remove the need for resource limits, cancellation and synchronization.',
    x.detailed_answer='A virtual thread is a `Thread` scheduled by the Java runtime and not permanently tied to one OS thread. Blocking operations can suspend the virtual thread so its carrier can do other work. Use one virtual thread per task rather than pooling them. Bound database connections, remote quotas and memory separately, usually with semaphores or resource pools. Keep shared-state access correct and make shutdown/cancellation observable.

## Example to discuss
```java
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class VirtualThreadDemo {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            Future<String> first = executor.submit(() -> "catalog");
            Future<String> second = executor.submit(() -> "orders");
            System.out.println(first.get() + ":" + second.get());
        }
    }
}
```

## Follow-up questions
1. What is a carrier thread?
2. Why are virtual threads not a CPU speed optimization?
3. How should a downstream connection limit be enforced?
4. How do interruption and cancellation differ from merely timing out a caller?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Java Concurrency Tutorial](https://docs.oracle.com/en/java/javase/21/core/concurrency.html) — Concurrency utilities: executors, synchronization, locks, atomics and task execution.
- [Virtual Threads (Java SE 21)](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) — What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency.
- [Thread (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) — Platform and virtual thread lifecycle; builders and thread state.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class VirtualThreadDemo {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            Future<String> first = executor.submit(() -> "catalog");
            Future<String> second = executor.submit(() -> "orders");
            System.out.println(first.get() + ":" + second.get());
        }
    }
}
```',
    x.follow_up_questions='1. What is a carrier thread?
2. Why are virtual threads not a CPU speed optimization?
3. How should a downstream connection limit be enforced?
4. How do interruption and cancellation differ from merely timing out a caller?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='concurrency-threads-and-virtual-threads' AND x.slug='concurrency-threads-and-virtual-threads-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Java Concurrency Tutorial', s.source_url='https://docs.oracle.com/en/java/javase/21/core/concurrency.html', s.source_section_hint='Concurrency utilities: executors, synchronization, locks, atomics and task execution',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='concurrency-threads-and-virtual-threads-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JVM, class loading and memory areas — Java reference',
    x.content_markdown='# JVM, class loading and memory areas — Java reference

## Core contract
The JVM specification describes class-file structure and abstract runtime data areas. A JVM loads classes through class loaders, links them (including verification and preparation) and initializes them according to specified rules. Heap, per-thread stacks and method-area concepts are specification-level abstractions; concrete memory layout is implementation-specific.

## Worked example
```java
class ClassIdentityDemo {
    public static void main(String[] args) {
        Class<?> textType = String.class;
        ClassLoader loader = textType.getClassLoader();
        System.out.println(textType.getName());
        System.out.println(loader == null ? "bootstrap loader" : loader.getName());
    }
}
```

## Why the example works
The example inspects the runtime Class object and its defining loader. A null loader for bootstrap-loaded classes is an API convention, not evidence that the class has no loader. It does not claim to measure heap or method-area layout.

## Boundary and failure analysis
The JVM specification intentionally leaves many implementation choices open. Do not equate the specification’s method area with a specific HotSpot native-memory region or assume every JVM uses the same object layout. Class identity includes both binary name and defining class loader.

## Common misconceptions
- Treating heap/stack diagrams as exact physical process memory maps.
- Assuming classes with the same binary name are always the same runtime type.
- Confusing loading, linking and initialization as one instantaneous action.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JVM Specification Chapter 2 — Runtime Data Areas](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html) — §2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool.
- [JVM Specification Chapter 5 — Loading, Linking and Initializing](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html) — §5.3 loading; §5.4 linking/verification; §5.5 initialization.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `f3668fc4f958f0758e8e3600ee52ec6894682e999271f69e0786bf8bc9e0cb7a`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jvm-class-loading-and-memory-areas' AND x.slug='jvm-class-loading-and-memory-areas-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JVM Specification Chapter 2 — Runtime Data Areas', s.source_url='https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html', s.source_section_hint='§2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jvm-class-loading-and-memory-areas-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JVM, class loading and memory areas — Java tutorial',
    x.content_markdown='# Practical lab: JVM, class loading and memory areas in Java 21

## Measurable outcome
Explain the JVM lifecycle and runtime data-area model without confusing specification guarantees with HotSpot implementation details.

## Prerequisites
Class files, class loaders, object references and basic process memory concepts.

## Example to compile and inspect
```java
class ClassIdentityDemo {
    public static void main(String[] args) {
        Class<?> textType = String.class;
        ClassLoader loader = textType.getClassLoader();
        System.out.println(textType.getName());
        System.out.println(loader == null ? "bootstrap loader" : loader.getName());
    }
}
```

## Lab steps
1. Run the class identity example on the target JDK.
2. Read the JVM specification’s runtime data-area section and list which areas are per-thread.
3. Draw loading, linking, verification, preparation and initialization as distinct lifecycle stages.
4. Explain why two class loaders can define distinct types with the same binary name.
5. Inspect class-loader diagnostics for a real application without claiming that one output reveals the full memory layout.

## Challenge
Create an isolated class-loading experiment with two class loaders that define the same binary class name from separate byte arrays. Record class identity and type-cast behavior; run only in a disposable lab because custom class loaders require careful lifecycle design.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JVM Specification Chapter 2 — Runtime Data Areas](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html) — §2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool.
- [JVM Specification Chapter 5 — Loading, Linking and Initializing](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html) — §5.3 loading; §5.4 linking/verification; §5.5 initialization.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jvm-class-loading-and-memory-areas' AND x.slug='jvm-class-loading-and-memory-areas-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JVM Specification Chapter 2 — Runtime Data Areas', s.source_url='https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html', s.source_section_hint='§2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jvm-class-loading-and-memory-areas-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='JVM, class loading and memory areas — Java interview',
    x.question_text='What are the JVM runtime data areas, and how does class loading differ from initialization?',
    x.short_answer='The JVM specification models per-thread PC registers and JVM stacks plus shared heap and method-area/runtime-constant-pool structures. Loading obtains the class representation; linking verifies and prepares it; initialization executes class initialization code. Physical memory layout is implementation-specific.',
    x.detailed_answer='The JVMS defines an abstract machine, not a single HotSpot memory diagram. Class loaders create runtime class identity; linking includes verification, preparation and resolution; initialization runs class initialization methods under specified synchronization rules. Heap objects are shared, while stacks and frames are per-thread. Native implementation structures and JIT code caches are not interchangeable with JVMS terms.

## Example to discuss
```java
class ClassIdentityDemo {
    public static void main(String[] args) {
        Class<?> textType = String.class;
        ClassLoader loader = textType.getClassLoader();
        System.out.println(textType.getName());
        System.out.println(loader == null ? "bootstrap loader" : loader.getName());
    }
}
```

## Follow-up questions
1. Which data areas are per-thread?
2. What happens during verification and preparation?
3. Why does class-loader identity matter?
4. Is the JVM method area the same as Metaspace?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JVM Specification Chapter 2 — Runtime Data Areas](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html) — §2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool.
- [JVM Specification Chapter 5 — Loading, Linking and Initializing](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html) — §5.3 loading; §5.4 linking/verification; §5.5 initialization.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
class ClassIdentityDemo {
    public static void main(String[] args) {
        Class<?> textType = String.class;
        ClassLoader loader = textType.getClassLoader();
        System.out.println(textType.getName());
        System.out.println(loader == null ? "bootstrap loader" : loader.getName());
    }
}
```',
    x.follow_up_questions='1. Which data areas are per-thread?
2. What happens during verification and preparation?
3. Why does class-loader identity matter?
4. Is the JVM method area the same as Metaspace?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='jvm-class-loading-and-memory-areas' AND x.slug='jvm-class-loading-and-memory-areas-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JVM Specification Chapter 2 — Runtime Data Areas', s.source_url='https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html', s.source_section_hint='§2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='jvm-class-loading-and-memory-areas-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection and performance tuning — Java reference',
    x.content_markdown='# Garbage collection and performance tuning — Java reference

## Core contract
Garbage collection reclaims heap memory that is no longer reachable under the collector’s reachability model. It does not close files, sockets or database connections and does not guarantee when memory is reclaimed. Performance tuning starts with an objective (latency, throughput, footprint), representative workload, logs/profiles and a repeatable baseline—not with random flag changes.

## Worked example
```java
import java.lang.management.ManagementFactory;

class HeapSnapshot {
    public static void main(String[] args) {
        var runtime = Runtime.getRuntime();
        long used = runtime.totalMemory() - runtime.freeMemory();
        long max = runtime.maxMemory();
        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()
                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))
                .sum();
        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);
    }
}
```

## Why the example works
The code samples coarse JVM management counters without forcing collection. Values are point-in-time observations and can change immediately; collection counts may be unavailable from a bean and are normalized only for display.

## Boundary and failure analysis
Heap usage is not total process memory. Native memory, metaspace, thread stacks, direct buffers and mapped files also matter. GC counters and time are collector-specific approximations. Use unified GC logs, Java Flight Recorder and workload-level latency/throughput metrics before changing collector settings.

## Common misconceptions
- Calling `System.gc()` as a production tuning strategy.
- Assuming a lower heap-used snapshot proves a faster application.
- Treating garbage collection as deterministic resource cleanup.
- Tuning from a microbenchmark that does not represent production allocation and concurrency.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Introduction to Garbage Collection Tuning (Java SE 21)](https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html) — What a garbage collector does; collector goals and selection.
- [The java Command — Garbage Collection Options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) — Advanced Garbage Collection Options; unified logging and diagnostic options.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `313528b2e36e06ae9337fee849803e7be73cb6132bcf50fc892c7dea2493c42f`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='garbage-collection-and-performance-tuning' AND x.slug='garbage-collection-and-performance-tuning-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Introduction to Garbage Collection Tuning (Java SE 21)', s.source_url='https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html', s.source_section_hint='What a garbage collector does; collector goals and selection',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='garbage-collection-and-performance-tuning-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection and performance tuning — Java tutorial',
    x.content_markdown='# Practical lab: Garbage collection and performance tuning in Java 21

## Measurable outcome
Establish evidence-driven GC diagnosis and distinguish heap reachability from deterministic resource lifecycle.

## Prerequisites
JVM memory model, application metrics and basic performance measurement.

## Example to compile and inspect
```java
import java.lang.management.ManagementFactory;

class HeapSnapshot {
    public static void main(String[] args) {
        var runtime = Runtime.getRuntime();
        long used = runtime.totalMemory() - runtime.freeMemory();
        long max = runtime.maxMemory();
        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()
                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))
                .sum();
        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);
    }
}
```

## Lab steps
1. Run the snapshot repeatedly and observe that values vary.
2. Capture a baseline under a representative workload.
3. Enable unified GC logging in a test environment and relate pauses to request latency.
4. Record allocation rate, live-set size, pause distribution, throughput and process RSS.
5. Change one collector/heap parameter at a time and compare with the same workload and warm-up.

## Challenge
Prepare a GC investigation report for a service that experiences latency spikes. Define an objective, capture GC logs and JFR under load, correlate allocation and pause behavior with p95/p99 latency, and recommend a reversible change only if the evidence supports it.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Introduction to Garbage Collection Tuning (Java SE 21)](https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html) — What a garbage collector does; collector goals and selection.
- [The java Command — Garbage Collection Options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) — Advanced Garbage Collection Options; unified logging and diagnostic options.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='garbage-collection-and-performance-tuning' AND x.slug='garbage-collection-and-performance-tuning-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Introduction to Garbage Collection Tuning (Java SE 21)', s.source_url='https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html', s.source_section_hint='What a garbage collector does; collector goals and selection',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='garbage-collection-and-performance-tuning-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection and performance tuning — Java interview',
    x.question_text='Why is garbage collection not a replacement for closing resources, and how should GC tuning begin?',
    x.short_answer='GC reclaims unreachable heap objects but does not guarantee deterministic cleanup of external resources. Tuning should begin with measurable goals, representative workload, GC logs/profiling and a repeatable baseline; tune one variable and validate the whole service.',
    x.detailed_answer='Garbage collection controls heap object reclamation, not file/socket/transaction lifecycles. Use try-with-resources and explicit close semantics for external resources. Heap-used metrics alone do not show process memory or user experience. Collect pauses, allocation rate, live-set and service latency under realistic load. Compare collector and heap settings against the same workload and preserve rollback capability.

## Example to discuss
```java
import java.lang.management.ManagementFactory;

class HeapSnapshot {
    public static void main(String[] args) {
        var runtime = Runtime.getRuntime();
        long used = runtime.totalMemory() - runtime.freeMemory();
        long max = runtime.maxMemory();
        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()
                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))
                .sum();
        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);
    }
}
```

## Follow-up questions
1. What is the difference between heap and process memory?
2. Why is System.gc not a reliable cleanup mechanism?
3. Which metrics matter for GC tuning?
4. How can Java Flight Recorder help diagnose allocation pressure?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [Introduction to Garbage Collection Tuning (Java SE 21)](https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html) — What a garbage collector does; collector goals and selection.
- [The java Command — Garbage Collection Options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) — Advanced Garbage Collection Options; unified logging and diagnostic options.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.lang.management.ManagementFactory;

class HeapSnapshot {
    public static void main(String[] args) {
        var runtime = Runtime.getRuntime();
        long used = runtime.totalMemory() - runtime.freeMemory();
        long max = runtime.maxMemory();
        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()
                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))
                .sum();
        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);
    }
}
```',
    x.follow_up_questions='1. What is the difference between heap and process memory?
2. Why is System.gc not a reliable cleanup mechanism?
3. Which metrics matter for GC tuning?
4. How can Java Flight Recorder help diagnose allocation pressure?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='garbage-collection-and-performance-tuning' AND x.slug='garbage-collection-and-performance-tuning-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Introduction to Garbage Collection Tuning (Java SE 21)', s.source_url='https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html', s.source_section_hint='What a garbage collector does; collector goals and selection',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='garbage-collection-and-performance-tuning-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, annotations, modules and I/O — Java reference',
    x.content_markdown='# Reflection, annotations, modules and I/O — Java reference

## Core contract
Reflection inspects runtime classes, constructors, fields, methods and annotations. Annotation visibility depends on retention policy; runtime frameworks commonly require `RetentionPolicy.RUNTIME`. The module system controls readability and package exports/opens. I/O resources should be closed deterministically with try-with-resources; paths and serialized metadata remain trust boundaries.

## Worked example
```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@interface Audited { String value(); }

class AccountService {
    @Audited("read-account")
    public void readAccount() { }
}

class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Method method = AccountService.class.getMethod("readAccount");
        Audited marker = method.getAnnotation(Audited.class);
        System.out.println(marker.value());
    }
}
```

## Why the example works
Runtime retention makes the annotation available through reflection. The method is public and discoverable through `getMethod`; a non-public member or a non-open module can impose additional reflective-access constraints.

## Boundary and failure analysis
Do not assume reflection can bypass module encapsulation or security checks. Avoid using arbitrary user input as a class name or file path. Annotation metadata is not authorization by itself; the consuming framework must validate it and enforce policy.

## Common misconceptions
- Using SOURCE or CLASS retention when runtime reflection is required.
- Assuming deep reflection always works across module boundaries.
- Treating annotations as executable policy without validating the framework that interprets them.
- Failing to close streams or validate paths.


## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility.
- [AnnotatedElement (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html) — Runtime-visible annotations and annotation lookup methods.
- [Files (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) — File read/write APIs; resource and path handling.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.

Code SHA-256: `b515178a0068f365ac24db9b94c1cfb16d86a9194093aba42c9a18ed779d1afe`
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='reflection-annotations-modules-and-i-o' AND x.slug='reflection-annotations-modules-and-i-o-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 7 — Packages and Modules', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html', s.source_section_hint='§7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='reflection-annotations-modules-and-i-o-reference')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, annotations, modules and I/O — Java tutorial',
    x.content_markdown='# Practical lab: Reflection, annotations, modules and I/O in Java 21

## Measurable outcome
Use reflection and runtime annotations deliberately while respecting modules, access rules and safe I/O lifecycle.

## Prerequisites
Classes, interfaces, annotations, packages and basic file operations.

## Example to compile and inspect
```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@interface Audited { String value(); }

class AccountService {
    @Audited("read-account")
    public void readAccount() { }
}

class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Method method = AccountService.class.getMethod("readAccount");
        Audited marker = method.getAnnotation(Audited.class);
        System.out.println(marker.value());
    }
}
```

## Lab steps
1. Compile and run the annotation example.
2. Change retention to CLASS and observe runtime lookup behavior.
3. Replace `getMethod` with a private method and discuss accessible-object/module constraints.
4. Create a temporary file and read it with `Files.readString` using an explicit charset.
5. Document how an application allowlists reflective targets and confines filesystem paths.

## Challenge
Build a small annotation-driven handler registry that accepts only public methods on a fixed set of application classes. Add validation for duplicate routes and explicit file/resource cleanup; explain what module exports/opens are required.

## Expected learning evidence
Record the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility.
- [AnnotatedElement (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html) — Runtime-visible annotations and annotation lookup methods.
- [Files (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) — File read/write APIs; resource and path handling.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='reflection-annotations-modules-and-i-o' AND x.slug='reflection-annotations-modules-and-i-o-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 7 — Packages and Modules', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html', s.source_section_hint='§7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='reflection-annotations-modules-and-i-o-practical-lab')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, annotations, modules and I/O — Java interview',
    x.question_text='How do annotation retention, reflection and the Java module system interact?',
    x.short_answer='Reflection exposes runtime type/member metadata. Annotations are available at runtime only when retained with `RetentionPolicy.RUNTIME`. JPMS readability, exports and opens govern access to packages and reflective access; reflection is not a universal bypass.',
    x.detailed_answer='Annotations are metadata interpreted by compilers, tools or frameworks; the annotation does not enforce authorization by itself. Reflection uses Class and member APIs subject to access checks and module encapsulation. `exports` makes public types accessible to dependent modules, while `opens` supports deep reflective access to a package. I/O should use explicit encodings and deterministic resource closure, with path validation at trust boundaries.

## Example to discuss
```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@interface Audited { String value(); }

class AccountService {
    @Audited("read-account")
    public void readAccount() { }
}

class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Method method = AccountService.class.getMethod("readAccount");
        Audited marker = method.getAnnotation(Audited.class);
        System.out.println(marker.value());
    }
}
```

## Follow-up questions
1. What does `RetentionPolicy.RUNTIME` do?
2. What is the difference between exports and opens?
3. Why can setAccessible fail across modules?
4. Why should file streams be closed explicitly?

## Evaluation rubric
A strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation.

## Verification and safety gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- Trusted runner: PENDING_TRUSTED_RUNNER
- Live database/migration verification: PENDING_MYSQL_FLYWAY

## Source sections checked
- [JLS Chapter 7 — Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — §7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility.
- [AnnotatedElement (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html) — Runtime-visible annotations and annotation lookup methods.
- [Files (Java SE 21 API)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) — File read/write APIs; resource and path handling.

Source edition: Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21. Sources opened and checked: 2026-11-15. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.',
    x.code_example='```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@interface Audited { String value(); }

class AccountService {
    @Audited("read-account")
    public void readAccount() { }
}

class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Method method = AccountService.class.getMethod("readAccount");
        Audited marker = method.getAnnotation(Audited.class);
        System.out.println(marker.value());
    }
}
```',
    x.follow_up_questions='1. What does `RetentionPolicy.RUNTIME` do?
2. What is the difference between exports and opens?
3. Why can setAccessible fail across modules?
4. Why should file streams be closed explicitly?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='reflection-annotations-modules-and-i-o' AND x.slug='reflection-annotations-modules-and-i-o-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='JLS Chapter 7 — Packages and Modules', s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html', s.source_section_hint='§7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='reflection-annotations-modules-and-i-o-interview')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';
