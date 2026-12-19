#!/usr/bin/env python3
"""Author a substantive Java 21 Session 1 learning-track revision.

This only updates existing draft content/source records via SQL; it does not
change IDs, relationships, publication status, or runtime/security settings.
No .env paths are opened, read, modified or packaged.
"""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content/library/java'
CATALOGUE = ROOT / 'content/source-catalogue.json'
ACCESS_DATE = '2026-11-15'
EDITION = 'Java SE 21 baseline; Oracle JLS/JVMS/API documentation; virtual threads introduced in Java 21'
BASE = 'https://docs.oracle.com/javase/specs/jls/se21/html/'
API = 'https://docs.oracle.com/en/java/javase/21/docs/api/'

T = {
'jdk-source-files-and-program-execution': {
'refs': [
('The javac Command — Configuring a Compilation', 'https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html', 'Configuring a Compilation; source files; output directory; class path and module path'),
('The java Command — Source-File Mode', 'https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html', 'Using Source-File Mode to Launch Single-File Source-Code Programs; launcher options and source-version selection'),
],
'concept': 'The JDK supplies the compiler, launcher, diagnostic and packaging tools; the JVM executes class files. `javac` translates source into class files, while `java` launches a class or module. Java 21 also supports source-file mode for a single source file. A reproducible build records the JDK vendor/build, `--release` target, dependencies, encoding and compiler flags.',
'code': 'class HelloCodivara {\n    public static void main(String[] args) {\n        String name = args.length == 0 ? "Codivara" : args[0];\n        System.out.println("Hello, " + name);\n    }\n}',
'why': 'The program has one entry point and no external dependencies. Compile with `javac --release 21 -d out HelloCodivara.java`, then run with `java -cp out HelloCodivara learner`. The source-file shortcut is `java HelloCodivara.java learner`; it does not replace a reproducible multi-module build.',
'boundary': 'A local JDK may be newer than the deployment runtime. Use `--release 21` to constrain language/API compatibility for Java 21, and test the produced artifact on the actual runtime image. Class path and module path are different resolution mechanisms; a dependency being available to the compiler does not guarantee that the runtime can resolve it.',
'mistakes': ['Confusing the JDK with the JVM; the JDK contains development tools in addition to runtime components.', 'Using a newer compiler without an explicit target and assuming the output runs on every older JVM.', 'Treating IDE success as proof that CI and production use the same dependency graph and flags.'],
'goal': 'Trace Java source through compilation, class-file generation and launcher/runtime resolution, with a repeatable Java 21 command.',
'prereq': 'A terminal, a JDK 21 installation and basic familiarity with files and command-line arguments.',
'steps': ['Save the example as `HelloCodivara.java`.', 'Compile it with `javac --release 21 -d out HelloCodivara.java` and inspect the generated class file.', 'Run `java -cp out HelloCodivara learner` and record the output.', 'Run `java HelloCodivara.java learner` to compare source-file mode.', 'Change the compiler target or introduce a dependency and explain which tool resolves it and at what stage.'],
'exercise': 'Create a two-package Java 21 project, compile it into a clean output directory, and write down the exact compiler and launcher commands. Add a third-party dependency only after recording whether it belongs on the class path or module path.',
'question': 'What is the difference between the JDK, `javac`, class files and the JVM, and how do you make a build target reproducible?',
'short': 'The JDK is the development kit; `javac` compiles source into class files; the `java` launcher starts the selected class/module on a JVM. Pin the JDK and dependencies, compile with `--release 21`, record flags and test the resulting artifact on the intended runtime.',
'detailed': 'Compilation and execution are separate stages. The compiler resolves source types and dependencies, then emits class files. At launch, the JVM loads, links and initializes classes as required. Class-path and module-path resolution affect both compilation and execution. A reliable pipeline starts from a clean checkout, uses a pinned JDK 21 toolchain, a deterministic dependency lock/versions policy, explicit compiler flags and the same runtime baseline used in deployment.',
'follow': ['What does `javac --release 21` constrain?', 'When should dependencies be placed on the class path versus module path?', 'What is different about Java source-file mode?', 'Why can code compile locally and still fail at launch?']},
'primitive-types-references-and-operators': {
'refs': [
('JLS Chapter 4 — Types, Values, and Variables', BASE+'jls-4.html', '§4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables'),
('JLS Chapter 5 — Conversions and Contexts', BASE+'jls-5.html', '§5.1 primitive/reference conversions; §5.2 assignment context; §5.6 numeric contexts'),
],
'concept': 'Java is statically typed. Primitive variables hold primitive values; reference variables hold references to objects or `null`. Java passes every argument by value: for an object parameter, the copied value is the reference, so a method can mutate the referenced object but cannot reassign the caller’s variable. Numeric promotion, narrowing conversion, boxing and unboxing are context-defined.',
'code': 'import java.util.ArrayList;\nimport java.util.List;\n\nclass ValueSemantics {\n    static void change(int number, List<String> labels) {\n        number = 99;\n        labels.add("inside");\n        labels = new ArrayList<>();\n        labels.add("replacement");\n    }\n\n    public static void main(String[] args) {\n        int count = 3;\n        List<String> labels = new ArrayList<>();\n        change(count, labels);\n        System.out.println(count + ":" + labels);\n    }\n}',
'why': 'The method receives copies of `count` and the list reference. Reassigning local parameters does not reassign the caller’s variables; mutating the object reached through the copied reference remains visible to the caller.',
'boundary': 'Unboxing a null wrapper throws `NullPointerException`; integer arithmetic can overflow without an exception; floating-point values have rounding and special-value semantics. Use explicit range checks, exact decimal arithmetic such as `BigDecimal` for monetary values, and avoid assuming a cast validates input.',
'mistakes': ['Saying Java passes objects by reference; it passes the reference value by value.', 'Assuming `final` makes a referenced object immutable.', 'Ignoring unboxing null, integer overflow and floating-point rounding.'],
'goal': 'Explain Java value semantics precisely and identify conversion/overflow boundaries in code.',
'prereq': 'Variables, methods, primitive types and basic object construction.',
'steps': ['Run the program and record its output.', 'Explain why `count` remains unchanged while the list gains an element.', 'Add a null `Integer` and observe the unboxing boundary.', 'Try integer arithmetic near `Integer.MAX_VALUE` and check for wraparound.', 'Replace a floating-point price example with `BigDecimal` constructed from a decimal string.'],
'exercise': 'Write a method that updates a mutable `Order` object but cannot replace the caller’s reference. Add tests for null input, maximum integer values and exact money calculations.',
'question': 'Does Java pass objects by reference or by value? Demonstrate what happens when a method mutates an object and reassigns its parameter.',
'short': 'Java always passes arguments by value. For an object, the argument value is a copy of the reference. Mutations through that reference can be observed by the caller, but assigning the parameter to a new object does not change the caller’s variable.',
'detailed': 'The method receives a new local parameter variable. For primitives it contains a copied primitive value; for objects it contains a copied reference value. Both variables may initially refer to the same object. Mutating that object changes shared state, while rebinding the local parameter changes only the local variable. Strong answers also discuss unboxing null, numeric overflow and the conversion contexts defined by the JLS.',
'follow': ['What does `final List<String>` guarantee and what does it not guarantee?', 'What happens when a nullable wrapper is unboxed?', 'How can integer overflow be detected?', 'Why is `new BigDecimal(double)` often unsuitable for decimal money input?']},
'control-flow-arrays-and-strings': {
'refs': [
('JLS Chapter 14 — Blocks and Statements', BASE+'jls-14.html', '§14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return'),
('JLS Chapter 10 — Arrays', BASE+'jls-10.html', '§10.1 array component types; §10.2 array variables; §10.4 array access'),
('String (Java SE 21 API)', API+'java.base/java/lang/String.html', 'String immutability; equality, substring and character sequence methods'),
],
'concept': 'Branching and loops select control paths; arrays are fixed-length objects whose indices are checked at runtime. `String` is immutable, so operations that appear to modify text return a new value. Use `StringBuilder` for repeated construction and explicit locale/charset choices when text crosses system boundaries.',
'code': 'import java.util.Arrays;\n\nclass ArraysAndStrings {\n    public static void main(String[] args) {\n        int[] scores = {8, 5, 10};\n        int total = 0;\n        for (int score : scores) {\n            if (score >= 6) total += score;\n        }\n        String label = "java";\n        label.toUpperCase(); // The returned String is intentionally ignored.\n        String normalized = label.toUpperCase(java.util.Locale.ROOT);\n        System.out.println(total + ":" + normalized + ":" + Arrays.toString(scores));\n    }\n}',
'why': 'The enhanced for loop visits each array element. The call to `toUpperCase` does not mutate `label`; the returned String is captured in `normalized`. `Locale.ROOT` avoids language-specific casing changes for identifiers/protocol-like text.',
'boundary': 'Array indexing outside `[0, length)` throws `ArrayIndexOutOfBoundsException`; empty arrays need explicit handling. Text is Unicode, not simply a sequence of bytes or necessarily one UTF-16 code unit per user-perceived character. Charset decoding can fail or replace malformed input depending on the chosen API.',
'mistakes': ['Expecting a String method to mutate the receiver.', 'Using an array index without checking its range.', 'Treating UTF-16 `char` units as complete Unicode code points or grapheme clusters.'],
'goal': 'Write predictable branch/loop logic and distinguish array bounds, String immutability and Unicode representation.',
'prereq': 'Basic Java expressions, loops, arrays and String methods.',
'steps': ['Run the program and verify the selected-score total.', 'Assign the result of `toUpperCase` and compare it with the ignored call.', 'Test an empty array and an out-of-range index.', 'Build a string in a loop with `StringBuilder` and compare the intended content.', 'Add a supplementary Unicode code point and explain why `String.length()` counts UTF-16 code units.'],
'exercise': 'Implement a summary function for an integer array that handles null, empty and large inputs, then write a text-normalization method that documents its locale and Unicode assumptions.',
'question': 'Why does calling `String.toUpperCase()` not change the original string, and what boundary matters when iterating Unicode text?',
'short': '`String` is immutable; transformation methods return a new String. Unicode text is encoded in UTF-16 code units in Java strings, so a `char` is not always a full code point and a code point is not necessarily a grapheme cluster.',
'detailed': 'Immutability prevents a String instance from changing after construction. Callers must keep the returned value. For user-facing text, code-point-aware iteration may be necessary, and even that may not align with grapheme clusters such as combining marks or joined emoji. Arrays are fixed length and index checked; code must handle empty inputs and bounds explicitly.',
'follow': ['What is the difference between `==` and `equals` for String?', 'When is StringBuilder appropriate?', 'What does String.length count?', 'How should a service choose a charset when reading external text?']},
'classes-objects-constructors-and-records': {
'refs': [
('JLS Chapter 8 — Class Declarations and Constructors', BASE+'jls-8.html', '§8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes'),
('Record (Java SE 21 API)', API+'java.base/java/lang/Record.html', 'Record superclass contract and generated record members'),
],
'concept': 'A class declares state and behavior; each object has its own instance state. Constructors establish class invariants before the instance is used. A record is a restricted class intended as a transparent data aggregate: its component fields are final, accessors and value-oriented `equals`/`hashCode`/`toString` are generated unless explicitly declared. A record is shallowly immutable, not automatically deeply immutable.',
'code': 'import java.math.BigDecimal;\nimport java.util.Objects;\n\nrecord Money(String currency, BigDecimal amount) {\n    Money {\n        Objects.requireNonNull(currency, "currency");\n        Objects.requireNonNull(amount, "amount");\n        if (!currency.matches("[A-Z]{3}")) throw new IllegalArgumentException("currency");\n        if (amount.signum() < 0) throw new IllegalArgumentException("amount");\n    }\n}\n\nclass RecordInvariantDemo {\n    public static void main(String[] args) {\n        Money price = new Money("INR", new BigDecimal("125.00"));\n        System.out.println(price.currency() + " " + price.amount());\n    }\n}',
'why': 'The compact canonical constructor validates record components before the record is fully constructed. `BigDecimal` provides decimal arithmetic, and the record exposes a concise value-oriented API.',
'boundary': 'A record containing a mutable list or mutable date-like object can still expose mutable state. Defensive copying may be required. Constructor validation should establish invariants once; do not rely only on front-end validation or setters that can be bypassed.',
'mistakes': ['Treating records as ordinary mutable JavaBeans.', 'Assuming record immutability is deep.', 'Performing validation only in controllers instead of protecting invariants at domain boundaries.'],
'goal': 'Choose appropriately between classes and records, and enforce constructor invariants at object creation.',
'prereq': 'Methods, fields, constructors, object references and immutable value types.',
'steps': ['Compile the record example with Java 21.', 'Try a null currency and a negative amount and inspect the exception.', 'Compare two equal Money values with `equals`.', 'Add a mutable component and demonstrate why final component references do not imply deep immutability.', 'Design defensive-copy rules for a record that holds a collection.'],
'exercise': 'Model an immutable `ProductPrice` value with currency and amount. Define scale/rounding policy explicitly, validate inputs in the canonical constructor, and add tests for null, negative and unsupported currency values.',
'question': 'What does a Java record generate, and why is it not automatically deeply immutable?',
'short': 'A record provides final component fields, accessors and value-oriented `equals`, `hashCode` and `toString` by default. Its component references are final, but referenced objects may be mutable; defensive copying is needed when deep immutability is required.',
'detailed': 'Records are nominal data carriers with a restricted class model. A compact canonical constructor can validate parameters before the compiler assigns the component fields. Records cannot extend arbitrary classes but can implement interfaces. Their final fields do not freeze mutable objects stored in those fields, so defensive copies and immutable component types matter for safe value semantics.',
'follow': ['When should a normal class be preferred over a record?', 'What can a compact constructor validate?', 'Are record components deeply immutable?', 'How does equality differ from object identity?']},
'inheritance-interfaces-and-polymorphism': {
'refs': [
('JLS Chapter 8 — Inheritance and Overriding', BASE+'jls-8.html', '§8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding'),
('JLS Chapter 9 — Interfaces', BASE+'jls-9.html', '§9.1 interface declarations; §9.4 method declarations; §9.4.1 inheritance and overriding'),
],
'concept': 'Java classes have single class inheritance and may implement multiple interfaces. Instance method dispatch is dynamically selected according to the runtime class, while field access and static method hiding follow different rules. Interfaces model capabilities/contracts; composition is often preferable when reuse does not represent a true subtype relationship.',
'code': 'interface PaymentMethod {\n    String authorize(int amountInPaise);\n}\n\nfinal class CardPayment implements PaymentMethod {\n    public String authorize(int amountInPaise) {\n        return "CARD:" + amountInPaise;\n    }\n}\n\nfinal class UpiPayment implements PaymentMethod {\n    public String authorize(int amountInPaise) {\n        return "UPI:" + amountInPaise;\n    }\n}\n\nclass DispatchDemo {\n    static String process(PaymentMethod method) { return method.authorize(5000); }\n    public static void main(String[] args) {\n        PaymentMethod selected = new UpiPayment();\n        System.out.println(process(selected));\n    }\n}',
'why': 'The variable and method parameter use the interface type, so callers depend on the capability contract. At runtime the implementation of `authorize` is selected from the object’s actual class.',
'boundary': 'Substitutability requires behavioral compatibility, not merely matching method signatures. Implementations should preserve documented preconditions, postconditions and failure behavior. Do not use inheritance just to share code when the subtype cannot safely stand in for its parent.',
'mistakes': ['Confusing overloading with overriding.', 'Assuming static methods are dynamically dispatched.', 'Using inheritance for code reuse without checking the Liskov substitution expectation.'],
'goal': 'Design interface-based polymorphism and distinguish runtime overriding from compile-time overload selection.',
'prereq': 'Classes, interfaces, method signatures and object references.',
'steps': ['Compile and run the payment example.', 'Add a second implementation without changing `process`.', 'Add an overloaded method and show that overload selection depends on compile-time types.', 'Write a contract for invalid amount handling and ensure both implementations obey it.', 'Explain why a payment provider that requires extra mandatory state may not be a safe subtype of a generic payment method.'],
'exercise': 'Design a shipping-rate interface with two implementations. Keep policy selection separate from the calculation and test both through the interface without downcasting.',
'question': 'How does dynamic dispatch work in Java, and how is overriding different from overloading and static method hiding?',
'short': 'For an overridden instance method, the runtime class determines the implementation. Overloading is resolved at compile time based on available signatures and argument types. Static methods are hidden rather than dynamically overridden.',
'detailed': 'A reference may have an interface or superclass compile-time type while pointing at a concrete subtype. A virtual instance method call dispatches to the most specific applicable override. Overload resolution occurs during compilation, and static method selection is based on the qualifying type. Safe polymorphism also requires each implementation to honor the shared behavioral contract.',
'follow': ['Can Java classes inherit from two concrete classes?', 'How do default interface methods participate in method conflicts?', 'Why is composition often safer than inheritance?', 'What is the Liskov Substitution Principle?']},
'exceptions-packages-and-access-control': {
'refs': [
('JLS Chapter 11 — Exceptions', BASE+'jls-11.html', '§11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling'),
('JLS Chapter 7 — Packages and Modules', BASE+'jls-7.html', '§7.1 compilation units; §7.4 package declarations; §7.7 module declarations'),
('JLS Chapter 6 — Names and Accessibility', BASE+'jls-6.html', '§6.6 access control; accessible members and types'),
],
'concept': 'Checked exceptions are part of compile-time exception analysis; unchecked exceptions include RuntimeException and Error families. Catch only failures a layer can handle or translate with context. Packages group declarations; access modifiers define visibility, while modules can additionally control which packages are exported to other modules.',
'code': 'import java.io.BufferedReader;\nimport java.io.IOException;\nimport java.io.StringReader;\n\nclass ExceptionBoundary {\n    static int parseFirstLine(String text) throws IOException {\n        try (BufferedReader reader = new BufferedReader(new StringReader(text))) {\n            String line = reader.readLine();\n            if (line == null) throw new IllegalArgumentException("missing value");\n            return Integer.parseInt(line);\n        }\n    }\n\n    public static void main(String[] args) {\n        try {\n            System.out.println(parseFirstLine("42\\n"));\n        } catch (IOException ex) {\n            throw new IllegalStateException("in-memory read failed", ex);\n        }\n    }\n}',
'why': 'Try-with-resources closes the reader automatically. The method declares the checked IOException, while malformed numeric input remains an unchecked NumberFormatException and absent input is reported as an argument contract violation.',
'boundary': 'Do not catch `Exception` broadly and silently continue. Preserve the original cause when translating errors. Access control is not authorization: package-private or private members do not replace service-level authentication, authorization and input validation.',
'mistakes': ['Swallowing exceptions or logging and returning a success-shaped value.', 'Treating every failure as checked or every RuntimeException as a programming bug.', 'Assuming Java access modifiers secure HTTP endpoints or database rows.'],
'goal': 'Design clear failure contracts, deterministic resource cleanup and appropriate package/access boundaries.',
'prereq': 'Methods, packages, checked/unchecked exceptions and basic file/resource handling.',
'steps': ['Run the sample with valid and malformed input.', 'Trace the checked IOException declaration and unchecked NumberFormatException path.', 'Force an empty input and inspect the explicit argument exception.', 'Replace the in-memory reader with a file reader and add a test for a missing file.', 'Review a package API and decide which types should be public, package-private or private.'],
'exercise': 'Create a repository adapter that distinguishes “not found” from infrastructure failure. Preserve the SQL exception as a cause, translate it at the application boundary and verify resources are always closed.',
'question': 'How do checked and unchecked exceptions differ, and what is the role of try-with-resources?',
'short': 'Checked exceptions are subject to compile-time handling/declaration rules; unchecked exceptions are RuntimeException or Error subtypes and are not required to be declared. Try-with-resources closes AutoCloseable resources even when the body fails, while preserving suppressed close failures.',
'detailed': 'Use checked exceptions where callers are expected to make an explicit recovery decision, and unchecked exceptions for violated preconditions or failures that callers generally cannot reasonably recover from at that level. Translate exceptions at architectural boundaries while retaining the cause. Packages and modules organise APIs and access; they do not replace runtime security controls or endpoint authorization.',
'follow': ['What is the difference between `throw` and `throws`?', 'How are suppressed exceptions exposed?', 'When should an exception be translated?', 'Can Java package visibility enforce application authorization?']},
'generics-and-collections-framework': {
'refs': [
('JLS §4.5 — Parameterized Types and Type Erasure', BASE+'jls-4.html', '§4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types'),
('The Collections Framework Overview', API+'java.base/java/util/doc-files/coll-overview.html', 'Framework interfaces, implementations, algorithms and design goals'),
('Map (Java SE 21 API)', API+'java.base/java/util/Map.html', 'Key uniqueness, value mapping, default methods and null behavior by implementation'),
],
'concept': 'Generics provide compile-time constraints and reusable abstractions. Most Java generic type arguments are erased at runtime, so parameterized types do not provide ordinary reified element-type checks. Choose a collection by its contract: List preserves order and permits duplicates, Set models uniqueness, and Map associates keys with values.',
'code': 'import java.util.ArrayList;\nimport java.util.HashMap;\nimport java.util.List;\nimport java.util.Map;\n\nclass CollectionsDemo {\n    public static void main(String[] args) {\n        List<String> names = new ArrayList<>(List.of("Ari", "Mina", "Ari"));\n        Map<String, Integer> counts = new HashMap<>();\n        for (String name : names) counts.merge(name, 1, Integer::sum);\n        System.out.println(counts);\n    }\n}',
'why': 'The generic List and Map types constrain operations at compile time. `merge` expresses frequency accumulation without a separate contains/get/put sequence. HashMap iteration order is unspecified, so the printed key order is not a contract.',
'boundary': 'Type erasure means `new List<String>[10]` is not permitted as a general array creation and raw types can reintroduce heap pollution. `HashMap` does not promise iteration order or thread safety. Use immutable snapshots or concurrent collections when the ownership/concurrency model requires them.',
'mistakes': ['Using raw collections and casting every element.', 'Expecting generic type arguments to be directly available at runtime.', 'Relying on HashMap iteration order or using a non-concurrent map across racing writers.'],
'goal': 'Select the right collection abstraction and explain generic type safety, erasure and collection ownership.',
'prereq': 'Interfaces, arrays, type parameters and basic algorithmic complexity.',
'steps': ['Run the frequency counter and inspect the count values.', 'Replace HashMap with LinkedHashMap if encounter order is a real requirement.', 'Try to add an integer to `List<String>` and observe the compile-time error.', 'Discuss why an array of parameterized List<String> cannot be created directly.', 'Add concurrent updates and select a suitable concurrency strategy.'],
'exercise': 'Implement a typed in-memory index from user ID to user record. Document null policy, iteration-order needs, lookup complexity, mutability, defensive-copy behavior and concurrency assumptions.',
'question': 'What is type erasure, and how should a developer choose between List, Set and Map?',
'short': 'Type erasure translates most generic type information into non-parameterized runtime forms while retaining compile-time checks and necessary casts. Choose List for ordered sequences/duplicates, Set for uniqueness, and Map for key-to-value associations; then select an implementation based on ordering, performance, null and concurrency contracts.',
'detailed': 'Generics move many type errors to compile time, but Java does not generally retain `List<String>` as a distinct runtime class from `List<Integer>`. This affects generic arrays, `instanceof` and overload design. Collection interfaces express behavior, while implementations define iteration/order/performance and concurrency details. A correct design documents ownership, mutation, null policy and synchronization.',
'follow': ['Why are generic arrays restricted?', 'What is heap pollution?', 'How does `? extends T` differ from `? super T`?', 'When should ConcurrentHashMap be selected?']},
'lambdas-functional-interfaces-and-stream-api': {
'refs': [
('JLS Chapter 9 — Functional Interfaces', BASE+'jls-9.html', '§9.8 functional interfaces; function descriptors and inherited abstract methods'),
('JLS Chapter 15 — Lambda Expressions and Method References', BASE+'jls-15.html', '§15.13 method references; §15.27 lambda expressions; target typing'),
('Stream (Java SE 21 API)', API+'java.base/java/util/stream/Stream.html', 'Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints'),
],
'concept': 'A lambda expression is target-typed to a functional interface. A stream pipeline is a declarative aggregate computation with a source, zero or more intermediate operations and a terminal operation. Streams are not collections; pipelines are generally lazy until a terminal operation is invoked and should avoid interfering with their source or relying on side effects.',
'code': 'import java.util.List;\n\nclass StreamPipelineDemo {\n    public static void main(String[] args) {\n        List<Integer> scores = List.of(80, 55, 92, 80);\n        int totalPassed = scores.stream()\n                .filter(score -> score >= 60)\n                .mapToInt(Integer::intValue)\n                .sum();\n        System.out.println(totalPassed);\n    }\n}',
'why': 'The predicate is a lambda targeting Predicate<Integer>; the method reference maps an Integer to an int; the terminal sum evaluates the pipeline. Primitive specialization avoids boxing each mapped result into a Stream<Integer>.',
'boundary': 'A stream should not be consumed twice. Do not mutate the stream source while traversing it or depend on execution order in parallel operations. Parallel streams are not automatically faster; benchmark under realistic data size and work granularity.',
'mistakes': ['Treating intermediate operations as immediately executed.', 'Using shared mutable state inside `map` or `forEach`.', 'Assuming parallel streams always improve throughput or preserve encounter order in every terminal operation.'],
'goal': 'Build readable stream pipelines and identify laziness, terminal consumption, side-effect and parallelism boundaries.',
'prereq': 'Generics, collections, interfaces, lambdas and method references.',
'steps': ['Run the pipeline and calculate its output manually.', 'Add `peek` only for temporary diagnostics and explain why it should not carry business logic.', 'Attempt to reuse the same stream and observe the single-use contract.', 'Compare sequential and parallel execution without asserting a speedup.', 'Rewrite a side-effecting operation as a pure transformation.'],
'exercise': 'Build a report pipeline that filters valid orders, groups by customer, and computes totals. Define null/invalid-data policy, ensure no shared mutation and compare the result with a simple loop implementation.',
'question': 'What makes an interface functional, and how does a Stream pipeline execute?',
'short': 'A functional interface has one logical abstract method (excluding public Object methods), so lambdas and method references can target it. A stream pipeline combines a source, lazy intermediate operations and a terminal operation that triggers traversal and produces a result or side effect.',
'detailed': 'The compiler uses target typing to determine the functional interface and its function descriptor. Stream intermediate operations build a pipeline description; a terminal operation triggers evaluation. Streams are single-use and should not be interfered with while being queried. Parallel execution changes scheduling and can expose unsafe side effects, so prefer stateless operations and measure before opting into parallelism.',
'follow': ['What is a functional interface?', 'Why is a stream single-use?', 'When are intermediate operations evaluated?', 'What makes a parallel stream operation unsafe?']},
'concurrency-threads-and-virtual-threads': {
'refs': [
('Java Concurrency Tutorial', 'https://docs.oracle.com/en/java/javase/21/core/concurrency.html', 'Concurrency utilities: executors, synchronization, locks, atomics and task execution'),
('Virtual Threads (Java SE 21)', 'https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html', 'What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency'),
('Thread (Java SE 21 API)', API+'java.base/java/lang/Thread.html', 'Platform and virtual thread lifecycle; builders and thread state'),
],
'concept': 'Concurrency concerns overlapping tasks; parallelism concerns simultaneous execution. Shared mutable state requires a correctness mechanism such as confinement, immutability, locks, atomics or concurrent collections. Java 21 virtual threads are lightweight threads suited to high-concurrency tasks that spend much of their time blocked on I/O; they do not make CPU-bound computation faster.',
'code': 'import java.util.concurrent.Executors;\nimport java.util.concurrent.Future;\n\nclass VirtualThreadDemo {\n    public static void main(String[] args) throws Exception {\n        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {\n            Future<String> first = executor.submit(() -> "catalog");\n            Future<String> second = executor.submit(() -> "orders");\n            System.out.println(first.get() + ":" + second.get());\n        }\n    }\n}',
'why': 'The executor creates a virtual thread for each submitted task. `Future.get` waits for completion and propagates task failure through an execution exception. Closing the executor waits for submitted work according to the ExecutorService lifecycle contract.',
'boundary': 'Virtual threads improve scalability for blocking I/O workloads, not CPU throughput. They are not a reason to remove back-pressure: limit access to scarce downstream resources with semaphores, connection pools and request limits. Interruption and cancellation must propagate intentionally.',
'mistakes': ['Calling virtual threads “faster threads”.', 'Pooling virtual threads as though they were scarce platform threads.', 'Assuming a virtual thread removes database connection, API quota or memory limits.', 'Sharing mutable state without a happens-before/synchronization strategy.'],
'goal': 'Use Java 21 virtual threads appropriately and reason about shared-state visibility, cancellation and external resource limits.',
'prereq': 'Java 21 JDK, ExecutorService, exceptions and basic blocking I/O concepts.',
'steps': ['Run the example on Java 21 or later.', 'Submit one task that throws and inspect how `Future.get` reports it.', 'Add a semaphore around a simulated limited downstream service.', 'Compare the design with a fixed platform-thread pool for the same blocking workload.', 'Write down how interruption, task cancellation, timeout and executor shutdown are handled.'],
'exercise': 'Build a fan-out service that requests three independent resources concurrently using virtual threads, applies an overall deadline, limits a downstream service to a fixed number of concurrent requests, and cancels remaining tasks after failure.',
'question': 'When should Java 21 virtual threads be used, and what problems do they not solve?',
'short': 'Virtual threads are appropriate for high-throughput applications with many concurrent tasks that spend much of their time blocked, especially on I/O. They improve scalability/throughput rather than CPU speed or per-request latency, and they do not remove the need for resource limits, cancellation and synchronization.',
'detailed': 'A virtual thread is a `Thread` scheduled by the Java runtime and not permanently tied to one OS thread. Blocking operations can suspend the virtual thread so its carrier can do other work. Use one virtual thread per task rather than pooling them. Bound database connections, remote quotas and memory separately, usually with semaphores or resource pools. Keep shared-state access correct and make shutdown/cancellation observable.',
'follow': ['What is a carrier thread?', 'Why are virtual threads not a CPU speed optimization?', 'How should a downstream connection limit be enforced?', 'How do interruption and cancellation differ from merely timing out a caller?']},
'jvm-class-loading-and-memory-areas': {
'refs': [
('JVM Specification Chapter 2 — Runtime Data Areas', 'https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html', '§2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool'),
('JVM Specification Chapter 5 — Loading, Linking and Initializing', 'https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html', '§5.3 loading; §5.4 linking/verification; §5.5 initialization'),
],
'concept': 'The JVM specification describes class-file structure and abstract runtime data areas. A JVM loads classes through class loaders, links them (including verification and preparation) and initializes them according to specified rules. Heap, per-thread stacks and method-area concepts are specification-level abstractions; concrete memory layout is implementation-specific.',
'code': 'class ClassIdentityDemo {\n    public static void main(String[] args) {\n        Class<?> textType = String.class;\n        ClassLoader loader = textType.getClassLoader();\n        System.out.println(textType.getName());\n        System.out.println(loader == null ? "bootstrap loader" : loader.getName());\n    }\n}',
'why': 'The example inspects the runtime Class object and its defining loader. A null loader for bootstrap-loaded classes is an API convention, not evidence that the class has no loader. It does not claim to measure heap or method-area layout.',
'boundary': 'The JVM specification intentionally leaves many implementation choices open. Do not equate the specification’s method area with a specific HotSpot native-memory region or assume every JVM uses the same object layout. Class identity includes both binary name and defining class loader.',
'mistakes': ['Treating heap/stack diagrams as exact physical process memory maps.', 'Assuming classes with the same binary name are always the same runtime type.', 'Confusing loading, linking and initialization as one instantaneous action.'],
'goal': 'Explain the JVM lifecycle and runtime data-area model without confusing specification guarantees with HotSpot implementation details.',
'prereq': 'Class files, class loaders, object references and basic process memory concepts.',
'steps': ['Run the class identity example on the target JDK.', 'Read the JVM specification’s runtime data-area section and list which areas are per-thread.', 'Draw loading, linking, verification, preparation and initialization as distinct lifecycle stages.', 'Explain why two class loaders can define distinct types with the same binary name.', 'Inspect class-loader diagnostics for a real application without claiming that one output reveals the full memory layout.'],
'exercise': 'Create an isolated class-loading experiment with two class loaders that define the same binary class name from separate byte arrays. Record class identity and type-cast behavior; run only in a disposable lab because custom class loaders require careful lifecycle design.',
'question': 'What are the JVM runtime data areas, and how does class loading differ from initialization?',
'short': 'The JVM specification models per-thread PC registers and JVM stacks plus shared heap and method-area/runtime-constant-pool structures. Loading obtains the class representation; linking verifies and prepares it; initialization executes class initialization code. Physical memory layout is implementation-specific.',
'detailed': 'The JVMS defines an abstract machine, not a single HotSpot memory diagram. Class loaders create runtime class identity; linking includes verification, preparation and resolution; initialization runs class initialization methods under specified synchronization rules. Heap objects are shared, while stacks and frames are per-thread. Native implementation structures and JIT code caches are not interchangeable with JVMS terms.',
'follow': ['Which data areas are per-thread?', 'What happens during verification and preparation?', 'Why does class-loader identity matter?', 'Is the JVM method area the same as Metaspace?']},
'garbage-collection-and-performance-tuning': {
'refs': [
('Introduction to Garbage Collection Tuning (Java SE 21)', 'https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html', 'What a garbage collector does; collector goals and selection'),
('The java Command — Garbage Collection Options', 'https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html', 'Advanced Garbage Collection Options; unified logging and diagnostic options'),
],
'concept': 'Garbage collection reclaims heap memory that is no longer reachable under the collector’s reachability model. It does not close files, sockets or database connections and does not guarantee when memory is reclaimed. Performance tuning starts with an objective (latency, throughput, footprint), representative workload, logs/profiles and a repeatable baseline—not with random flag changes.',
'code': 'import java.lang.management.ManagementFactory;\n\nclass HeapSnapshot {\n    public static void main(String[] args) {\n        var runtime = Runtime.getRuntime();\n        long used = runtime.totalMemory() - runtime.freeMemory();\n        long max = runtime.maxMemory();\n        long gcCount = ManagementFactory.getGarbageCollectorMXBeans().stream()\n                .mapToLong(bean -> Math.max(0, bean.getCollectionCount()))\n                .sum();\n        System.out.printf("used=%d max=%d gcCount=%d%n", used, max, gcCount);\n    }\n}',
'why': 'The code samples coarse JVM management counters without forcing collection. Values are point-in-time observations and can change immediately; collection counts may be unavailable from a bean and are normalized only for display.',
'boundary': 'Heap usage is not total process memory. Native memory, metaspace, thread stacks, direct buffers and mapped files also matter. GC counters and time are collector-specific approximations. Use unified GC logs, Java Flight Recorder and workload-level latency/throughput metrics before changing collector settings.',
'mistakes': ['Calling `System.gc()` as a production tuning strategy.', 'Assuming a lower heap-used snapshot proves a faster application.', 'Treating garbage collection as deterministic resource cleanup.', 'Tuning from a microbenchmark that does not represent production allocation and concurrency.'],
'goal': 'Establish evidence-driven GC diagnosis and distinguish heap reachability from deterministic resource lifecycle.',
'prereq': 'JVM memory model, application metrics and basic performance measurement.',
'steps': ['Run the snapshot repeatedly and observe that values vary.', 'Capture a baseline under a representative workload.', 'Enable unified GC logging in a test environment and relate pauses to request latency.', 'Record allocation rate, live-set size, pause distribution, throughput and process RSS.', 'Change one collector/heap parameter at a time and compare with the same workload and warm-up.'],
'exercise': 'Prepare a GC investigation report for a service that experiences latency spikes. Define an objective, capture GC logs and JFR under load, correlate allocation and pause behavior with p95/p99 latency, and recommend a reversible change only if the evidence supports it.',
'question': 'Why is garbage collection not a replacement for closing resources, and how should GC tuning begin?',
'short': 'GC reclaims unreachable heap objects but does not guarantee deterministic cleanup of external resources. Tuning should begin with measurable goals, representative workload, GC logs/profiling and a repeatable baseline; tune one variable and validate the whole service.',
'detailed': 'Garbage collection controls heap object reclamation, not file/socket/transaction lifecycles. Use try-with-resources and explicit close semantics for external resources. Heap-used metrics alone do not show process memory or user experience. Collect pauses, allocation rate, live-set and service latency under realistic load. Compare collector and heap settings against the same workload and preserve rollback capability.',
'follow': ['What is the difference between heap and process memory?', 'Why is System.gc not a reliable cleanup mechanism?', 'Which metrics matter for GC tuning?', 'How can Java Flight Recorder help diagnose allocation pressure?']},
'reflection-annotations-modules-and-i-o': {
'refs': [
('JLS Chapter 7 — Packages and Modules', BASE+'jls-7.html', '§7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility'),
('AnnotatedElement (Java SE 21 API)', API+'java.base/java/lang/reflect/AnnotatedElement.html', 'Runtime-visible annotations and annotation lookup methods'),
('Files (Java SE 21 API)', API+'java.base/java/nio/file/Files.html', 'File read/write APIs; resource and path handling'),
],
'concept': 'Reflection inspects runtime classes, constructors, fields, methods and annotations. Annotation visibility depends on retention policy; runtime frameworks commonly require `RetentionPolicy.RUNTIME`. The module system controls readability and package exports/opens. I/O resources should be closed deterministically with try-with-resources; paths and serialized metadata remain trust boundaries.',
'code': 'import java.lang.annotation.Retention;\nimport java.lang.annotation.RetentionPolicy;\nimport java.lang.reflect.Method;\n\n@Retention(RetentionPolicy.RUNTIME)\n@interface Audited { String value(); }\n\nclass AccountService {\n    @Audited("read-account")\n    public void readAccount() { }\n}\n\nclass ReflectionDemo {\n    public static void main(String[] args) throws Exception {\n        Method method = AccountService.class.getMethod("readAccount");\n        Audited marker = method.getAnnotation(Audited.class);\n        System.out.println(marker.value());\n    }\n}',
'why': 'Runtime retention makes the annotation available through reflection. The method is public and discoverable through `getMethod`; a non-public member or a non-open module can impose additional reflective-access constraints.',
'boundary': 'Do not assume reflection can bypass module encapsulation or security checks. Avoid using arbitrary user input as a class name or file path. Annotation metadata is not authorization by itself; the consuming framework must validate it and enforce policy.',
'mistakes': ['Using SOURCE or CLASS retention when runtime reflection is required.', 'Assuming deep reflection always works across module boundaries.', 'Treating annotations as executable policy without validating the framework that interprets them.', 'Failing to close streams or validate paths.'],
'goal': 'Use reflection and runtime annotations deliberately while respecting modules, access rules and safe I/O lifecycle.',
'prereq': 'Classes, interfaces, annotations, packages and basic file operations.',
'steps': ['Compile and run the annotation example.', 'Change retention to CLASS and observe runtime lookup behavior.', 'Replace `getMethod` with a private method and discuss accessible-object/module constraints.', 'Create a temporary file and read it with `Files.readString` using an explicit charset.', 'Document how an application allowlists reflective targets and confines filesystem paths.'],
'exercise': 'Build a small annotation-driven handler registry that accepts only public methods on a fixed set of application classes. Add validation for duplicate routes and explicit file/resource cleanup; explain what module exports/opens are required.',
'question': 'How do annotation retention, reflection and the Java module system interact?',
'short': 'Reflection exposes runtime type/member metadata. Annotations are available at runtime only when retained with `RetentionPolicy.RUNTIME`. JPMS readability, exports and opens govern access to packages and reflective access; reflection is not a universal bypass.',
'detailed': 'Annotations are metadata interpreted by compilers, tools or frameworks; the annotation does not enforce authorization by itself. Reflection uses Class and member APIs subject to access checks and module encapsulation. `exports` makes public types accessible to dependent modules, while `opens` supports deep reflective access to a package. I/O should use explicit encodings and deterministic resource closure, with path validation at trust boundaries.',
'follow': ['What does `RetentionPolicy.RUNTIME` do?', 'What is the difference between exports and opens?', 'Why can setAccessible fail across modules?', 'Why should file streams be closed explicitly?']},
}

assert len(T) == 12

def esc_sql(s: str) -> str:
    return s.replace('\\', '\\\\').replace("'", "''")

def interview_fields(body):
    """Extract structured fields from the DRAFT interview guide Markdown."""
    def take(headings, stops, label):
        candidates = [(body.find(heading), heading) for heading in headings if body.find(heading) >= 0]
        if not candidates:
            raise ValueError(f'interview Markdown is missing {label}')
        position, heading = min(candidates, key=lambda item: item[0])
        start = position + len(heading)
        endings = [body.find(stop, start) for stop in stops]
        endings = [end for end in endings if end >= 0]
        end = min(endings) if endings else len(body)
        value = body[start:end].strip()
        if not value:
            raise ValueError(f'interview Markdown has an empty {label}')
        return value

    question = take(('## Interview question\n', '## Core question\n'),
                    ('## Short answer\n',), 'question')
    short = take(('## Short answer\n',), ('## Detailed answer\n',), 'short answer')
    detailed = take(('## Detailed answer\n',),
                    ('## Example to discuss\n', '## SQL to reason about\n', '## Code to reason about\n'),
                    'detailed answer')
    follow = take(('## Follow-up questions\n',),
                  ('## Evaluation rubric\n', '## Practical scenario\n'), 'follow-up questions')
    intent = take(('## Evaluation rubric\n',),
                  ('## Verification and safety gates\n', '## Dialect and safety boundary\n',
                   '## Source sections checked\n', '## Source sections pending\n',
                   '## Source research\n', '\n---\nStatus: DRAFT'),
                  'interviewer intent')
    fence = chr(96) * 3
    opening = body.find(fence)
    if opening < 0:
        raise ValueError('interview Markdown is missing its code example')
    language_end = body.find('\n', opening + len(fence))
    closing = body.find('\n' + fence, language_end + 1)
    if language_end < 0 or closing < 0:
        raise ValueError('interview Markdown contains an unterminated code example')
    code_language = body[opening + len(fence):language_end].strip()
    code_example = body[language_end + 1:closing].strip()
    if not code_language or not code_example:
        raise ValueError('interview Markdown code example is empty')
    return question, short, detailed, follow, intent, code_language, code_example

def slug_for(kind: str, slug: str) -> str:
    return {'reference': f'{slug}-reference', 'tutorial': f'{slug}-practical-lab', 'interview': f'{slug}-interview'}[kind]

def md(kind: str, title: str, slug: str, item: dict) -> str:
    name = {'reference':'reference', 'tutorial':'practical lab', 'interview':'interview guide'}[kind]
    code = item['code']
    if kind == 'reference':
        intro = f"# {title} — Java reference\n\n## Core contract\n{item['concept']}\n\n## Worked example\n```java\n{code}\n```\n\n## Why the example works\n{item['why']}\n\n## Boundary and failure analysis\n{item['boundary']}\n\n## Common misconceptions\n" + ''.join(f'- {m}\n' for m in item['mistakes'])
    elif kind == 'tutorial':
        intro = f"# Practical lab: {title} in Java 21\n\n## Measurable outcome\n{item['goal']}\n\n## Prerequisites\n{item['prereq']}\n\n## Example to compile and inspect\n```java\n{code}\n```\n\n## Lab steps\n" + ''.join(f'{i}. {s}\n' for i,s in enumerate(item['steps'],1)) + f"\n## Challenge\n{item['exercise']}\n\n## Expected learning evidence\nRecord the JDK build, exact commands, standard output, standard error and exit code. Add tests for one normal input, one boundary case and one failure case. The sample has not been compiled in this authoring environment because a Java toolchain is unavailable."
    else:
        intro = f"# {title} — Java interview guide\n\n## Interview question\n{item['question']}\n\n## Short answer\n{item['short']}\n\n## Detailed answer\n{item['detailed']}\n\n## Example to discuss\n```java\n{code}\n```\n\n## Follow-up questions\n" + ''.join(f'{i}. {q}\n' for i,q in enumerate(item['follow'],1)) + f"\n## Evaluation rubric\nA strong answer explains the Java 21 language/API contract, distinguishes specification guarantees from implementation details, identifies a concrete failure boundary, and proposes a test that would falsify an incorrect implementation."
    source_block = '\n'.join(f"- [{r[0]}]({r[1]}) — {r[2]}." for r in item['refs'])
    return (intro + "\n\n## Verification and safety gates\n"
            "Status: DRAFT\n- Publication: NOT_PUBLISHED\n- Independent editorial review: PENDING_INDEPENDENT_REVIEW\n- Trusted runner: PENDING_TRUSTED_RUNNER\n- Live database/migration verification: PENDING_MYSQL_FLYWAY\n\n"
            "## Source sections checked\n" + source_block + f"\n\nSource edition: {EDITION}. Sources opened and checked: {ACCESS_DATE}. Source mapping is recorded; this is not independent editorial approval. The sample is not trusted-runner evidence and the record remains unpublished.\n")

catalogue = json.loads(CATALOGUE.read_text(encoding='utf-8'))
java = next(x for x in catalogue['languages'] if x['slug']=='java')
topics = {x['slug']:x for x in java['topics']}
if set(topics) != set(T): raise SystemExit('Java topics do not match expected authored set')

sql = [
'-- Codivara V41: topic-specific Java 21 reference, tutorial and interview drafts.',
'-- UPDATE-only: existing IDs and relationships are preserved; no inserts/deletes/schema changes.',
'-- All 36 records remain DRAFT; editorial and trusted-runner gates remain pending.',
'-- Rehearse against a backup and clean/existing schema before any application.',
'SET NAMES utf8mb4;'
]
source_map = {
'revision':'java-track-source-mapping-v1', 'language':'Java', 'sourceEdition':EDITION,
'accessedOn':ACCESS_DATE, 'topicCount':12, 'status':'SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING',
 'topics':{}}
for slug,item in T.items():
    topic = topics[slug]
    title = topic['title']
    source_map['topics'][slug] = [ {'title':r[0], 'url':r[1], 'section':r[2], 'role':'official Java SE 21 documentation/specification'} for r in item['refs'] ]
    topic['sourceReview'] = {
      'status':source_map['status'], 'sourceEdition':EDITION, 'accessedOn':ACCESS_DATE,
      'references':[{'title':r[0], 'url':r[1], 'section':r[2]} for r in item['refs']],
      'notes':'Exact official Java SE 21 section opened and checked for topic relevance on 2026-11-15. This records source mapping only; independent editorial review remains pending and the content stays DRAFT.'
    }
    code = item['code']; digest = hashlib.sha256(code.encode()).hexdigest()
    for kind in ('reference','tutorial','interview'):
        path = LIB / slug / f'{kind}.md'
        text = md(kind,title,slug,item)
        if kind == 'reference': text += f"\nCode SHA-256: `{digest}`\n"
        path.write_text(text,encoding='utf-8')
        table = {'reference':'language_reference_articles','tutorial':'tutorials','interview':'interview_questions'}[kind]
        source_title,url,section = item['refs'][0]
        if kind == 'interview':
            question, short, detailed, follow, intent, code_language, code_example = interview_fields(text)
            sql.append(f"""UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='{esc_sql(title)} — Java interview',
    x.question_text='{esc_sql(question)}',
    x.short_answer='{esc_sql(short)}',
    x.detailed_answer='{esc_sql(detailed)}',
    x.follow_up_questions='{esc_sql(follow)}',
    x.interviewer_intent='{esc_sql(intent)}',
    x.code_language='{esc_sql(code_language)}',
    x.code_example='{esc_sql(code_example)}',
    x.status='DRAFT', x.review_status='DRAFT', x.code_verification_status='PENDING'
WHERE l.slug='java' AND t.slug='{slug}' AND x.slug='{slug_for(kind,slug)}' AND x.status='DRAFT' AND x.review_status='DRAFT';""")
        else:
            sql.append(f"""UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='{esc_sql(title)} — Java {kind}',
    x.content_markdown='{esc_sql(text)}',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='java' AND t.slug='{slug}' AND x.slug='{slug_for(kind,slug)}' AND x.status='DRAFT' AND x.review_status='DRAFT';""")
        ctype = kind.upper()
        sql.append(f"""UPDATE learning_content_sources s
SET s.source_title='{esc_sql(source_title)}', s.source_url='{esc_sql(url)}', s.source_section_hint='{esc_sql(section)}',
    s.source_version='Java SE 21', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='{ctype}' AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug='java') AND slug='{slug_for(kind,slug)}')
  AND s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html';""")

# Preserve existing catalogue content and update only source-review metadata.
java['sourceVersionPolicy'] = 'Java SE 21 baseline. Newer features must state their minimum release; this track uses Java 21 APIs and language features.'
java['toolchain'] = 'OpenJDK 21 (compile and trusted-runner verification pending)'
java['sources'] = [
 {'title':'Java Language Specification, Java SE 21','url':'https://docs.oracle.com/javase/specs/jls/se21/html/index.html','kind':'LANGUAGE_STANDARD','role':'primary','notes':'Exact sections are mapped per topic; independent editorial approval remains pending.'},
 {'title':'Java Virtual Machine Specification, Java SE 21','url':'https://docs.oracle.com/javase/specs/jvms/se21/html/index.html','kind':'VIRTUAL_MACHINE_STANDARD','role':'primary','notes':'Runtime data areas and class lifecycle sections mapped where relevant.'},
 {'title':'Java SE 21 API Documentation','url':'https://docs.oracle.com/en/java/javase/21/docs/api/index.html','kind':'OFFICIAL_API_DOCUMENTATION','role':'primary','notes':'Only the exact referenced API pages listed under topic mappings are treated as evidence.'}
]
java['contentRevisionStatus']='JAVA_21_TRACK_AUTHORED_SOURCE_SECTIONS_CHECKED_DRAFT_ONLY'
java['editorialReviewStatus']='PENDING_INDEPENDENT_REVIEW'
java['trustedRunnerStatus']='PENDING_FOR_ALL_CODE_BEARING_RECORDS'
CATALOGUE.write_text(json.dumps(catalogue,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

(ROOT/'content/java-track-source-mapping-v1.json').write_text(json.dumps(source_map,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
revision = {
 'revision':'java-track-revision-v1','basedOn':'Codivara V50 Session 1 progress checkpoint',
 'migration':'V41__author_java_learning_track.sql','language':'Java','sourceEdition':EDITION,
 'topicCount':12,'contentRecordsAuthored':36,'sourceSectionsMapped':len(source_map['topics']) and sum(len(v) for v in source_map['topics'].values()),
 'contentStatus':'DRAFT','publicationStatus':'NOT_PUBLISHED','editorialReviewStatus':'PENDING_INDEPENDENT_REVIEW',
 'trustedRunnerStatus':'PENDING_FOR_ALL_CODE_BEARING_RECORDS',
 'localExecutionEvidence':{'status':'NOT_RUN_NO_JDK_AVAILABLE','publicationEligible':False},
 'databaseMigrationEvidence':{'status':'STATIC_SQL_ONLY','statementCount':len(sql),'contentUpdates':36,'sourceUpdates':36,'updateOnly':True,'mysql84FlywayExecution':'NOT_RUN','publicationEligible':False}}
(ROOT/'content/java-track-revision-v1.json').write_text(json.dumps(revision,indent=2)+'\n',encoding='utf-8')
(ROOT/'backend/src/main/resources/db/migration/V41__author_java_learning_track.sql').write_text('\n\n'.join(sql)+'\n',encoding='utf-8')

# Update library manifest aggregate; checked mapping topics increase from 71 to 83.
manifest_path = ROOT/'content/library-manifest.json'
manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
manifest['source_review_status']='PARTIAL: 83/180 topics have exact official source-section mappings identified/opened (Python 12, Go 12, TypeScript 11, SQL 12, C# 12, JavaScript 12, Java 12); TypeScript runtime-validation 1 topic partial; 96 topics pending exact source mapping.'
manifest['source_policy']='Exact official sections have been opened and mapped for Python (12), Go (12), TypeScript (11), SQL (12), C# (12), JavaScript (12), and Java (12); one TypeScript runtime-validation topic is partial. Independent editorial review remains pending for all tracks, and 96 topics still require exact source-section mapping.'
manifest['content_revision']='V53_JAVA_TRACK_AUTHORED_SOURCE_SECTIONS_CHECKED_DRAFT_ONLY'
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')

print(f'Authored Java 21 track: 12 topics, 36 DRAFT records, {revision["sourceSectionsMapped"]} source sections')
print(f'V41 migration statements: {len(sql)} (SET NAMES + 36 content updates + 36 source updates)')
