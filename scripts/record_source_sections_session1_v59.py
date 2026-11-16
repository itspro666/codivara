#!/usr/bin/env python3
"""Record topic-specific official source locations for the remaining seven tracks.

This updates only project documentation/catalogue metadata and emits a guarded,
UPDATE-only Flyway migration. It does not approve sources, review content, or publish.
"""
from __future__ import annotations
import json
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
TODAY = "2026-11-15"

# Entries are (source title, canonical URL, exact section/page label).
TRACKS = {
"cpp": {
 "portal": "https://eel.is/c++draft/",
 "edition": "C++20 curriculum baseline. The live eel.is document is a continuously updated working draft, not the published ISO/IEC 14882:2020 text; these clause labels are navigational candidates only until edition reconciliation.",
 "items": {
  "compilation-translation-units-and-build-model": [
   ("C++ working draft — [lex.separate] Separate translation", "https://eel.is/c++draft/lex.separate", "[lex.separate] Separate translation; translation units and separate translation."),
   ("GCC — Overall Options", "https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html", "Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior.")],
  "types-initialization-and-expressions": [
   ("C++ working draft — [basic.types] Types", "https://eel.is/c++draft/basic.types", "[basic.types] Fundamental and compound types."),
   ("C++ working draft — [dcl.init] Initializers", "https://eel.is/c++draft/dcl.init", "[dcl.init] General initialization and list-initialization."),
   ("C++ working draft — [expr] Expressions", "https://eel.is/c++draft/expr", "[expr] Expression rules; edition-specific reconciliation pending.")],
  "references-pointers-and-object-lifetime": [
   ("C++ working draft — [dcl.ref] References", "https://eel.is/c++draft/dcl.ref", "[dcl.ref] Lvalue and rvalue reference declarations."),
   ("C++ working draft — [dcl.ptr] Pointers", "https://eel.is/c++draft/dcl.ptr", "[dcl.ptr] Pointer declarators and cv-qualification."),
   ("C++ working draft — [basic.life] Lifetime", "https://eel.is/c++draft/basic.life", "[basic.life] Object and reference lifetime.")],
  "classes-constructors-destructors-and-raii": [
   ("C++ working draft — [class] Classes", "https://eel.is/c++draft/class", "[class] Class definitions and members."),
   ("C++ working draft — [class.ctor] Constructors", "https://eel.is/c++draft/class.ctor", "[class.ctor] Constructors, including default/copy/move constructors."),
   ("C++ working draft — [class.dtor] Destructors", "https://eel.is/c++draft/class.dtor", "[class.dtor] Destructor declarations and semantics.")],
  "inheritance-polymorphism-and-virtual-dispatch": [
   ("C++ working draft — [class.derived] Derived classes", "https://eel.is/c++draft/class.derived", "[class.derived] Base classes, virtual functions and abstract classes.")],
  "templates-concepts-and-generic-programming": [
   ("C++ working draft — [temp] Templates", "https://eel.is/c++draft/temp", "[temp] Template parameters, arguments and specialization."),
   ("C++ working draft — [temp.constr] Template constraints", "https://eel.is/c++draft/temp.constr", "[temp.constr] Constraints and constrained declarations.")],
  "stl-containers-iterators-and-algorithms": [
   ("C++ working draft — [vector] Class template vector", "https://eel.is/c++draft/vector", "[vector] Contiguous sequence container requirements and operations."),
   ("C++ working draft — [algorithms] Algorithms library", "https://eel.is/c++draft/algorithms", "[algorithms] Algorithm requirements, non-modifying and modifying sequence operations.")],
  "move-semantics-and-value-categories": [
   ("C++ working draft — [class.copy.ctor] Copy/move constructors", "https://eel.is/c++draft/class.copy.ctor", "[class.copy.ctor] Copy and move constructor conditions and behavior."),
   ("C++ working draft — [basic.life] Lifetime", "https://eel.is/c++draft/basic.life", "[basic.life] Object lifetime and valid use after moves; do not equate moved-from with destroyed.")],
  "lambdas-ranges-and-modern-c-features": [
   ("C++ working draft — [expr.prim.lambda] Lambda expressions", "https://eel.is/c++draft/expr.prim.lambda", "[expr.prim.lambda] Lambda expressions, closure types and captures."),
   ("C++ working draft — [ranges] Ranges library", "https://eel.is/c++draft/ranges", "[ranges] Range access, range requirements and views.")],
  "exceptions-error-handling-and-resource-safety": [
   ("C++ working draft — [except] Exception handling", "https://eel.is/c++draft/except", "[except] Throwing, stack unwinding, handling and exception specifications."),
   ("C++ working draft — [class.dtor] Destructors", "https://eel.is/c++draft/class.dtor", "[class.dtor] Destructor-based resource cleanup; RAII is a design idiom, not a separate language clause.")],
  "concurrency-and-memory-model": [
   ("C++ working draft — [intro.multithread] Multi-threaded executions and data races", "https://eel.is/c++draft/intro.multithread", "[intro.multithread] Data races and forward progress."),
   ("C++ working draft — [atomics] Atomic operations", "https://eel.is/c++draft/atomics", "[atomics] Atomic operations, memory order and lock-free properties."),
   ("C++ working draft — [thread] Thread support library", "https://eel.is/c++draft/thread", "[thread] Thread and synchronization library requirements.")],
  "undefined-behavior-optimization-and-tooling": [
   ("C++ working draft — Annex F [ub] Core undefined behavior", "https://eel.is/c++draft/ub", "Annex F [ub] is informative; it indexes core undefined behavior explicitly called out in normative clauses."),
   ("C++ working draft — [basic.life] Lifetime", "https://eel.is/c++draft/basic.life", "[basic.life] Lifetime rules; the actual normative rule is in the main clauses, not Annex F."),
   ("GCC — Instrumentation Options", "https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html", "GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee.")]
 }
},
"dart": {
 "portal": "https://dart.dev/language",
 "edition": "Official Dart language guide snapshot accessed 2026-11-15; curriculum says Dart 3.x, but the exact stable SDK patch and target must be pinned before release.",
 "items": {
  "dart-sdk-project-structure-and-execution": [("Dart — Get the Dart SDK", "https://dart.dev/get-dart", "Install and select the Dart SDK; record `dart --version`.") ,("Dart — Libraries and imports", "https://dart.dev/language/libraries", "Libraries, imports, exports and library organization.")],
  "variables-built-in-types-and-null-safety": [("Dart — Variables", "https://dart.dev/language/variables", "Variables, final/const and type inference."),("Dart — Built-in types", "https://dart.dev/language/built-in-types", "Numbers, strings, booleans, records, collections and null."),("Dart — Type system", "https://dart.dev/language/type-system", "Sound type system and sound null safety.")],
  "operators-control-flow-and-pattern-matching": [("Dart — Operators", "https://dart.dev/language/operators", "Operator semantics and precedence."),("Dart — Branches", "https://dart.dev/language/branches", "if, switch and pattern-based control flow."),("Dart — Patterns", "https://dart.dev/language/patterns", "Pattern syntax, matching and destructuring.")],
  "functions-lexical-scope-and-closures": [("Dart — Functions", "https://dart.dev/language/functions", "Function declarations, parameters, lexical scope and closures.")],
  "collections-records-and-iterables": [("Dart — Collections", "https://dart.dev/language/collections", "Lists, sets, maps and collection behavior."),("Dart — Records", "https://dart.dev/language/records", "Record types, positional/named fields and destructuring.")],
  "classes-mixins-extensions-and-enums": [("Dart — Classes", "https://dart.dev/language/classes", "Classes, constructors, inheritance and interfaces."),("Dart — Mixins", "https://dart.dev/language/mixins", "Mixin declarations and composition."),("Dart — Enums", "https://dart.dev/language/enums", "Enumerated types and enhanced enums.")],
  "generics-and-type-system": [("Dart — Generics", "https://dart.dev/language/generics", "Generic types, type parameters, bounds and covariance."),("Dart — Type system", "https://dart.dev/language/type-system", "Static type system and runtime type checks.")],
  "exceptions-and-asynchronous-errors": [("Dart — Error handling", "https://dart.dev/language/error-handling", "Exceptions, errors, throw and catch semantics.")],
  "futures-async-await-and-streams": [("Dart — Asynchronous programming", "https://dart.dev/language/async", "Future, async/await and Stream-based asynchronous control flow.")],
  "isolates-and-concurrency": [("Dart — Isolates", "https://dart.dev/language/isolates", "Isolate memory isolation and message passing.")],
  "libraries-packages-and-pub-tooling": [("Dart — Libraries and imports", "https://dart.dev/language/libraries", "Libraries, imports, exports and part directives."),("Dart — Pub packages", "https://dart.dev/tools/pub/packages", "Package dependencies, package layout and pub tooling.")],
  "interop-performance-and-testing": [("Dart — C interop", "https://dart.dev/interop/c-interop", "C interop boundary and FFI declarations; confirm platform support separately."),("Dart — Testing", "https://dart.dev/tools/testing", "Unit and integration test workflow."),("Dart — DevTools", "https://dart.dev/tools/dart-devtools", "Profiling and runtime diagnostics.")]
 }
},
"kotlin": {
 "portal": "https://kotlinlang.org/docs/home.html",
 "edition": "Kotlin official documentation snapshot accessed 2026-11-15. Kotlin 2.x is the curriculum family; pin compiler/plugin patch, JDK and backend target per lab before release.",
 "items": {
  "toolchain-syntax-and-kotlin-project-model": [("Kotlin — Getting started", "https://kotlinlang.org/docs/getting-started.html", "Installation and project entry points."),("Kotlin — Basic syntax", "https://kotlinlang.org/docs/basic-syntax.html", "Program structure, packages, main function and basic declarations.")],
  "variables-types-operators-and-control-flow": [("Kotlin — Types overview", "https://kotlinlang.org/docs/types-overview.html", "Basic types, numbers, booleans, characters, strings and arrays."),("Kotlin — Control flow", "https://kotlinlang.org/docs/control-flow.html", "Conditions, loops and ranges.")],
  "functions-default-arguments-and-lambdas": [("Kotlin — Functions", "https://kotlinlang.org/docs/functions.html", "Function declarations, parameters, default/named arguments and return types."),("Kotlin — Lambdas", "https://kotlinlang.org/docs/lambdas.html", "Lambda expressions and higher-order functions.")],
  "null-safety-and-type-checks": [("Kotlin — Null safety", "https://kotlinlang.org/docs/null-safety.html", "Nullable types, safe calls, Elvis operator and smart casts.")],
  "classes-objects-data-classes-and-inheritance": [("Kotlin — Classes", "https://kotlinlang.org/docs/classes.html", "Classes, constructors, properties, inheritance and data classes.")],
  "interfaces-delegation-and-sealed-hierarchies": [("Kotlin — Interfaces", "https://kotlinlang.org/docs/interfaces.html", "Interface contracts and implementations."),("Kotlin — Delegation", "https://kotlinlang.org/docs/delegation.html", "Delegation by interface and class delegation."),("Kotlin — Sealed classes and interfaces", "https://kotlinlang.org/docs/sealed-classes.html", "Closed hierarchies and exhaustive when expressions.")],
  "collections-sequences-and-higher-order-functions": [("Kotlin — Collections overview", "https://kotlinlang.org/docs/collections-overview.html", "Collection interfaces and read-only/mutable behavior."),("Kotlin — Sequences", "https://kotlinlang.org/docs/sequences.html", "Lazy sequence operations and evaluation."),("Kotlin — Scope functions", "https://kotlinlang.org/docs/scope-functions.html", "let, run, with, apply and also.")],
  "generics-variance-and-type-erasure": [("Kotlin — Generics", "https://kotlinlang.org/docs/generics.html", "Type parameters, variance, declaration-site/use-site projections and type erasure.")],
  "exceptions-scope-functions-and-dsls": [("Kotlin — Exceptions", "https://kotlinlang.org/docs/exceptions.html", "Exception hierarchy, throw and try expressions."),("Kotlin — Type-safe builders", "https://kotlinlang.org/docs/type-safe-builders.html", "Receivers and DSL-style builders.")],
  "coroutines-cancellation-and-structured-concurrency": [("Kotlin — Coroutines basics", "https://kotlinlang.org/docs/coroutines-basics.html", "Suspending functions, coroutine builders and structured concurrency."),("Kotlin — Cancellation and timeouts", "https://kotlinlang.org/docs/cancellation-and-timeouts.html", "Cooperative cancellation and timeout behavior.")],
  "java-interoperability-and-jvm-behavior": [("Kotlin — Java interoperability", "https://kotlinlang.org/docs/java-interop.html", "Calling Java from Kotlin and JVM interop considerations.")],
  "multiplatform-source-sets-and-tooling": [("Kotlin — Multiplatform overview", "https://kotlinlang.org/docs/multiplatform.html", "Targets, source sets and multiplatform project structure.")]
 }
},
"php": {
 "portal": "https://www.php.net/manual/en/",
 "edition": "Rolling PHP Manual accessed 2026-11-15. PHP 8.x curriculum baseline; PHP manual currently includes forward-looking release material, so the exact stable runtime patch, SAPI and extensions must be pinned independently.",
 "items": {
  "php-runtime-cli-and-web-execution-model": [("PHP Manual — Installation and configuration", "https://www.php.net/manual/en/install.php", "Installation, SAPIs and configuration."),("PHP Manual — Command line usage", "https://www.php.net/manual/en/features.commandline.php", "CLI invocation and command-line options."),("PHP Manual — Basic syntax", "https://www.php.net/manual/en/language.basic-syntax.php", "PHP source-file syntax and execution entry points.")],
  "variables-types-operators-and-expressions": [("PHP Manual — Types", "https://www.php.net/manual/en/language.types.php", "PHP type system and type juggling."),("PHP Manual — Variables", "https://www.php.net/manual/en/language.variables.php", "Variable semantics and scope."),("PHP Manual — Operators", "https://www.php.net/manual/en/language.operators.php", "Operators, precedence and evaluation.")],
  "control-structures-and-functions": [("PHP Manual — Control structures", "https://www.php.net/manual/en/language.control-structures.php", "Conditionals, loops, include and require."),("PHP Manual — Functions", "https://www.php.net/manual/en/language.functions.php", "Function declarations, arguments, scope and return values.")],
  "arrays-strings-and-common-library-functions": [("PHP Manual — Arrays", "https://www.php.net/manual/en/language.types.array.php", "Array type, keys, iteration and operations."),("PHP Manual — Strings", "https://www.php.net/manual/en/language.types.string.php", "String representation, interpolation and operations.")],
  "classes-objects-traits-and-interfaces": [("PHP Manual — Classes and Objects", "https://www.php.net/manual/en/language.oop5.php", "Classes, properties, methods, inheritance and object behavior."),("PHP Manual — Traits", "https://www.php.net/manual/en/language.oop5.traits.php", "Horizontal code reuse with traits.")],
  "namespaces-autoloading-and-composer": [("PHP Manual — Namespaces", "https://www.php.net/manual/en/language.namespaces.php", "Namespaces, imports and aliasing."),("PHP Manual — Autoloading", "https://www.php.net/manual/en/language.oop5.autoload.php", "Autoloading classes and SPL autoload registration."),("Composer — Basic usage", "https://getcomposer.org/doc/01-basic-usage.md", "Composer dependency management and autoload configuration.")],
  "exceptions-errors-and-error-handling": [("PHP Manual — Error handling", "https://www.php.net/manual/en/language.error-handling.php", "Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs.")],
  "generators-iterators-and-attributes": [("PHP Manual — Generators", "https://www.php.net/manual/en/language.generators.php", "Generator functions and yield."),("PHP Manual — Iterators", "https://www.php.net/manual/en/language.oop5.iterations.php", "Iterator and Traversable interfaces."),("PHP Manual — Attributes", "https://www.php.net/manual/en/language.attributes.overview.php", "Attribute syntax and reflection access.")],
  "types-union-types-and-static-analysis": [("PHP Manual — Type declarations", "https://www.php.net/manual/en/language.types.declarations.php", "Type declarations, union/intersection types and variance-related constraints."),("PHP Manual — Type comparisons", "https://www.php.net/manual/en/language.operators.type.php", "Type comparison and identity operations.")],
  "http-input-sessions-and-security-boundaries": [("PHP Manual — Sessions", "https://www.php.net/manual/en/features.sessions.php", "Session lifecycle, cookies and server-side session data."),("PHP Manual — Security", "https://www.php.net/manual/en/security.php", "General security model and user-supplied data boundaries.")],
  "pdo-database-access-and-transactions": [("PHP Manual — PDO", "https://www.php.net/manual/en/book.pdo.php", "PDO database abstraction and connection APIs."),("PHP Manual — PDO transactions", "https://www.php.net/manual/en/pdo.transactions.php", "Transaction begin, commit, rollback and driver behavior.")],
  "opcache-performance-and-deployment-concerns": [("PHP Manual — OPcache", "https://www.php.net/manual/en/book.opcache.php", "Opcode cache configuration and runtime behavior."),("PHP Manual — OPcache configuration", "https://www.php.net/manual/en/opcache.configuration.php", "OPcache directives and deployment tuning.")]
 }
},
"ruby": {
 "portal": "https://docs.ruby-lang.org/en/4.0/",
 "edition": "Official Ruby 4.0 documentation snapshot accessed 2026-11-15; the target interpreter implementation/build and gem lockfile must be pinned per lab.",
 "items": {
  "ruby-installation-irb-and-script-execution": [("Ruby 4.0 — Documentation and getting started index", "https://docs.ruby-lang.org/en/4.0/", "Official documentation entry point; Getting Started, language syntax and implementation/toolchain links."),("Ruby 4.0 — Ruby Syntax", "https://docs.ruby-lang.org/en/4.0/syntax_rdoc.html", "Ruby syntax guide and language-reference navigation.")],
  "objects-literals-variables-and-expressions": [("Ruby 4.0 — Literals", "https://docs.ruby-lang.org/en/4.0/syntax/literals_rdoc.html", "Numeric, string, array, hash and other literal forms."),("Ruby 4.0 — Object", "https://docs.ruby-lang.org/en/4.0/Object.html", "Object model and common object behavior.")],
  "control-flow-methods-and-blocks": [("Ruby 4.0 — Control expressions", "https://docs.ruby-lang.org/en/4.0/syntax/control_expressions_rdoc.html", "if/unless, loops, break/next and control expressions."),("Ruby 4.0 — Ruby Syntax", "https://docs.ruby-lang.org/en/4.0/syntax_rdoc.html", "Methods and calling methods syntax.")],
  "arrays-hashes-ranges-and-enumerables": [("Ruby 4.0 — Array", "https://docs.ruby-lang.org/en/4.0/Array.html", "Array operations and indexing."),("Ruby 4.0 — Hash", "https://docs.ruby-lang.org/en/4.0/Hash.html", "Key/value collection semantics."),("Ruby 4.0 — Enumerable", "https://docs.ruby-lang.org/en/4.0/Enumerable.html", "Enumerable traversal and transformation methods.")],
  "classes-modules-and-mixins": [("Ruby 4.0 — Modules and classes syntax", "https://docs.ruby-lang.org/en/4.0/syntax/modules_and_classes_rdoc.html", "Class/module definitions and inheritance syntax."),("Ruby 4.0 — Module", "https://docs.ruby-lang.org/en/4.0/Module.html", "Module composition and inclusion/prepending.")],
  "inheritance-method-lookup-and-visibility": [("Ruby 4.0 — Class", "https://docs.ruby-lang.org/en/4.0/Class.html", "Class objects and inheritance."),("Ruby 4.0 — Modules and classes syntax", "https://docs.ruby-lang.org/en/4.0/syntax/modules_and_classes_rdoc.html", "Inheritance and visibility in class/module definitions.")],
  "blocks-procs-lambdas-and-closures": [("Ruby 4.0 — Proc", "https://docs.ruby-lang.org/en/4.0/Proc.html", "Proc objects, lambdas and closure behavior."),("Ruby 4.0 — Ruby Syntax", "https://docs.ruby-lang.org/en/4.0/syntax_rdoc.html", "Block argument and method-call syntax.")],
  "exceptions-files-and-resource-handling": [("Ruby 4.0 — Exception", "https://docs.ruby-lang.org/en/4.0/Exception.html", "Exception hierarchy and rescue/raise semantics."),("Ruby 4.0 — File", "https://docs.ruby-lang.org/en/4.0/File.html", "File operations and resource handling.")],
  "symbols-reflection-and-metaprogramming": [("Ruby 4.0 — Symbol", "https://docs.ruby-lang.org/en/4.0/Symbol.html", "Symbol objects and identifier values."),("Ruby 4.0 — Method", "https://docs.ruby-lang.org/en/4.0/Method.html", "Bound/unbound method reflection and invocation."),("Ruby 4.0 — Object", "https://docs.ruby-lang.org/en/4.0/Object.html", "Object introspection and reflective methods.")],
  "fibers-threads-and-concurrency-model": [("Ruby 4.0 — Fiber", "https://docs.ruby-lang.org/en/4.0/Fiber.html", "Fiber scheduling and cooperative execution."),("Ruby 4.0 — Thread", "https://docs.ruby-lang.org/en/4.0/Thread.html", "Thread execution and synchronization primitives.")],
  "gems-bundler-and-project-structure": [("RubyGems — Command Reference", "https://guides.rubygems.org/command-reference/", "gem command-line workflow and gem management."),("Bundler — Getting Started", "https://bundler.io/guides/getting_started.html", "Gemfile, dependency resolution and bundle execution.")],
  "testing-profiling-and-performance": [("Ruby 4.0 — Documentation index", "https://docs.ruby-lang.org/en/4.0/", "Official Ruby documentation index links Testing Ruby and standard-library documentation."),("Ruby 4.0 — GC", "https://docs.ruby-lang.org/en/4.0/GC.html", "Garbage collector diagnostics and tuning interfaces.")]
 }
},
"rust": {
 "portal": "https://doc.rust-lang.org/stable/book/",
 "edition": "The official Rust Book stable snapshot accessed 2026-11-15 documents Rust 1.97+ and Edition 2024; do not assume the local rustc version matches this reference snapshot.",
 "items": {
  "toolchain-cargo-and-crate-structure": [("The Rust Programming Language — 1.3 Hello, Cargo!", "https://doc.rust-lang.org/stable/book/ch01-03-hello-cargo.html", "Cargo project layout, build/run/check commands, dependencies and edition field."),("The Cargo Book", "https://doc.rust-lang.org/cargo/", "Cargo package manager and workspace reference.")],
  "variables-mutability-and-scalar-types": [("The Rust Programming Language — 3.1 Variables and Mutability", "https://doc.rust-lang.org/stable/book/ch03-01-variables-and-mutability.html", "Bindings, mutability, shadowing and compiler checks."),("The Rust Programming Language — 3.2 Data Types", "https://doc.rust-lang.org/stable/book/ch03-02-data-types.html", "Scalar and compound data types.")],
  "ownership-moves-and-borrowing": [("The Rust Programming Language — 4.1 What Is Ownership?", "https://doc.rust-lang.org/stable/book/ch04-01-what-is-ownership.html", "Ownership, moves, copying and drop scope."),("The Rust Programming Language — 4.2 References and Borrowing", "https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html", "Borrow rules and mutable/immutable references.")],
  "references-slices-and-lifetimes": [("The Rust Programming Language — 4.2 References and Borrowing", "https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html", "References and borrow checker constraints."),("The Rust Programming Language — 4.3 The Slice Type", "https://doc.rust-lang.org/stable/book/ch04-03-slices.html", "String and collection slices."),("The Rust Programming Language — 10.3 Validating References with Lifetimes", "https://doc.rust-lang.org/stable/book/ch10-03-lifetime-syntax.html", "Lifetime annotations and reference validity.")],
  "structs-enums-and-pattern-matching": [("The Rust Programming Language — 5.1 Defining and Instantiating Structs", "https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html", "Struct data types and fields."),("The Rust Programming Language — 6.2 The match Control Flow Construct", "https://doc.rust-lang.org/stable/book/ch06-02-match.html", "Enum matching and exhaustive control flow.")],
  "traits-generics-and-trait-bounds": [("The Rust Programming Language — 10.1 Generic Data Types", "https://doc.rust-lang.org/stable/book/ch10-01-syntax.html", "Generic types, functions and methods."),("The Rust Programming Language — 10.2 Traits", "https://doc.rust-lang.org/stable/book/ch10-02-traits.html", "Trait definitions, implementations and trait bounds.")],
  "error-handling-result-option-and": [("The Rust Programming Language — 9.2 Recoverable Errors with Result", "https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html", "Result, propagation and recovery."),("The Rust Programming Language — 6.1 Defining an Enum", "https://doc.rust-lang.org/stable/book/ch06-01-defining-an-enum.html", "Option enum and enum-based modeling.")],
  "collections-iterators-and-closures": [("The Rust Programming Language — 8.1 Vectors", "https://doc.rust-lang.org/stable/book/ch08-01-vectors.html", "Vector collection and ownership behavior."),("The Rust Programming Language — 13.2 Iterators", "https://doc.rust-lang.org/stable/book/ch13-02-iterators.html", "Iterator adapters and consumption."),("The Rust Programming Language — 13.1 Closures", "https://doc.rust-lang.org/stable/book/ch13-01-closures.html", "Closures and capture behavior.")],
  "modules-crates-and-visibility": [("The Rust Programming Language — 7.1 Packages and Crates", "https://doc.rust-lang.org/stable/book/ch07-01-packages-and-crates.html", "Packages, crates and Cargo conventions."),("The Rust Programming Language — 7.2 Modules", "https://doc.rust-lang.org/stable/book/ch07-02-defining-modules-to-control-scope-and-privacy.html", "Module tree, scope and privacy.")],
  "concurrency-send-and-sync": [("The Rust Programming Language — 16 Fearless Concurrency", "https://doc.rust-lang.org/stable/book/ch16-00-concurrency.html", "Threads, message passing and shared-state concurrency."),("The Rust Programming Language — 16.4 Send and Sync", "https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-with-send-and-sync.html", "Send and Sync marker traits; exact subsection listed in the official Book TOC.")],
  "unsafe-rust-and-ffi-boundaries": [("The Rust Programming Language — 20.1 Unsafe Rust", "https://doc.rust-lang.org/stable/book/ch20-01-unsafe-rust.html", "Unsafe superpowers and unsafe blocks/functions."),("The Rustonomicon — FFI", "https://doc.rust-lang.org/nomicon/ffi.html", "Foreign-function interface and safety boundary obligations.")],
  "macros-async-rust-and-performance": [("The Rust Programming Language — 20.5 Macros", "https://doc.rust-lang.org/stable/book/ch20-05-macros.html", "Declarative and procedural macro concepts as covered in the Book."),("The Rust Programming Language — 17.1 Futures and Async Syntax", "https://doc.rust-lang.org/stable/book/ch17-01-futures-and-the-async-syntax.html", "Futures, async/await and executor distinction; exact subsection appears in the current Book TOC."),("The Rust Programming Language — 14.1 Release Profiles", "https://doc.rust-lang.org/stable/book/ch14-01-release-profiles.html", "Cargo build profiles and optimization settings.")]
 }
},
"swift": {
 "portal": "https://www.swift.org/documentation/tspl/",
 "edition": "Swift 6.x curriculum baseline; official Swift book/documentation accessed 2026-11-15. Swift 6.4 documentation pages/proposals are evolving; pin the compiler, language mode, platform and tools version. Several Swift DocC pages require JavaScript in the browser tool, so a source editor must inspect the rendered sections.",
 "items": {
  "toolchain-packages-and-program-structure": [("Swift.org — The Swift Programming Language", "https://www.swift.org/documentation/tspl/", "Authoritative book overview: A Swift Tour, language guide and language reference."),("Swift Package Manager — Getting started", "https://docs.swift.org/swiftpm/documentation/packagemanager/", "Package manifest, targets and dependency workflow; confirm the tool version in the project.")],
  "constants-variables-and-basic-types": [("The Swift Programming Language — The Basics", "https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/", "Constants, variables, type inference, basic types and optionals." )],
  "control-flow-functions-and-closures": [("The Swift Programming Language — Control Flow", "https://docs.swift.org/latest/documentation/the-swift-programming-language/controlflow/", "Conditional and loop control flow."),("The Swift Programming Language — Functions", "https://docs.swift.org/latest/documentation/the-swift-programming-language/functions/", "Function declarations, parameters and return types."),("The Swift Programming Language — Closures", "https://docs.swift.org/latest/documentation/the-swift-programming-language/closures/", "Closure expressions, capture lists and escaping closures.")],
  "optionals-and-safe-unwrapping": [("The Swift Programming Language — The Basics", "https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/", "Optional types and optional binding."),("The Swift Programming Language — Optional Chaining", "https://docs.swift.org/latest/documentation/the-swift-programming-language/optionalchaining/", "Safe member access through optional values and nil propagation.")],
  "structures-classes-and-enumerations": [("The Swift Programming Language — Structures and Classes", "https://docs.swift.org/swift-book/LanguageGuide/ClassesAndStructures.html", "Value types, reference types, properties, methods and initialization."),("The Swift Programming Language — Enumerations", "https://docs.swift.org/latest/documentation/the-swift-programming-language/enumerations/", "Enumeration cases and associated values.")],
  "properties-methods-and-access-control": [("The Swift Programming Language — Properties", "https://docs.swift.org/latest/documentation/the-swift-programming-language/properties/", "Stored/computed properties, observers and property wrappers where applicable."),("The Swift Programming Language — Methods", "https://docs.swift.org/latest/documentation/the-swift-programming-language/methods/", "Instance/type methods and mutating methods."),("The Swift Programming Language — Access Control", "https://docs.swift.org/latest/documentation/the-swift-programming-language/accesscontrol/", "Access levels and module boundaries.")],
  "protocols-extensions-and-protocol-oriented-design": [("The Swift Programming Language — Protocols", "https://docs.swift.org/latest/documentation/the-swift-programming-language/protocols/", "Protocol requirements, conformance and extensions."),("The Swift Programming Language — Extensions", "https://docs.swift.org/latest/documentation/the-swift-programming-language/extensions/", "Extensions and protocol conformance extensions.")],
  "generics-associated-types-and-opaque-types": [("The Swift Programming Language — Generics", "https://docs.swift.org/latest/documentation/the-swift-programming-language/generics/", "Generic functions/types, constraints and associated types."),("The Swift Programming Language — Opaque and Boxed Protocol Types", "https://docs.swift.org/latest/documentation/the-swift-programming-language/opaquetypes/", "Opaque result types and boxed protocol types.")],
  "error-handling-and-memory-management": [("The Swift Programming Language — Error Handling", "https://docs.swift.org/latest/documentation/the-swift-programming-language/errorhandling/", "Throwing, catching and propagating errors."),("The Swift Programming Language — Automatic Reference Counting", "https://docs.swift.org/latest/documentation/the-swift-programming-language/automaticreferencecounting/", "Strong/weak/unowned references and reference cycles."),("The Swift Programming Language — Memory Safety", "https://docs.swift.org/latest/documentation/the-swift-programming-language/memorysafety/", "Memory access exclusivity and overlapping accesses.")],
  "concurrency-tasks-actors-and-isolation": [("The Swift Programming Language — Concurrency", "https://docs.swift.org/latest/documentation/the-swift-programming-language/concurrency/", "Tasks, async/await, actors and isolation concepts.")],
  "ownership-features-and-performance": [("Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers", "https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md", "Implemented proposal; parameter ownership modifiers and ABI/source compatibility."),("Swift Evolution SE-0390 — Noncopyable structs and enums", "https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md", "Noncopyable values, borrowing/consuming operations and destruction semantics.")],
  "modules-swift-package-manager-and-interoperability": [("Swift Package Manager — Package Manager Documentation", "https://docs.swift.org/swiftpm/documentation/packagemanager/", "Packages, targets and module structure."),("Swift.org — C++ Interoperability", "https://www.swift.org/documentation/cxx-interop/", "C++ API import/export and interop constraints; C/Objective-C interop is supported by default."),("Swift Package Manager — Module Maps", "https://docs.swift.org/main/documentation/packagemanagerdocs/modulemaps/", "Module maps for C and C++ headers.")]
 }
}
}

# Normalize source lists and annotate automated body visibility.
BODY_REVIEW = {
 "cpp": "OPENED_AND_CHECKED_ON_OFFICIAL_DOCUMENTATION_PAGES; C++20 edition reconciliation still required because eel.is is a living working draft.",
 "dart": "OPENED_AND_CHECKED_ON_OFFICIAL_DART_DOCUMENTATION_PAGES.",
 "kotlin": "OPENED_AND_CHECKED_ON_OFFICIAL_KOTLIN_DOCUMENTATION_PAGES; compiler and backend pinning remains required.",
 "php": "OPENED_AND_CHECKED_ON_OFFICIAL_PHP_MANUAL_PAGES; PHP stable runtime patch and SAPI pin remain required.",
 "ruby": "OPENED_AND_CHECKED_ON_OFFICIAL_RUBY_4_0_DOCUMENTATION_PAGES; exact pages for tooling/testing need independent source review.",
 "rust": "TOPIC_SECTIONS_IDENTIFIED_FROM_OFFICIAL_RUST_BOOK_AND_REFERENCE; two deep links (Send/Sync and async) were listed in official TOC but not fetchable by the web reader; direct manual confirmation remains required.",
 "swift": "TOPIC_SECTION_URLS_IDENTIFIED_FROM_OFFICIAL_SWIFT_BOOK_AND_SWIFT_EVOLUTION; several DocC pages require JavaScript and their rendered body was not available to the browser reader; manual source check required."
}

cat_path = ROOT / "content/source-catalogue.json"
cat = json.loads(cat_path.read_text(encoding="utf-8"))
lang_rows = {row["slug"]: row for row in cat["languages"]}
source_payload = {}
records_updated = 0
for lang, spec in TRACKS.items():
    map_path = ROOT / f"content/{lang}-track-source-mapping-v1.json"
    mapping = json.loads(map_path.read_text(encoding="utf-8"))
    topics_map = {}
    for slug, raw_refs in spec["items"].items():
        refs = [{"title": title, "url": url, "section": section} for title, url, section in raw_refs]
        topics_map[slug] = refs
    if len(topics_map) != 12 or set(topics_map) != set(mapping["topics"]):
        raise SystemExit(f"Topic mismatch in {lang}: {set(mapping['topics']) ^ set(topics_map)}")
    mapping["sourceEdition"] = spec["edition"]
    mapping["accessedOn"] = TODAY
    mapping["status"] = "TOPIC_SPECIFIC_SECTION_URLS_MAPPED; EDITORIAL_AND_EDITION_REVIEW_PENDING"
    mapping["bodyVerification"] = BODY_REVIEW[lang]
    mapping["topics"] = topics_map
    mapping["notes"] = (
        "Exact topic-specific official documentation URLs and section/page labels are mapped as research candidates. "
        "This is not independent editorial approval, does not certify that every proposition in the draft is supported, "
        "does not approve licensing, does not validate the chosen language edition/runtime, and does not change any content "
        "or source review state from DRAFT/PENDING. See bodyVerification for web-reader limitations."
    )
    map_path.write_text(json.dumps(mapping, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    source_payload[lang] = {"oldPortal": spec["portal"], "topics": topics_map, "edition": spec["edition"]}

    # Synchronize the topic-level catalogue; retain all draft/review states.
    for topic in lang_rows[lang]["topics"]:
        slug = topic["slug"]
        refs = topics_map[slug]
        topic["sourceReview"] = {
            "status": "TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING",
            "sourceEdition": spec["edition"],
            "accessedOn": TODAY,
            "bodyVerification": BODY_REVIEW[lang],
            "references": refs,
            "notes": "Mapped official section/page references; technical accuracy, edition alignment and each claim-to-source relationship require an independent reviewer. This status is not source approval."
        }
        records_updated += 1
    # Update the language-level reference list with the full topic-specific reference sources.
    lang_rows[lang]["sources"] = [
        {"title": "Official documentation — topic-specific sources listed in sourceReview per topic", "url": spec["portal"], "kind": "OFFICIAL_DOCUMENTATION", "role": "portal", "notes": "See each topic sourceReview.references for exact chapter/page URLs; source review remains pending."}
    ]
    lang_rows[lang]["sourceVersionPolicy"] = spec["edition"]

cat["status"] = "ALL_180_TOPICS_HAVE_SOURCE_CANDIDATE_LOCATIONS; INDEPENDENT_SOURCE_AND_EDITORIAL_REVIEW_PENDING"
cat["generatedOn"] = TODAY
cat_path.write_text(json.dumps(cat, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Rewrite the 252 authored markdown records to cite exact topic source locations.
kind_suffix = {"reference": "reference", "tutorial": "practical-lab", "interview": "interview"}
for lang, spec in TRACKS.items():
    for slug, refs in spec["items"].items():
        rendered = "\n".join(f"- [{r['title']}]({r['url']}) — {r['section']}" for r in [{"title":a,"url":b,"section":c} for a,b,c in refs])
        for kind in ["reference", "tutorial", "interview"]:
            p = ROOT / "content/library" / lang / slug / f"{kind}.md"
            body = p.read_text(encoding="utf-8")
            if "## Source sections pending" not in body:
                raise SystemExit(f"Expected placeholder missing: {p}")
            # Replace the placeholder heading and its paragraph, not later footer text.
            start = body.index("## Source sections pending")
            end = body.find("\n---\n", start)
            if end < 0:
                raise SystemExit(f"Missing document status separator: {p}")
            new_block = (
                "## Topic-specific official source locations (review pending)\n"
                + rendered + "\n\n"
                + "The links above identify the official chapter/page locations selected for this topic. "
                + BODY_REVIEW[lang] + " These are research mappings, not independent approval. Review the cited material against every normative and explanatory claim before publication.\n"
            )
            body = body[:start] + new_block + body[end:]
            body = body.replace("Exact topic section: PENDING_EDITORIAL_SOURCE_VERIFICATION", "Exact topic section: MAPPED_REVIEW_PENDING")
            body = body.replace("Source sections: PENDING_EDITORIAL_SOURCE_VERIFICATION", "Source sections: TOPIC_SPECIFIC_URLS_MAPPED; INDEPENDENT_REVIEW_PENDING")
            p.write_text(body, encoding="utf-8")

# Emit guarded SQL: 252 content URL updates + 252 source-record URL/title/section updates.
def q(s: str) -> str:
    return "'" + s.replace("\\", "\\\\").replace("'", "''") + "'"

mig = ROOT / "backend/src/main/resources/db/migration/V47__map_remaining_topic_source_sections.sql"
lines = [
"-- Codivara V59: map 84 remaining language topics to official topic-specific source locations.",
"-- UPDATE-only; preserves content/source IDs, relationships, DRAFT status, PENDING source review, and publication gate.",
"-- Mappings are research candidates, not approvals; edition/body/editorial review remains mandatory.",
"-- Rehearse clean-install and upgrade paths on MySQL 8.4 with a verified backup before execution.",
"SET NAMES utf8mb4;", ""
]
record_count = 0
for lang, data in source_payload.items():
    old_portal = data["oldPortal"]
    for topic_slug, refs in data["topics"].items():
        primary = refs[0]
        for content_type, table, suffix in [
            ("REFERENCE", "language_reference_articles", "reference"),
            ("TUTORIAL", "tutorials", "practical-lab"),
            ("INTERVIEW", "interview_questions", "interview")]:
            content_slug = f"{topic_slug}-{suffix}"
            # Keep the learning content itself DRAFT; update only the precise official-source URL.
            lines.append(
                f"UPDATE {table} x JOIN languages l ON l.id=x.language_id "
                f"SET x.official_source_url={q(primary['url'])} "
                f"WHERE l.slug={q(lang)} AND x.slug={q(content_slug)} "
                f"AND x.status='DRAFT' AND x.review_status='DRAFT' "
                f"AND x.official_source_url={q(old_portal)};"
            )
            # The source row stays PENDING. Do not approve it or set VERIFIED.
            lines.append(
                f"UPDATE learning_content_sources s SET s.source_title={q(primary['title'])}, "
                f"s.source_url={q(primary['url'])}, s.source_section_hint={q(primary['section'])}, "
                f"s.source_version={q(data['edition'])}, s.source_review_status='PENDING', "
                f"s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL "
                f"WHERE s.content_type={q(content_type)} AND s.content_id=(SELECT id FROM {table} "
                f"WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(content_slug)}) "
                f"AND s.source_review_status='PENDING' AND s.source_url={q(old_portal)};"
            )
            record_count += 2
lines.append("")
mig.write_text("\n".join(lines), encoding="utf-8")

# Update project inventory and source-review wording without altering any publication fields.
for fname in ["content/library-manifest.json", "content/generation-summary.json"]:
    p = ROOT / fname
    d = json.loads(p.read_text(encoding="utf-8"))
    d["source_review_status"] = (
        "TOPIC-SOURCE LOCATIONS MAPPED: 180/180 topics have topic-level official chapter/page candidates "
        "(96 previously mapped and 84 newly mapped in V59). Independent source/claim review remains pending. "
        "For the new 84: six tracks have relevant official page bodies opened (C++, Dart, Kotlin, PHP, Ruby, Rust) "
        "with the noted Rust deep-link fetch limitations; Swift has official section URLs mapped but several DocC bodies "
        "were not readable because the pages require JavaScript. C++20 edition reconciliation also remains pending."
    )
    d["source_policy"] = (
        "All 180 topics now have candidate topic-specific official source locations. Existing 96 mappings were retained; "
        "84 additional mappings are documented in V59. Candidate mapping is not independent source verification or approval. "
        "Source review remains PENDING in the database and catalogue."
    )
    d["content_revision"] = "V59_ALL_180_TOPICS_HAVE_TOPIC_LEVEL_SOURCE_CANDIDATES; INDEPENDENT_REVIEW_PENDING"
    d["generated_on"] = TODAY
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Repository source map evidence index, with explicit limitations.
evidence = {
 "revision": "session1-source-mapping-evidence-v59",
 "accessedOn": TODAY,
 "topicsMappedThisRevision": 84,
 "tracks": {lang: {"topicCount": 12, "bodyVerification": BODY_REVIEW[lang]} for lang in TRACKS},
 "allContentRecordsRemainDraft": True,
 "allDatabaseSourceReviewRowsRemainPending": True,
 "independentSourceAndEditorialReview": "PENDING",
 "notes": [
  "The current eel.is C++ document is a living working draft; its clause labels are navigational and are not claimed to be the published C++20 ISO text.",
  "The official Rust Book TOC lists the Send/Sync and async sections, but those two deep-link pages were not fetchable through the web reader during this pass.",
  "Several Swift DocC topic pages require JavaScript and could not be text-inspected by the web reader; a source editor must manually inspect them.",
  "A mapped URL does not prove the associated learning draft is technically correct, complete, or properly licensed; independent review remains mandatory.",
  "No source row was promoted to VERIFIED and no learning record was published."
 ]
}
(ROOT / "content/session1-source-mapping-evidence-v59.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")

print(f"V59 source mapping recorded: {records_updated}/84 topics; SQL statements={record_count}; migration={mig.relative_to(ROOT)}")
