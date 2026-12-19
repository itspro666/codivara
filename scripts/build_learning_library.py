#!/usr/bin/env python3
"""Generate Codivara's first-pass 15-language / 180-topic draft content pack.

All generated records remain DRAFT. No code example is represented as executed or
verified. The generated Flyway migration is idempotent at the logical content level
through stable slugs and is intended to be applied once by Flyway.
"""
from __future__ import annotations
import json, re, hashlib
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
MIGRATIONS = ROOT / 'backend/src/main/resources/db/migration'
CONTENT_ROOT = ROOT / 'content/library'

LANG = {
'python': {
 'name':'Python','source':'https://docs.python.org/3/reference/index.html','source_title':'Python Language Reference',
 'source_version':'Python 3; pin exact interpreter version during verification',
 'tool':'CPython','notes':[
  'Python names are bindings to objects; assignment binds a name and does not implicitly copy a mutable object.',
  'The language defines object behavior while CPython-specific details such as reference counting are implementation details and must be labelled as such.',
  'Indentation is part of block syntax. Truth-value testing, rich comparisons and operator overloading can invoke user-defined methods.',
  'Functions are objects. Closures retain references to lexical variables, and default argument expressions are evaluated when the function is defined.',
  'Lists are mutable sequences, tuples are immutable sequence containers, dictionaries preserve insertion order, and comprehensions create new collections.',
  'Imports are resolved through Python’s import system; a package layout and module search path affect which module is loaded.',
  'Classes participate in the data model through attributes, descriptors, special methods and method resolution order.',
  'Exceptions propagate until handled; context managers provide structured setup and cleanup through the with statement.',
  'Generators suspend and resume execution; async coroutines cooperate through an event loop and do not automatically make blocking work non-blocking.',
  'Type annotations support static analysis but are not generally enforced by the Python runtime.',
  'Threads, processes and asyncio have different scheduling and memory-sharing models; choose based on workload and library behavior.',
  'Packaging, tests and profiling are separate engineering concerns; reproducible environments and measurements matter more than intuition.'
 ]},
'javascript': {
 'name':'JavaScript','source':'https://tc39.es/ecma262/','source_title':'ECMAScript Language Specification; MDN JavaScript Guide for learner explanations',
 'source_version':'ECMAScript 2026; host APIs must be labelled Browser or Node.js separately',
 'tool':'ECMAScript runtime (Node.js or browser, specified per example)','notes':[
  'JavaScript source is parsed and evaluated by an ECMAScript implementation; browser and Node.js APIs are host-environment facilities, not all part of ECMAScript.',
  'ECMAScript distinguishes primitive values from objects; coercion rules affect operators, equality and property access.',
  'let and const are block-scoped lexical bindings; var is function-scoped and has different hoisting behavior.',
  'Functions create lexical environments; arrow functions capture this lexically while ordinary functions determine this from the call form.',
  'Objects use prototype-based delegation. class syntax is built on the object/prototype model rather than a separate classical object system.',
  'Arrays are ordered indexed objects; Map and Set provide explicit key/value and uniqueness semantics.',
  'ES modules have static import/export declarations; CommonJS is a Node.js module system and should not be confused with ECMAScript modules.',
  'Promises represent eventual completion; async functions return promises and await suspends that function without blocking the host thread.',
  'Iterators expose a next protocol; generators provide a convenient way to implement iterator-producing functions.',
  'Exceptions and rejected promises are different control-flow paths; memory reclamation is implementation-managed and timing is not deterministic.',
  'The DOM and Web APIs are specified by web-platform standards; Node.js has a different host API surface.',
  'Node.js APIs include filesystem, process and networking facilities; availability and behavior depend on Node.js version and runtime permissions.'
 ]},
'java': {
 'name':'Java','source':'https://docs.oracle.com/javase/specs/jls/se21/html/index.html','source_title':'Java Language Specification, Java SE 21',
 'source_version':'Java SE 21 baseline; newer language features must state their minimum release',
 'tool':'OpenJDK 21','notes':[
  'The JDK supplies development tools and runtime components; Java source is compiled to class files that execute on a compatible JVM.',
  'Java has primitive values and reference values. Method arguments are always passed by value, including when the copied value is an object reference.',
  'Control flow includes branching and loops; arrays have fixed length, while String is immutable.',
  'Classes define state and behavior; constructors initialize instances, while records model transparent data aggregates with generated members.',
  'Inheritance enables subtype relationships; interfaces define contracts, and dynamic dispatch selects overridden instance methods at runtime.',
  'Checked exceptions participate in compile-time handling rules; packages and access modifiers control names and accessibility.',
  'Generics are checked by the compiler and mostly implemented through type erasure; collections provide reusable data structures.',
  'Lambdas target functional interfaces; streams describe aggregate operations and are not themselves general-purpose mutable collections.',
  'The Java Memory Model defines visibility and ordering; thread pools and virtual threads are different concurrency tools with different resource trade-offs.',
  'The JVM specification describes class files, loading, verification, runtime data areas and execution; implementation details vary by JVM.',
  'Garbage collection reclaims unreachable objects, but collection timing is not deterministic and tuning must be driven by measurements.',
  'Reflection and annotations expose metadata at runtime; modules and I/O APIs introduce explicit boundaries and resource lifecycle concerns.'
 ]},
'c': {
 'name':'C','source':'https://www.open-std.org/jtc1/sc22/wg14/','source_title':'ISO/IEC JTC 1/SC 22/WG 14 — C language standardization group',
 'source_version':'C17 baseline; identify C23 features and compiler flags separately',
 'tool':'GCC or Clang in an explicitly selected C language mode','notes':[
  'A C program is translated through preprocessing, compilation, assembly and linking; a translation unit is the result after preprocessing one source file.',
  'Declarations specify types and identifiers; integer conversions, integer promotions and effective type rules affect expression behavior.',
  'C expressions have defined precedence and sequencing rules; a program must not depend on unsequenced conflicting side effects.',
  'Functions have linkage and storage duration rules; external definitions and declarations must agree across translation units.',
  'Array expressions often convert to pointers to their first element, but arrays and pointers are distinct types and have different sizeof behavior.',
  'Structures, unions and enumerations model aggregate, overlapping and named integer-constant data; padding and bit-field layout can be implementation-defined.',
  'Allocated storage obtained from malloc-family functions must be checked and released; object lifetime and pointer validity are programmer responsibilities.',
  'Headers declare interfaces; macros are token-level substitutions and can evaluate arguments more than once unless carefully designed.',
  'Standard I/O uses streams and library functions; check return values and distinguish text from binary data where portability matters.',
  'Undefined behavior imposes no requirements on an implementation; alignment, integer overflow and object bounds must be handled deliberately.',
  'Function pointers allow callbacks but their types must match the called function; incompatible function-pointer calls are not portable.',
  'Build flags, warnings, debuggers and sanitizers expose different classes of defects; sanitizer success is not a proof of correctness.'
 ]},
'cpp': {
 'name':'C++','source':'https://eel.is/c++draft/','source_title':'ISO/IEC JTC 1/SC 22/WG 21 — C++ Standardization Committee',
 'source_version':'C++20 baseline; label C++23 features and compiler support',
 'tool':'G++ or Clang++ in an explicitly selected C++ language mode','notes':[
  'C++ builds translation units and links program entities; the One Definition Rule and header inclusion model affect program structure.',
  'Initialization syntax, value categories and type deduction affect which constructors and conversions are selected.',
  'Pointers and references have distinct semantics; object lifetime and ownership must be reasoned about independently of a variable’s scope.',
  'RAII ties resource acquisition and release to object lifetime; destructors run during normal scope exit and stack unwinding.',
  'Virtual functions support runtime dispatch through base-class interfaces; object slicing and non-virtual destruction are important hazards.',
  'Templates are instantiated with types and values; concepts constrain template arguments and improve diagnostics for generic interfaces.',
  'Standard containers manage their own storage and iterators have invalidation rules; algorithms operate on iterator ranges.',
  'Move operations enable transfer of resources from expiring objects; std::move is a cast and does not itself move anything.',
  'Lambdas are closure objects; ranges compose views and algorithms while lifetime and borrowing rules remain important.',
  'Exceptions and RAII work together for resource safety; noexcept affects guarantees and optimization opportunities.',
  'The C++ memory model defines data races and atomic ordering; unsynchronized conflicting accesses can produce undefined behavior.',
  'Compiler optimization assumes the program has no undefined behavior; sanitizers and static analysis complement tests but do not prove correctness.'
 ]},
'csharp': {
 'name':'C#','source':'https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/','source_title':'Microsoft C# Language Reference',
 'source_version':'C# 14 / .NET 10; pin LangVersion, target framework and SDK',
 'tool':'.NET SDK / Roslyn compiler','notes':[
  'C# source is compiled by Roslyn into assemblies containing intermediate language and metadata; the .NET runtime executes managed code.',
  'C# has value types and reference types; assignment and parameter passing copy values, with reference-type values being object references.',
  'Control flow and method parameter modifiers have defined semantics; nullable annotations do not change runtime representation by themselves.',
  'Classes, structs, records and interfaces serve different modeling needs; choose according to identity, value semantics and inheritance requirements.',
  'Virtual dispatch and pattern matching support polymorphism and expressive control flow; exhaustiveness depends on the construct and type shape.',
  'Generics preserve type information at runtime for many scenarios; LINQ query syntax is translated to method calls and execution may be deferred.',
  'Delegates represent callable references, events provide publisher/subscriber patterns, and lambdas create function objects.',
  'IDisposable and using provide deterministic cleanup for resources; garbage collection alone does not release unmanaged resources promptly.',
  'Task-based asynchronous methods model completion and cancellation; async does not imply a new thread.',
  'Nullable reference types are compile-time analysis annotations; runtime null checks and API validation are still needed at boundaries.',
  'GC manages managed memory; Span<T> and Memory<T> enable efficient views over contiguous memory with lifetime constraints.',
  'Reflection and attributes expose metadata; performance work should measure allocations, JIT behavior and hot paths.'
 ]},
'typescript': {
 'name':'TypeScript','source':'https://www.typescriptlang.org/docs/handbook/intro.html','source_title':'TypeScript Handbook',
 'source_version':'Pin TypeScript version, ECMAScript target and module mode',
 'tool':'TypeScript compiler plus JavaScript runtime','notes':[
  'The TypeScript compiler checks source types and emits JavaScript; type annotations and most type-only constructs are erased and are not runtime validation.',
  'Type inference derives types from values and contexts; strict compiler options affect how much uncertainty is surfaced.',
  'Functions, object types and arrays describe the shapes accepted by an API; runtime values still follow JavaScript semantics.',
  'Union types model alternatives; narrowing uses control-flow analysis and runtime checks to refine what the compiler can safely assume.',
  'TypeScript is structurally typed for most object compatibility; interfaces and type aliases are compile-time descriptions with different extension capabilities.',
  'Generics preserve relationships between input and output types rather than replacing them with any; constraints express required capabilities.',
  'Classes emit JavaScript class behavior while access modifiers mostly affect static checking; private fields with # have runtime privacy semantics.',
  'Declaration files describe types of JavaScript modules and libraries; module resolution depends on compiler options and package metadata.',
  'Conditional and mapped types transform types at compile time; recursive and distributive behavior can increase checker complexity.',
  'Utility types compose existing type transformations; type-level programming should remain readable and avoid excessive compile-time complexity.',
  'External JavaScript data is untrusted at runtime; validate parsed JSON or network input with runtime schemas before relying on static types.',
  'Compiler options, project references and build modes shape large repositories; emitted target and module format must match deployment.'
 ]},
'php': {
 'name':'PHP','source':'https://www.php.net/manual/en/language.types.php','source_title':'PHP Manual — Language Reference and Types',
 'source_version':'PHP 8.x; pin exact PHP runtime and enabled extensions during verification',
 'tool':'PHP CLI / PHP-FPM as specified','notes':[
  'PHP code may run in CLI or a web server SAPI; request lifecycle and available globals differ by execution environment.',
  'PHP variables are dynamically typed; type declarations, coercion rules and strict_types settings affect parameter and return behavior.',
  'Control structures define branching and loops; functions have parameter, return, scope and closure semantics.',
  'PHP arrays are ordered maps that can behave as lists, dictionaries or mixed key/value structures; they are not the same abstraction as a fixed-size C array.',
  'Objects use classes, interfaces and traits; traits compose methods and are not a substitute for carefully designed object contracts.',
  'Namespaces define name scopes; Composer autoloading maps package and class namespaces according to configuration.',
  'Throwable, Error and Exception participate in different parts of PHP error handling; not every failure is safely handled by catching Exception alone.',
  'Generators yield values lazily; iterators provide a common traversal protocol and attributes attach metadata to declarations.',
  'Union and intersection types constrain accepted values; static analyzers can find defects not caught by runtime declarations.',
  'HTTP input, cookies and sessions are untrusted boundaries; validate, authorize and encode data according to its destination.',
  'PDO parameter binding separates values from SQL syntax; transaction behavior depends on the driver and storage engine.',
  'OPcache reduces repeated compilation work; profiling should distinguish application time, I/O, database latency and cache behavior.'
 ]},
'go': {
 'name':'Go','source':'https://go.dev/ref/spec','source_title':'The Go Programming Language Specification',
 'source_version':'Go 1.27 spec snapshot; pin compiler/toolchain and go directive',
 'tool':'Go toolchain','notes':[
  'Go organizes source into packages and modules; go.mod records module identity and dependency requirements.',
  'Go is statically typed; declarations, inferred types and zero values determine the initial state of variables.',
  'Go has explicit control flow and functions can return multiple values, commonly pairing a result with an error.',
  'Arrays have fixed length and are values; slices describe a segment of an underlying array and may share backing storage.',
  'Structs compose fields and methods; embedding promotes selectors but is not inheritance in the class-based sense.',
  'Interfaces are satisfied implicitly by implementing their method set; a nil interface and an interface holding a typed nil are not identical.',
  'Errors are ordinary values; panic and recover are intended for exceptional control flow rather than routine error handling.',
  'Modules manage versioned dependencies; package import paths and module paths are related but not interchangeable in every context.',
  'Goroutines are lightweight concurrent executions; channels communicate values and select coordinates channel operations.',
  'The Go memory model specifies synchronization and visibility; data races remain bugs even if the program appears to work.',
  'Context carries cancellation, deadlines and request-scoped values; networking APIs should propagate cancellation through work.',
  'The testing package, race detector, pprof and go vet address different quality concerns and should be used together.'
 ]},
'rust': {
 'name':'Rust','source':'https://doc.rust-lang.org/stable/reference/','source_title':'The Rust Reference',
 'source_version':'Rust 2024 edition; pin exact rustc and Cargo toolchain for verification',
 'tool':'rustc / Cargo','notes':[
  'Cargo manages packages, dependencies and build profiles; a crate is the compilation unit and package metadata is recorded in Cargo.toml.',
  'Bindings are immutable by default; mutability is explicit and scalar types have well-defined value semantics.',
  'Ownership assigns each value a responsible owner; moves transfer ownership and borrowing allows temporary access under aliasing rules.',
  'References and slices are borrows whose validity must not outlive the data they refer to; lifetimes describe these relationships.',
  'Enums model alternatives and pattern matching forces explicit handling of variants where the compiler can determine exhaustiveness.',
  'Traits define shared behavior; generic bounds constrain type parameters and monomorphization is common for statically dispatched generics.',
  'Option and Result encode absence and recoverable failure; the ? operator propagates compatible errors from the enclosing function.',
  'Iterators and closures compose lazy transformations; collect chooses the target collection type from context or annotation.',
  'Modules and crates control privacy and compilation boundaries; visibility is private by default unless exposed.',
  'Send and Sync are marker traits governing safe transfer and shared references across threads; they are not substitutes for synchronization design.',
  'Unsafe blocks allow operations whose safety invariants must be upheld by the programmer; unsafe does not disable all compiler checks.',
  'Macros generate syntax and async futures represent suspended computations; runtime executors are separate from the language syntax.'
 ]},
'kotlin': {
 'name':'Kotlin','source':'https://kotlinlang.org/docs/home.html','source_title':'Kotlin Official Documentation',
 'source_version':'Pin Kotlin compiler and target platform (JVM, JS, Native, Multiplatform)',
 'tool':'Kotlin compiler and selected target runtime','notes':[
  'Kotlin source is compiled for a selected target; JVM, JavaScript and Native behavior must not be treated as one identical runtime.',
  'val creates a read-only binding and var a mutable binding; the type system is statically checked with inference.',
  'Functions support default arguments, named calls and lambdas; trailing-lambda syntax is a call-site convenience.',
  'Nullable and non-nullable types are distinct in the type system; Java interop and platform types create boundary cases.',
  'Classes, data classes, objects and inheritance are explicit language constructs; data classes generate component and copy operations.',
  'Interfaces and delegation support composition; sealed hierarchies constrain known subclasses within language rules.',
  'Collections distinguish read-only interfaces from mutable interfaces; sequences can defer intermediate operations.',
  'Variance and type erasure affect generic APIs; use-site and declaration-site variance solve different problems.',
  'Scope functions are ordinary inline library functions with different receiver/argument conventions; they do not change object lifetime.',
  'Coroutines are provided by Kotlin coroutine libraries and compiler support; structured concurrency depends on coroutine scopes and cancellation.',
  'Java interoperability introduces platform types, nullability and JVM signature constraints that must be considered at API boundaries.',
  'Multiplatform source sets separate common code from platform-specific implementations; build tooling determines which code is compiled.'
 ]},
'swift': {
 'name':'Swift','source':'https://www.swift.org/documentation/tspl/','source_title':'The Swift Programming Language',
 'source_version':'Pin Swift compiler and language mode; separate Apple frameworks',
 'tool':'Swift compiler / Swift Package Manager','notes':[
  'Swift packages and targets define module structure; build behavior depends on the selected Swift toolchain and platform.',
  'let creates a constant binding and var a variable binding; type inference is strong but declarations still have static types.',
  'Control flow, functions and closures have value semantics and capture rules; escaping closures can outlive their call site.',
  'Optionals model the presence or absence of a value; forced unwraps can trap and should be justified by an established invariant.',
  'Structures and enumerations are value types while classes are reference types; copying and identity therefore differ.',
  'Properties and methods can have observers and access control; property wrappers are library/compiler features with specific expansion rules.',
  'Protocols define requirements and extensions supply shared implementations; protocol-oriented design is not simply class inheritance.',
  'Generics preserve type relationships; associated types and opaque types express different forms of abstraction.',
  'Swift uses ARC for class instances; value types and copy-on-write standard-library collections require separate memory explanations.',
  'Tasks and actors support structured concurrency and isolation; actor isolation reduces data races but does not eliminate logical race conditions.',
  'Ownership features and borrowing rules are version-sensitive; only teach them with a pinned compiler and accepted feature mode.',
  'Swift Package Manager handles packages and dependencies; interoperability has distinct rules for C, Objective-C and platform APIs.'
 ]},
'ruby': {
 'name':'Ruby','source':'https://docs.ruby-lang.org/en/4.0/','source_title':'Ruby 4.0 Documentation',
 'source_version':'Ruby 4.0 docs; identify MRI or another implementation',
 'tool':'Ruby interpreter (implementation specified per example)','notes':[
  'Ruby programs can be run as scripts or in IRB; runtime version and implementation affect available features and performance.',
  'Everything is an object in Ruby’s object model; local variables, constants and instance variables have different lookup and lifetime rules.',
  'Blocks are code passed to methods; methods, blocks and control-flow keywords have distinct return and break behavior.',
  'Arrays and hashes are core collection types; Enumerable methods build on each and commonly use blocks for transformation.',
  'Classes and modules support inheritance, mixins and namespace organization; included and prepended modules alter method lookup.',
  'Method lookup follows a defined ancestor chain; public, protected and private visibility affect call sites, not data privacy.',
  'Blocks, Proc objects and lambdas differ in arity and non-local control-flow behavior; closures retain access to captured variables.',
  'Exceptions propagate through rescue/ensure; ensure is used for cleanup while block-based APIs often provide safer resource lifetimes.',
  'Symbols are immutable identifier-like objects; reflection and metaprogramming can make behavior dynamic but also harder to reason about.',
  'Threads and fibers serve different scheduling models; MRI implementation details and the Global VM Lock must not be generalized to every Ruby runtime.',
  'Gems package reusable libraries and Bundler resolves dependency graphs; lockfiles help make application installs reproducible.',
  'Tests, benchmarks and profilers answer different questions; optimize measured bottlenecks instead of relying on microbenchmark guesses.'
 ]},
'dart': {
 'name':'Dart','source':'https://dart.dev/language','source_title':'Dart Language Documentation',
 'source_version':'Dart 3.x; pin exact Dart SDK and compilation target during verification',
 'tool':'Dart SDK','notes':[
  'The Dart SDK supplies the language tools; standalone Dart, web output and Flutter applications have different surrounding APIs.',
  'Dart uses sound null safety; nullable and non-nullable types are distinct, with flow analysis refining local variables.',
  'Operators, patterns and control flow can destructure data; pattern syntax is version-sensitive and should be tested with the selected SDK.',
  'Functions are first-class objects and lexical scope determines how closures capture variables.',
  'Lists, sets, maps, records and iterables represent different collection and product data structures; iteration may be eager or lazy.',
  'Classes, mixins, extensions and enums support reuse and modeling; extension methods are resolved statically rather than adding members at runtime.',
  'Generic type parameters and bounds preserve type relationships; runtime reification differs from erased generic systems.',
  'Exceptions represent failures; asynchronous errors surface through Future completion and must be awaited or handled.',
  'Future models one eventual result while Stream models a sequence of asynchronous events; async and await compose these APIs.',
  'Isolates have separate memory and communicate through ports; they are not shared-memory threads.',
  'Libraries and packages define reusable code; pubspec.yaml records dependencies and SDK constraints.',
  'Interop and performance depend on compilation target; test and profile the actual target rather than extrapolating from VM behavior.'
 ]},
'sql': {
 'name':'SQL','source':'https://dev.mysql.com/doc/refman/8.4/en/','source_title':'MySQL 8.4 Reference Manual (SQL examples use MySQL dialect)',
 'source_version':'MySQL 8.4 dialect; label standard SQL and vendor-specific behavior separately',
 'tool':'MySQL 8.4 server/client','notes':[
  'SQL is declarative: a query describes the desired result and the database optimizer chooses an execution plan. Relational theory and SQL’s bag semantics are not identical.',
  'SELECT projects expressions from table expressions; WHERE filters rows before grouping and ORDER BY controls presentation order.',
  'NULL represents an unknown or missing value and ordinary comparisons with NULL yield UNKNOWN; use IS NULL and explicit three-valued logic.',
  'Joins combine table expressions; join predicates and outer-join filter placement can change which unmatched rows survive.',
  'Aggregate functions operate on groups; COUNT(*) counts rows while COUNT(expr) excludes NULL values, and HAVING filters groups.',
  'Subqueries can be scalar, row-valued or table-valued; CTEs name query expressions and recursive CTE behavior varies by dialect.',
  'INSERT, UPDATE and DELETE change rows; MERGE support and semantics vary significantly among database vendors.',
  'Constraints enforce data integrity at the database boundary; primary, unique, foreign-key and check constraints have different purposes.',
  'Transactions group statements under an isolation and durability model; exact locking and isolation behavior depend on the engine and storage engine.',
  'Indexes trade write/storage cost for access paths; EXPLAIN output and optimizer choices are database-specific.',
  'Views store query definitions; procedures, functions and triggers are procedural database features with vendor-specific syntax.',
  'Window functions calculate across related rows without collapsing them into one row per group; frames and ordering semantics must be explicit.'
 ]}
}

# Topic keyword classifier used to create topic-specific draft examples and lessons.
def category(title: str, lang: str) -> str:
    t = title.lower()
    if any(x in t for x in ['compilation','toolchain','getting started','execution','project model','runtime','installation','build systems','packaging','testing','profiling','performance','module resolution','project configuration','workspace','package structure']): return 'tooling'
    if any(x in t for x in ['concurrency','thread','goroutine','channel','async','coroutine','promise','event loop','isolate','fiber','task','actor','synchronization','memory model']): return 'concurrency'
    if any(x in t for x in ['ownership','borrowing','lifetime','pointer','memory','allocation','garbage','resource','object lifetime','unsafe','alignment']): return 'memory'
    if any(x in t for x in ['exception','error','panic','recover','result','option','null safety','optional','null semantics']): return 'errors'
    if any(x in t for x in ['generic','template','type system','typing','type inference','type erasure','variance','conditional','mapped','utility types','concepts','traits']): return 'types'
    if any(x in t for x in ['class','object','struct','record','inheritance','polymorphism','interface','protocol','enum','mixin','trait','data model','virtual dispatch','extension']): return 'objects'
    if any(x in t for x in ['function','method','closure','lambda','block','callback','delegate','iterator','generator','coroutine']): return 'functions'
    if any(x in t for x in ['array','slice','collection','container','map','set','iterable','enumerable','string','range','aggregate']): return 'collections'
    if any(x in t for x in ['module','package','import','namespace','crate','library','composer','bundler','pub tooling','interop']): return 'modules'
    if any(x in t for x in ['sql','select','relational','join','transaction','index','window','query','database','insert','update','delete','null','aggregate']): return 'sql'
    if any(x in t for x in ['control flow','operator','expression','binding','variable','declaration','type','constant','value']): return 'control'
    return 'fundamentals'


SOURCE_KINDS = {
    'python': 'OFFICIAL_DOCUMENTATION',
    'javascript': 'LANGUAGE_STANDARD',
    'java': 'LANGUAGE_STANDARD',
    'c': 'LANGUAGE_STANDARD',
    'cpp': 'OFFICIAL_DOCUMENTATION',
    'csharp': 'OFFICIAL_DOCUMENTATION',
    'typescript': 'OFFICIAL_DOCUMENTATION',
    'php': 'OFFICIAL_DOCUMENTATION',
    'go': 'LANGUAGE_STANDARD',
    'rust': 'OFFICIAL_DOCUMENTATION',
    'kotlin': 'OFFICIAL_DOCUMENTATION',
    'swift': 'OFFICIAL_DOCUMENTATION',
    'ruby': 'OFFICIAL_DOCUMENTATION',
    'dart': 'OFFICIAL_DOCUMENTATION',
    'sql': 'OFFICIAL_DOCUMENTATION',
}

# A second, clearly labelled C++ research source. This is a public working-draft
# mirror useful for clause lookup, not the published ISO standard.
SUPPLEMENTAL_SOURCES = {
    'cpp': {
        'title': 'C++ public working draft mirror (secondary reference, not the published ISO standard)',
        'url': 'https://eel.is/c++draft/',
        'kind': 'AUTHORITATIVE_REFERENCE',
        'notes': 'Public working draft mirror for research only. Confirm the relevant published ISO/IEC 14882 edition and applicable defect reports before publication.',
    }
}

DB_LANGUAGE_VERSIONS = {
    'python': 'Python 3',
    'javascript': 'ECMAScript 2026',
    'java': 'Java SE 21',
    'c': 'C17; label C23 features separately',
    'cpp': 'C++20; label C++23 additions separately',
    'csharp': 'C# 14 / .NET 10',
    'typescript': 'TypeScript; pin compiler and target',
    'php': 'PHP 8.x; pin runtime and extensions',
    'go': 'Go 1.27; pin toolchain and go directive',
    'rust': 'Rust 2024 edition; pin rustc and Cargo',
    'kotlin': 'Kotlin; pin compiler and target platform',
    'swift': 'Swift; pin compiler and language mode',
    'ruby': 'Ruby 4.0; specify implementation',
    'dart': 'Dart 3.x; pin SDK and target',
    'sql': 'MySQL 8.4 dialect; label dialect-specific behavior',
}

EXAMPLES = {
'python': {
 'tooling':('from pathlib import Path\n\nproject_file = Path("notes.txt")\nprint(project_file.suffix)', 'A small standard-library example that uses pathlib rather than manual path concatenation.'),
 'control':('quantity = 3\nunit_price = 19.50\nif quantity > 0:\n    total = quantity * unit_price\n    print(f"Total: {total:.2f}")', 'A conditional block uses indentation as syntax; the f-string formats a computed value.'),
 'functions':('def subtotal(prices: list[float]) -> float:\n    return sum(prices)\n\nprint(subtotal([12.5, 7.5]))', 'The function binds a name to a callable object and returns the sum; the annotation is not runtime enforcement.'),
 'collections':('prices = [12.5, 7.5, 5.0]\npositive = [price for price in prices if price > 0]\nprint(sum(positive))', 'A list comprehension creates a new list and does not mutate the source list.'),
 'objects':('class Order:\n    def __init__(self, total: float) -> None:\n        self.total = total\n\norder = Order(25.0)\nprint(order.total)', 'An instance stores attributes in its object state; self is an explicit method parameter by convention.'),
 'errors':('try:\n    amount = float("12.50")\nexcept ValueError as error:\n    print(f"Invalid amount: {error}")', 'Catch the specific conversion error instead of using a broad bare except.'),
 'concurrency':('import asyncio\n\nasync def get_value() -> int:\n    await asyncio.sleep(0)\n    return 42\n\nprint(asyncio.run(get_value()))', 'The coroutine yields control at await; asyncio.run creates and manages the event loop for this small program.'),
 'memory':('from contextlib import closing\n\nwith open("sample.txt", "w", encoding="utf-8") as file:\n    file.write("Codivara")', 'The with statement guarantees that the file context is exited, including when an exception propagates.'),
 'types':('from typing import TypeVar\n\nT = TypeVar("T")\ndef first(items: list[T]) -> T:\n    return items[0]\n\nprint(first([10, 20]))', 'TypeVar expresses a relationship between the input element type and the return type; an empty list needs separate handling.'),
 'modules':('import math\n\nprint(math.isclose(math.sqrt(9), 3.0))', 'Import binds a module object; names are resolved through Python’s import system.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'The query groups rows before ordering the aggregate result; it assumes an orders table with customer_id.'),
 'fundamentals':('message = "Codivara"\nprint(message.upper())', 'A string is an immutable sequence; upper() returns a new string.')},
'javascript': {
 'tooling':('const path = new URL("./notes.txt", import.meta.url);\nconsole.log(path.pathname);', 'This uses an ES module context; import.meta.url is available in modules, not classic scripts.'),
 'control':('const quantity = 3;\nconst unitPrice = 19.5;\nif (quantity > 0) {\n  console.log(`Total: ${quantity * unitPrice}`);\n}', 'const prevents rebinding the identifier; it does not make referenced objects deeply immutable.'),
 'functions':('function subtotal(prices) {\n  return prices.reduce((sum, price) => sum + price, 0);\n}\nconsole.log(subtotal([12.5, 7.5]));', 'The function returns a number; reduce uses an explicit initial accumulator value.'),
 'collections':('const prices = [12.5, 7.5, 5];\nconst positive = prices.filter((price) => price > 0);\nconsole.log(positive.length);', 'filter creates a new array and leaves the original array unchanged.'),
 'objects':('class Order {\n  constructor(total) { this.total = total; }\n}\nconst order = new Order(25);\nconsole.log(order.total);', 'The class declaration creates constructor and prototype behavior; instances are objects.'),
 'errors':('try {\n  const amount = Number("12.50");\n  if (!Number.isFinite(amount)) throw new Error("Invalid amount");\n} catch (error) {\n  console.error(error.message);\n}', 'Number conversion alone may produce NaN; validate the resulting number.'),
 'concurrency':('async function getValue() {\n  await Promise.resolve();\n  return 42;\n}\ngetValue().then(console.log);', 'An async function always returns a Promise; await schedules continuation after the awaited promise settles.'),
 'memory':('const cache = new Map();\ncache.set("order-1", { total: 25 });\nconsole.log(cache.get("order-1").total);', 'Map stores object references; garbage collection timing is implementation-managed.'),
 'types':('function first(items) {\n  if (items.length === 0) return undefined;\n  return items[0];\n}\nconsole.log(first([10, 20]));', 'The runtime does not enforce a generic type parameter; callers must handle the empty case.'),
 'modules':('export function total(prices) {\n  return prices.reduce((sum, value) => sum + value, 0);\n}', 'This is an ES module export; the consumer imports it using a module specifier.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'The database query is SQL, not JavaScript; it is included to illustrate a host/database boundary.'),
 'fundamentals':('const message = "Codivara";\nconsole.log(message.toUpperCase());', 'Strings are primitive values; toUpperCase returns a new string.')},
'java': {
 'tooling':('public class Main {\n    public static void main(String[] args) {\n        System.out.println(Main.class.getName());\n    }\n}', 'Compile with javac and run the class with a compatible Java runtime; Java 21 is the project baseline.'),
 'control':('int quantity = 3;\nBigDecimal unitPrice = new BigDecimal("19.50");\nif (quantity > 0) {\n    System.out.println(unitPrice.multiply(BigDecimal.valueOf(quantity)));\n}', 'BigDecimal avoids binary floating-point representation issues for decimal money values.'),
 'functions':('static int subtotal(int[] prices) {\n    return Arrays.stream(prices).sum();\n}', 'A method belongs to a class; this example requires java.util.Arrays to be imported.'),
 'collections':('List<Integer> prices = List.of(12, 7, 5);\nint total = prices.stream().mapToInt(Integer::intValue).sum();\nSystem.out.println(total);', 'List.of creates an unmodifiable list; the stream operation computes a primitive int sum.'),
 'objects':('record Order(BigDecimal total) { }\nOrder order = new Order(new BigDecimal("25.00"));\nSystem.out.println(order.total());', 'A record models data and generates accessors and value-oriented methods; it is not a mutable JavaBean.'),
 'errors':('try {\n    int amount = Integer.parseInt("12");\n} catch (NumberFormatException ex) {\n    System.err.println(ex.getMessage());\n}', 'Catch the specific parsing exception; do not catch Throwable for routine input errors.'),
 'concurrency':('ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();\ntry {\n    Future<Integer> result = executor.submit(() -> 42);\n    System.out.println(result.get());\n} finally {\n    executor.close();\n}', 'Virtual threads are available in Java 21; executor lifecycle still needs to be managed.'),
 'memory':('try (var reader = Files.newBufferedReader(Path.of("sample.txt"))) {\n    System.out.println(reader.readLine());\n}', 'Try-with-resources deterministically closes AutoCloseable resources; it is not a replacement for garbage collection.'),
 'types':('static <T> T first(List<T> values) {\n    if (values.isEmpty()) throw new IllegalArgumentException("empty");\n    return values.get(0);\n}', 'The type parameter preserves the element type at compile time; generic type arguments are erased at runtime in common cases.'),
 'modules':('import java.util.List;\n\nclass Main {\n    List<String> names = List.of("Ada", "Grace");\n}', 'A normal import makes a type name available; the Java Platform Module System adds module-level readability and exports.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'The SQL query belongs to the database layer; a JDBC application would send it through a PreparedStatement.'),
 'fundamentals':('String message = "Codivara";\nSystem.out.println(message.toUpperCase(Locale.ROOT));', 'String is immutable; Locale.ROOT avoids locale-sensitive case mapping for protocol-like text.')},
'c': {
 'tooling':('#include <stdio.h>\nint main(void) {\n    puts("Codivara");\n    return 0;\n}', 'Compile in a selected standard mode, for example -std=c17, and treat warnings as actionable.'),
 'control':('int quantity = 3;\nif (quantity > 0) {\n    printf("quantity=%d\\n", quantity);\n}', 'C uses block scope and explicit braces; format specifiers must match the promoted argument types.'),
 'functions':('int subtotal(const int *values, size_t count) {\n    int sum = 0;\n    for (size_t i = 0; i < count; ++i) sum += values[i];\n    return sum;\n}', 'An array parameter is adjusted to a pointer parameter; the element count must be passed separately.'),
 'collections':('int values[] = {12, 7, 5};\nsize_t count = sizeof values / sizeof values[0];\nfor (size_t i = 0; i < count; ++i) printf("%d\\n", values[i]);', 'The sizeof ratio works here because values is an array in this scope, not a pointer parameter.'),
 'objects':('struct Order { int item_count; double total; };\nstruct Order order = { .item_count = 2, .total = 25.0 };\nprintf("%.2f\\n", order.total);', 'C structures group fields; designated initializers are standardized in C99 and later.'),
 'errors':('FILE *file = fopen("sample.txt", "r");\nif (file == NULL) {\n    perror("sample.txt");\n    return 1;\n}\nfclose(file);', 'Check library return values and close successfully opened resources on every control-flow path.'),
 'concurrency':('/* Thread APIs are platform-specific, not part of ISO C. */\n/* Use a documented threading library and protect shared data. */', 'C does not define a portable standard thread API in the same way as C11 optional threads; verify implementation support.'),
 'memory':('#include <stdlib.h>\nint *value = malloc(sizeof *value);\nif (value != NULL) {\n    *value = 42;\n    free(value);\n}', 'Check allocation failure and free the allocation exactly once; do not use the pointer after free.'),
 'types':('enum Status { STATUS_OK, STATUS_INVALID };\nenum Status status = STATUS_OK;\nif (status == STATUS_OK) puts("ok");', 'An enum declares named integer constants; the implementation chooses the compatible integer type subject to the standard rules.'),
 'modules':('#include <stdio.h>\n#include "order.h"\n/* Declarations belong in headers; one definition belongs in a source file. */', 'C uses textual inclusion; include guards or pragma once prevent repeated header expansion, with pragma once being widely supported but not ISO C.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'This SQL statement is executed by a database client, not by the C compiler.'),
 'fundamentals':('int main(void) {\n    const char *message = "Codivara";\n    puts(message);\n    return 0;\n}', 'A string literal has static storage duration; the pointer should not be used to modify the literal.')},
'cpp': {
 'tooling':('#include <iostream>\nint main() {\n    std::cout << "Codivara\\n";\n}', 'Compile in a pinned language mode such as -std=c++20; compiler support for later standards varies.'),
 'control':('const int quantity = 3;\nif (quantity > 0) {\n    std::cout << quantity << "\\n";\n}', 'A const binding prevents mutation through that name; it does not imply deep immutability of referenced objects.'),
 'functions':('int subtotal(const std::vector<int>& values) {\n    return std::accumulate(values.begin(), values.end(), 0);\n}', 'The const reference avoids copying the vector; include <vector> and <numeric>.'),
 'collections':('std::vector<int> prices{12, 7, 5};\nint total = std::accumulate(prices.begin(), prices.end(), 0);', 'The initial accumulator value determines the accumulation type; choose it carefully to avoid narrowing or overflow.'),
 'objects':('struct Order {\n    explicit Order(double value) : total(value) {}\n    double total;\n};\nOrder order{25.0};', 'The constructor initializes total directly; RAII should be used when the type owns a resource.'),
 'errors':('try {\n    throw std::runtime_error("invalid order");\n} catch (const std::exception& error) {\n    std::cerr << error.what() << "\\n";\n}', 'Catch polymorphic exceptions by const reference to avoid slicing.'),
 'concurrency':('std::jthread worker([] {\n    std::cout << "worker\\n";\n});', 'std::jthread is available since C++20 and joins on destruction; shared data still needs synchronization.'),
 'memory':('auto order = std::make_unique<Order>(25.0);\nstd::cout << order->total << "\\n";', 'unique_ptr expresses exclusive ownership and releases the object automatically when the owner is destroyed.'),
 'types':('template <typename T>\nT twice(const T& value) { return value + value; }', 'Template instantiation requires the operation used by the function to be valid for the selected T.'),
 'modules':('// C++20 modules use export module declarations.\n// Keep module interface and implementation units consistent with compiler support.', 'Modules are not the same as header files; toolchain support and build-system integration remain relevant.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'This SQL query is sent by a database driver; it is not a C++ language statement.'),
 'fundamentals':('std::string message = "Codivara";\nstd::cout << message << "\\n";', 'std::string manages its character storage and is distinct from a null-terminated C string.')},
'csharp': {
 'tooling':('Console.WriteLine("Codivara");', 'Place this top-level statement in a .NET project; project SDK and target framework define the build context.'),
 'control':('int quantity = 3;\nif (quantity > 0)\n{\n    Console.WriteLine(quantity);\n}', 'Braces define the statement block; nullable and warning settings are controlled by project configuration.'),
 'functions':('static decimal Subtotal(IEnumerable<decimal> prices) => prices.Sum();', 'The method consumes an enumerable; deferred execution and repeated enumeration should be considered for arbitrary sources.'),
 'collections':('var prices = new List<decimal> { 12m, 7m, 5m };\nvar total = prices.Sum();\nConsole.WriteLine(total);', 'LINQ extension methods operate over IEnumerable<T>; decimal literals use the m suffix.'),
 'objects':('public sealed record Order(decimal Total);\nvar order = new Order(25m);\nConsole.WriteLine(order.Total);', 'A record provides value-oriented equality by default; a record class is still a reference type.'),
 'errors':('try\n{\n    var amount = decimal.Parse("12.50", CultureInfo.InvariantCulture);\n}\ncatch (FormatException error)\n{\n    Console.Error.WriteLine(error.Message);\n}', 'Use culture-aware parsing and catch the specific input error expected at this boundary.'),
 'concurrency':('static async Task<int> GetValueAsync()\n{\n    await Task.Yield();\n    return 42;\n}', 'async describes an asynchronous method state machine; Task.Yield does not guarantee a new dedicated thread.'),
 'memory':('using var stream = File.OpenRead("sample.txt");\nConsole.WriteLine(stream.Length);', 'using ensures Dispose is called at scope exit; disposal is deterministic while garbage collection is not.'),
 'types':('static T First<T>(IReadOnlyList<T> values) =>\n    values.Count == 0 ? throw new ArgumentException("empty") : values[0];', 'The generic type parameter preserves the element type; the empty input is handled explicitly.'),
 'modules':('using System;\nusing System.Collections.Generic;\n// Namespaces organize types; assemblies and projects define build/runtime boundaries.', 'A using directive imports names into scope; it does not load a package or create a namespace.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'Send SQL through parameterized database commands; do not concatenate untrusted values into command text.'),
 'fundamentals':('string message = "Codivara";\nConsole.WriteLine(message.ToUpperInvariant());', 'Strings are immutable; invariant casing is preferable for identifiers and machine-readable comparisons.')},
'typescript': {
 'tooling':('const projectName: string = "Codivara";\nconsole.log(projectName);', 'The compiler checks this annotation then emits JavaScript; configure target and module settings explicitly.'),
 'control':('const quantity: number = 3;\nif (quantity > 0) {\n  console.log(quantity);\n}', 'The condition narrows only when the compiler can prove the relevant type facts; runtime values are still JavaScript.'),
 'functions':('function subtotal(prices: readonly number[]): number {\n  return prices.reduce((sum, price) => sum + price, 0);\n}', 'readonly prevents mutation through this type view; it does not freeze the underlying JavaScript array.'),
 'collections':('const prices: number[] = [12, 7, 5];\nconst total = prices.reduce((sum, value) => sum + value, 0);', 'The annotation is erased at runtime; validate untrusted values before treating them as number[].'),
 'objects':('type Order = { readonly total: number };\nconst order: Order = { total: 25 };\nconsole.log(order.total);', 'readonly is a static restriction on this property access path, not a runtime immutability guarantee.'),
 'errors':('function parseAmount(value: unknown): number {\n  if (typeof value !== "string") throw new TypeError("expected string");\n  const amount = Number(value);\n  if (!Number.isFinite(amount)) throw new Error("invalid amount");\n  return amount;\n}', 'unknown requires narrowing before use; static typing does not validate JSON or network payloads automatically.'),
 'concurrency':('async function getValue(): Promise<number> {\n  await Promise.resolve();\n  return 42;\n}', 'The return type documents the Promise result; actual scheduling follows JavaScript runtime semantics.'),
 'memory':('const cache = new Map<string, { total: number }>();\ncache.set("order-1", { total: 25 });', 'Generic Map types improve compile-time checking but are erased from the emitted JavaScript.'),
 'types':('function first<T>(items: readonly T[]): T | undefined {\n  return items[0];\n}', 'The union explicitly models empty input; a generic parameter preserves the relationship with array elements.'),
 'modules':('export interface Order { total: number }\nexport const currency = "INR";', 'Type-only exports can be erased; runtime exports remain ordinary JavaScript module bindings.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'SQL remains database code; TypeScript should call it with a parameterized driver or query builder.'),
 'fundamentals':('const message = "Codivara";\nconsole.log(message.toUpperCase());', 'TypeScript string is a compile-time type; runtime values are JavaScript strings.')},
'php': {
 'tooling':('<?php\necho "Codivara", PHP_EOL;', 'Run with the PHP CLI; web SAPI behavior and configuration differ from CLI.'),
 'control':('<?php\n$quantity = 3;\nif ($quantity > 0) {\n    echo $quantity, PHP_EOL;\n}', 'PHP uses braces for blocks; variables use a dollar prefix.'),
 'functions':('<?php\nfunction subtotal(array $prices): float {\n    return array_sum($prices);\n}\necho subtotal([12.5, 7.5]), PHP_EOL;', 'The array parameter accepts a PHP array; the declared float return type permits PHP numeric return coercion under the type rules.'),
 'collections':('<?php\n$prices = [12.5, 7.5, 5.0];\n$positive = array_filter($prices, fn($price) => $price > 0);\necho array_sum($positive), PHP_EOL;', 'array_filter preserves keys; reindex with array_values only when a list shape is required.'),
 'objects':('<?php\nfinal class Order {\n    public function __construct(public float $total) {}\n}\n$order = new Order(25.0);\necho $order->total, PHP_EOL;', 'Constructor property promotion declares and initializes a property; verify the selected PHP release supports it.'),
 'errors':('<?php\ntry {\n    $amount = filter_var("12.50", FILTER_VALIDATE_FLOAT);\n    if ($amount === false) throw new InvalidArgumentException("invalid amount");\n} catch (InvalidArgumentException $error) {\n    echo $error->getMessage(), PHP_EOL;\n}', 'The strict false comparison distinguishes validation failure from a valid numeric zero.'),
 'concurrency':('<?php\n// Concurrency is runtime/extension-specific in PHP.\n// Keep request-level I/O, Fibers, and parallel extensions conceptually distinct.', 'Core PHP Fibers provide cooperative suspension; they do not create OS threads by themselves.'),
 'memory':('<?php\n$items = ["order-1" => ["total" => 25.0]];\necho $items["order-1"]["total"], PHP_EOL;', 'PHP arrays are ordered maps; copy-on-write and references have distinct behavior and should not be described as raw pointers.'),
 'types':('<?php\nfunction first(array $items): mixed {\n    if ($items === []) throw new InvalidArgumentException("empty");\n    return $items[0];\n}', 'The mixed return type is intentionally broad; a stronger generic-like contract requires static-analysis tooling.'),
 'modules':('<?php\nnamespace App\\Billing;\n\nfinal class Invoice {}', 'Namespaces prevent name collisions; Composer autoload configuration determines class-file lookup.'),
 'sql':('<?php\n$stmt = $pdo->prepare("SELECT total FROM orders WHERE id = :id");\n$stmt->execute(["id" => $orderId]);', 'Prepared statements bind values separately from SQL syntax; this assumes $pdo is a configured PDO connection.'),
 'fundamentals':('<?php\n$message = "Codivara";\necho strtoupper($message), PHP_EOL;', 'PHP variables are dynamically typed; function signatures can add runtime type checks and coercion rules.')},
'go': {
 'tooling':('package main\n\nimport "fmt"\n\nfunc main() { fmt.Println("Codivara") }', 'Go source is formatted with gofmt and built within a module or workspace context.'),
 'control':('quantity := 3\nif quantity > 0 {\n    fmt.Println(quantity)\n}', 'The short declaration is permitted inside a function; Go does not use parentheses around if conditions.'),
 'functions':('func subtotal(prices []int) int {\n    total := 0\n    for _, price := range prices { total += price }\n    return total\n}', 'The slice parameter can refer to shared backing storage; this function only reads its elements.'),
 'collections':('prices := []int{12, 7, 5}\ntotal := 0\nfor _, price := range prices { total += price }', 'A slice is a descriptor over an underlying array; append may allocate a new backing array.'),
 'objects':('type Order struct { Total int }\nfunc (o Order) IsFree() bool { return o.Total == 0 }', 'Methods are associated with a receiver type; a value receiver receives a copy of the struct value.'),
 'errors':('value, err := strconv.Atoi("12")\nif err != nil {\n    return err\n}\n_ = value', 'Errors are explicit return values; avoid panic for ordinary input or I/O failures.'),
 'concurrency':('ch := make(chan int)\ngo func() { ch <- 42 }()\nvalue := <-ch\nfmt.Println(value)', 'The channel send and receive synchronize; a real program must also design shutdown and cancellation.'),
 'memory':('value := new(int)\n*value = 42\nfmt.Println(*value)', 'The language manages memory; escape analysis determines allocation placement and should not be inferred from syntax alone.'),
 'types':('func First[T any](items []T) (T, bool) {\n    if len(items) == 0 { var zero T; return zero, false }\n    return items[0], true\n}', 'Go generics use type parameters and constraints; the boolean makes empty input explicit.'),
 'modules':('module example.com/codivara\n\ngo 1.23', 'This is go.mod metadata rather than Go source code; pin the go directive and toolchain used for verification.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'Use database/sql with placeholders supported by the selected driver; placeholder syntax varies among drivers.'),
 'fundamentals':('message := "Codivara"\nfmt.Println(strings.ToUpper(message))', 'A string is immutable bytes with UTF-8 convention; import strings for this operation.')},
'rust': {
 'tooling':('fn main() {\n    println!("Codivara");\n}', 'Cargo builds a crate using the edition in Cargo.toml; rustfmt and clippy complement compilation.'),
 'control':('let quantity = 3;\nif quantity > 0 {\n    println!("{quantity}");\n}', 'Bindings are immutable unless declared mut; an if expression can produce a value.'),
 'functions':('fn subtotal(prices: &[i32]) -> i32 {\n    prices.iter().sum()\n}', 'The slice borrow allows reading a sequence without taking ownership of its vector.'),
 'collections':('let prices = vec![12, 7, 5];\nlet total: i32 = prices.iter().sum();\nprintln!("{total}");', 'iter borrows elements; into_iter would consume the vector in this context.'),
 'objects':('struct Order { total: i32 }\nimpl Order { fn is_free(&self) -> bool { self.total == 0 } }', 'Rust structs do not have class inheritance; behavior is commonly shared through traits.'),
 'errors':('fn parse_amount(input: &str) -> Result<i32, std::num::ParseIntError> {\n    input.parse::<i32>()\n}', 'Result models success or failure; callers must handle or propagate the error.'),
 'concurrency':('use std::thread;\nlet handle = thread::spawn(|| 42);\nlet value = handle.join().expect("worker panicked");', 'JoinHandle::join waits for completion and returns a Result because the child thread may panic.'),
 'memory':('let name = String::from("Codivara");\nlet view: &str = &name;\nprintln!("{view}");', 'The borrowed string slice cannot outlive its owner; the borrow checker checks this relationship.'),
 'types':('fn first<T>(items: &[T]) -> Option<&T> {\n    items.first()\n}', 'The return reference is tied to the input slice lifetime through elision rules.'),
 'modules':('mod billing {\n    pub struct Invoice;\n}\nlet _invoice = billing::Invoice;', 'Items are private by default; pub exposes the type through the module path.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'SQL is executed by a database engine; a Rust application uses a driver and parameterized query API.'),
 'fundamentals':('let message = "Codivara";\nprintln!("{}", message);', 'A string literal is a string slice with static lifetime, not an owned String.')},
'kotlin': {
 'tooling':('fun main() {\n    println("Codivara")\n}', 'The Kotlin compiler target and runtime (JVM, JS or Native) must be specified for reproducible behavior.'),
 'control':('val quantity = 3\nif (quantity > 0) {\n    println(quantity)\n}', 'val prevents reassignment of the binding; referenced mutable objects can still change.'),
 'functions':('fun subtotal(prices: List<Int>): Int = prices.sum()', 'The return type is inferred in many contexts, but explicit types can make public APIs clearer.'),
 'collections':('val prices = listOf(12, 7, 5)\nval total = prices.filter { it > 0 }.sum()', 'listOf returns a read-only List interface; it does not guarantee deep immutability.'),
 'objects':('data class Order(val total: Int)\nval order = Order(25)\nprintln(order.total)', 'Data classes generate componentN, copy, equals and hashCode based on primary-constructor properties.'),
 'errors':('val raw = "12"\nval amount = raw.toIntOrNull() ?: error("invalid integer")', 'toIntOrNull returns null for invalid input; error throws an exception and should reflect a violated invariant.'),
 'concurrency':('suspend fun getValue(): Int {\n    yield()\n    return 42\n}', 'yield is from kotlinx.coroutines; coroutines require a coroutine runtime and are not a built-in thread primitive.'),
 'memory':('val names = mutableListOf("Ada")\nval view: List<String> = names\nnames.add("Grace")', 'Read-only collection interfaces do not make the underlying collection immutable; the view can reflect later changes.'),
 'types':('fun <T> first(items: List<T>): T? = items.firstOrNull()', 'The generic function preserves element type and models the empty list with a nullable result.'),
 'modules':('package com.codivara.billing\n\nclass Invoice(val total: Int)', 'Packages organize names; Gradle or another build system defines module dependencies and compilation.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'Use a database library with bound parameters; Kotlin string interpolation is not a safe SQL parameterization mechanism.'),
 'fundamentals':('val message: String = "Codivara"\nprintln(message.uppercase())', 'String is immutable; platform-specific case mapping can depend on locale or API details.')},
'swift': {
 'tooling':('import Foundation\nprint("Codivara")', 'Compile with a pinned Swift toolchain; importing Foundation is needed only for Foundation APIs.'),
 'control':('let quantity = 3\nif quantity > 0 {\n    print(quantity)\n}', 'let defines an immutable binding; Swift requires a value before a non-optional variable is used.'),
 'functions':('func subtotal(_ prices: [Int]) -> Int {\n    prices.reduce(0, +)\n}', 'The external parameter label is omitted at the call site by the underscore.'),
 'collections':('let prices = [12, 7, 5]\nlet total = prices.filter { $0 > 0 }.reduce(0, +)', 'filter and reduce return values; the original array is not mutated by these operations.'),
 'objects':('struct Order { let total: Int }\nlet order = Order(total: 25)\nprint(order.total)', 'Structures are value types; a class would provide reference identity and ARC-managed instance lifetime.'),
 'errors':('enum AmountError: Error { case invalid }\nfunc parse(_ text: String) throws -> Int {\n    guard let value = Int(text) else { throw AmountError.invalid }\n    return value\n}', 'throws marks a throwing function; callers use try and handle or propagate the error.'),
 'concurrency':('actor Counter {\n    private var value = 0\n    func increment() { value += 1 }\n}', 'Actor isolation protects mutable actor state; calls from outside the actor may require await.'),
 'memory':('final class OrderStore { var total = 25 }\nlet store = OrderStore()', 'Class instances are reference types managed by ARC; retain cycles can keep objects alive unexpectedly.'),
 'types':('func first<T>(_ items: [T]) -> T? { items.first }', 'A generic parameter preserves element type and Optional represents absence.'),
 'modules':('import Foundation\nlet url = URL(fileURLWithPath: "/tmp/codivara.txt")', 'Imports make module declarations available; Swift Package Manager and target settings define package boundaries.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'A Swift database client should bind values using the driver API instead of concatenating SQL strings.'),
 'fundamentals':('let message = "Codivara"\nprint(message.uppercased())', 'String is a value type with Unicode-aware collection semantics; indexing is not integer-offset based.')},
'ruby': {
 'tooling':('puts "Codivara"', 'Run with the Ruby interpreter or IRB; record the implementation and version used.'),
 'control':('quantity = 3\nif quantity.positive?\n  puts quantity\nend', 'Ruby treats values other than false and nil as truthy; zero is truthy.'),
 'functions':('def subtotal(prices)\n  prices.sum\nend\nputs subtotal([12, 7, 5])', 'Methods are defined on classes/modules; blocks passed to methods are a separate construct.'),
 'collections':('prices = [12, 7, 5]\npositive = prices.select { |price| price > 0 }\nputs positive.sum', 'select returns a new array; Enumerable methods use each as the common iteration protocol.'),
 'objects':('class Order\n  attr_reader :total\n  def initialize(total) = @total = total\nend\nputs Order.new(25).total', 'Instance variables belong to an object; attr_reader defines a reader method.'),
 'errors':('begin\n  amount = Integer("12")\nrescue ArgumentError => error\n  warn error.message\nend', 'Rescue expected exceptions specifically; ensure can be used for cleanup.'),
 'concurrency':('fiber = Fiber.new { Fiber.yield(:paused); :done }\nputs fiber.resume\nputs fiber.resume', 'Fibers provide cooperative suspension; they are not equivalent to OS threads.'),
 'memory':('order = { total: 25 }\nview = order\nview[:total] = 30\nputs order[:total]', 'Both variables refer to the same mutable Hash object; assignment copies the reference.'),
 'types':('def first(items)\n  items.first\nend\nputs first([10, 20])', 'Ruby does not enforce a static generic type parameter; runtime contracts and optional static tooling are separate.'),
 'modules':('module Billing\n  class Invoice; end\nend\nBilling::Invoice.new', 'Modules define constants and namespace nesting; require/load handle file loading.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'Use a database adapter’s parameter binding for values; SQL is interpreted by the database engine.'),
 'fundamentals':('message = "Codivara"\nputs message.upcase', 'Strings are mutable in Ruby unless frozen; this call returns an uppercase string.')},
'dart': {
 'tooling':('void main() {\n  print("Codivara");\n}', 'Run with a pinned Dart SDK; Flutter APIs are not part of the Dart language itself.'),
 'control':('final quantity = 3;\nif (quantity > 0) {\n  print(quantity);\n}', 'final prevents rebinding after initialization; const has compile-time constant semantics.'),
 'functions':('int subtotal(List<int> prices) => prices.fold(0, (sum, price) => sum + price);', 'The function uses fold to reduce a list to one result and has an explicit return type.'),
 'collections':('final prices = <int>[12, 7, 5];\nfinal total = prices.where((price) => price > 0).fold(0, (a, b) => a + b);', 'where returns an Iterable view; fold evaluates a reduction over its elements.'),
 'objects':('class Order {\n  Order(this.total);\n  final int total;\n}\nfinal order = Order(25);', 'Dart classes use constructors and fields; final on a field prevents reassignment after initialization.'),
 'errors':('int parseAmount(String text) {\n  final value = int.tryParse(text);\n  if (value == null) throw FormatException("invalid integer");\n  return value;\n}', 'tryParse models conversion failure with null; throwing is a separate control-flow choice.'),
 'concurrency':('Future<int> getValue() async {\n  await Future<void>.delayed(Duration.zero);\n  return 42;\n}', 'Future models one eventual value; async/await does not create an isolate automatically.'),
 'memory':('final values = <String>["Ada"];\nfinal view = values;\nview.add("Grace");', 'Both variables refer to the same growable list; final does not make the list immutable.'),
 'types':('T first<T>(List<T> values) => values.first;', 'The generic function preserves the element type; it throws if the list is empty, which the caller must prevent or handle.'),
 'modules':('import "dart:math" as math;\nvoid main() => print(math.sqrt(9));', 'Dart imports libraries by URI; pubspec.yaml and pub determine package dependencies.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'A Dart database package should bind parameters using its driver API instead of concatenating values.'),
 'fundamentals':('final message = "Codivara";\nprint(message.toUpperCase());', 'Dart strings are immutable; null safety changes how nullable values are represented and checked.')},
'sql': {
 'tooling':('SELECT VERSION() AS mysql_version;', 'This is a MySQL-specific diagnostic query; other SQL engines expose version information differently.'),
 'control':('SELECT order_id, total\nFROM orders\nWHERE total > 0\nORDER BY total DESC;', 'The query filters rows in WHERE; the final ordering is only guaranteed because ORDER BY is present.'),
 'functions':('SELECT customer_id, SUM(total) AS lifetime_value\nFROM orders\nGROUP BY customer_id;', 'SUM is an aggregate over each group; NULL input values are ignored by the aggregate.'),
 'collections':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id;', 'SQL relations are queried as sets/bags of rows; result order is unspecified without ORDER BY.'),
 'objects':('CREATE TABLE orders (\n  order_id BIGINT PRIMARY KEY,\n  customer_id BIGINT NOT NULL,\n  total DECIMAL(12,2) NOT NULL\n);', 'This DDL is portable in intent but exact types, identity syntax and constraints vary by SQL dialect.'),
 'errors':('SELECT customer_id\nFROM orders\nWHERE shipped_at IS NULL;', 'NULL is checked with IS NULL; equality comparison to NULL evaluates to UNKNOWN, not TRUE.'),
 'concurrency':('START TRANSACTION;\nUPDATE accounts SET balance = balance - 10 WHERE account_id = 1;\nCOMMIT;', 'The example is a MySQL transaction outline; correctness requires checking affected rows and handling errors with rollback.'),
 'memory':('CREATE INDEX idx_orders_customer ON orders(customer_id);\nEXPLAIN SELECT * FROM orders WHERE customer_id = 10;', 'An index stores an access structure with write and storage costs; EXPLAIN is engine-specific.'),
 'types':('CREATE TABLE invoice_lines (\n  quantity INT NOT NULL,\n  unit_price DECIMAL(12,2) NOT NULL,\n  CHECK (quantity >= 0)\n);', 'Use exact decimal types for monetary quantities; constraint support and enforcement can differ by engine/version.'),
 'modules':('CREATE VIEW customer_order_totals AS\nSELECT customer_id, SUM(total) AS total\nFROM orders\nGROUP BY customer_id;', 'A view stores a query definition in MySQL; procedures and triggers have vendor-specific procedural syntax.'),
 'sql':('SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nORDER BY order_count DESC;', 'This is a MySQL 8.4 SQL dialect example; vendor extensions must be labelled.'),
 'fundamentals':('SELECT "Codivara" AS platform_name;', 'String literal quoting varies by dialect and SQL mode; this example uses MySQL default string quoting.')}
}

# Explicit topic-category prose to avoid generic filler and to give each article a useful angle.
CATEGORY_GUIDE = {
 'tooling':'Follow the full path from source or project metadata to the artifact that actually runs. Separate language rules from compiler, linker, interpreter, build-tool, package-manager and host-runtime behavior. Reproducibility depends on recording versions and flags.',
 'control':'Trace each expression’s type, evaluation order, branch condition and resulting state. Pay attention to short-circuit behavior, conversions, scope and whether the construct returns a value. Avoid relying on side effects whose order is not guaranteed.',
 'functions':'Treat a function as a contract: identify inputs, output, effects, captured state, error path and lifetime of any returned reference or closure. Explain parameter passing precisely; do not assume that syntax borrowed from another language has the same semantics.',
 'collections':'Choose a collection based on ordering, uniqueness, lookup complexity, mutability and ownership. Distinguish a view/iterator from a materialized copy, and document whether mutations can affect shared backing storage.',
 'objects':'Separate identity, state, representation and behavior. Explain dispatch and composition before inheritance, and identify constructor/destructor or initialization rules that affect invariants and resource lifetime.',
 'errors':'Map the failure mechanism to the language: exception, tagged result, error value, optional value, status code or database condition. Show which failures are recoverable and ensure cleanup and context are preserved.',
 'concurrency':'Distinguish concurrency from parallel execution. Identify the scheduler/runtime, shared-state model, synchronization guarantees, cancellation path and resource lifecycle; an async keyword alone does not guarantee a new thread.',
 'memory':'Track ownership, allocation, lifetime, aliasing, bounds and cleanup. Distinguish language guarantees from implementation strategies, and avoid claiming deterministic garbage collection or assuming a raw pointer is safe.',
 'types':'Explain what the compiler/type checker guarantees and what remains a runtime obligation. Include inference, variance, generic constraints, conversions and boundary validation where relevant.',
 'modules':'Separate source-level namespaces, compilation units, package managers and runtime loading. Explain visibility, dependency resolution, initialization side effects and reproducible version constraints.',
 'sql':'State the database dialect and version. Explain rows, NULL semantics, transaction behavior and query planning as engine-sensitive where appropriate; never imply that an example is portable SQL if it uses a vendor extension.',
 'fundamentals':'Build a precise mental model, then connect syntax to observable behavior. State the assumptions and language/runtime version so learners can reproduce the example.'
}

# Topic CSV extracted from the existing V6 curriculum seed; this script validates that all 180 are present.
def extract_topics():
    sql = (MIGRATIONS / 'V6__seed_codivara_language_curricula.sql').read_text(encoding='utf-8')
    pattern = re.compile(r"INSERT INTO language_topics\(language_id,title,slug,description,learning_level,sort_order,status\).*?SELECT id,'((?:[^']|'')*)','((?:[^']|'')*)','((?:[^']|'')*)','([^']*)',(\d+),'([^']*)' FROM languages WHERE slug='([^']*)'", re.S)
    result=[]
    for m in pattern.finditer(sql):
        title, slug, desc, level, order, status, lang = m.groups()
        result.append({'language':lang,'title':title.replace("''","'"),'slug':slug,'level':level,'sort':int(order)})
    if len(result) != 180:
        raise SystemExit(f'Expected 180 curriculum topics, found {len(result)}')
    return result


# The V5 schema stores language_version in VARCHAR(80); fail before any
# curriculum generator can emit an over-width label into a Flyway migration.
for _language_slug, _language_config in LANG.items():
    _version_label = _language_config['source_version']
    if len(_version_label) > 80:
        raise ValueError(
            f"LANG[{_language_slug!r}].source_version is {len(_version_label)} chars; "
            "language_version is limited to 80 characters by V5"
        )

def q(s):
    if s is None: return 'NULL'
    return "'" + str(s).replace('\\','\\\\').replace("'","''").replace('\x00','') + "'"

def slugify(s):
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')

def build_pack(topics):
    records=[]
    for t in topics:
        L=LANG[t['language']]; cat=category(t['title'],t['language'])
        code, code_note = EXAMPLES[t['language']].get(cat, EXAMPLES[t['language']]['fundamentals'])
        source=L['source']; source_title=L['source_title']; version=L['source_version']; tool=L['tool']
        # Reference record: original explanatory draft, with an explicit source-review boundary.
        reference_title=f"{t['title']} — {L['name']} reference"
        ref_slug=f"{t['slug']}-reference"
        ref_summary=f"A language-specific reference draft for {t['title']} in {L['name']}. It explains core semantics, practical use and important boundaries; review against the linked primary source before publication."
        ref_md=(f"# {t['title']} in {L['name']}\n\n"
        f"## Core idea\n{L['notes'][t['sort']-1]}\n\n"
        f"## How to reason about it\n{CATEGORY_GUIDE[cat]}\n\n"
        f"## Example\n```{t['language']}\n{code}\n```\n\n"
        f"{code_note}\n\n"
        f"## Correctness boundaries\n{L['source_version']}. Confirm the exact normative section, implementation version, compiler flags and host environment before turning this draft into a published lesson. The example is illustrative and has not been represented as executed.\n\n"
        f"## Common mistakes to avoid\n- Applying another language's rules by analogy.\n- Ignoring the selected compiler/runtime or dialect version.\n- Treating a demonstration snippet as a complete production design.\n- Assuming an output or performance result without running the stated toolchain.\n\n"
        f"## Good practice\nUse the smallest explicit example that isolates the rule, validate boundary cases, and cite the precise official section that supports each normative statement. Record compiler/runtime details with any verification evidence.\n\n"
        f"## Source review\nPrimary source: [{source_title}]({source}). Exact chapter/clause and revision must be recorded during editorial review.\n")
        ref_explanation=(f"The key idea is language-specific: {L['notes'][t['sort']-1]} The example is intended to isolate the topic family ({cat}); reviewers must confirm it is representative of this exact topic, compile/run it with the pinned {tool}, and add expected output only after execution.")
        common=(f"Do not assume that {L['name']} behaves like a neighboring language. {CATEGORY_GUIDE[cat]} Also check empty inputs, boundary values, failure paths and implementation/version constraints where they apply.")
        best=(f"Pin the {tool} version and project settings; keep the example minimal; make ownership, side effects and error behavior explicit; add tests for normal, boundary and failure inputs; and document any host-specific behavior.")
        records.append({'type':'REFERENCE','lang':t['language'],'topic':t['slug'],'title':reference_title,'slug':ref_slug,'summary':ref_summary,'markdown':ref_md,'code_language':L['name'],'version':version,'code':code,'expected':None,'explanation':ref_explanation,'common':common,'best':best,'difficulty':t['level'],'source':source,'source_title':source_title,'source_version':version,'source_section':t['title'],'code_hash':hashlib.sha256(code.encode()).hexdigest()})

        tut_title=f"{t['title']} — practical {L['name']} lab"
        tut_slug=f"{t['slug']}-practical-lab"
        tut_summary=f"A guided lab for applying {t['title']} in {L['name']}, with a focused example and reviewable extension tasks."
        tut_md=(f"# Practical lab: {t['title']}\n\n"
        f"## Goal\nApply the central idea of {t['title']} using a small, isolated {L['name']} example.\n\n"
        f"## Before you start\nUse {version}. Record the exact {tool} patch version and build flags in the verification record. Read the reference article first.\n\n"
        f"## Starter implementation\n```{t['language']}\n{code}\n```\n\n"
        f"## Walkthrough\n1. Identify the syntax and the values involved.\n2. Trace the operation in evaluation order.\n3. State the resulting state or return value.\n4. Change one input at a time and observe the effect.\n5. Add a boundary case and a failure case.\n\n"
        f"## Extend the lab\n- Add validation for an invalid or empty input.\n- Add a test for the boundary condition that matters most to this topic.\n- Refactor the example while preserving observable behavior.\n- Explain the trade-off introduced by the refactor.\n\n"
        f"## Verification checklist\n- [ ] Compile/run with the pinned {tool}.\n- [ ] Capture stdout, stderr and exit code.\n- [ ] Compare observed output with the reviewed expected output.\n- [ ] Record code and output hashes.\n- [ ] Review the exact official source section.\n\n"
        f"## Source\n[{source_title}]({source}) — review the section on {t['title']}.\n")
        walkthrough=(f"Start by reading the example as a small experiment. Identify its inputs and assumptions, then trace the {cat} behavior. Run it with the declared toolchain, capture the actual output rather than inferring it, and extend it with one normal, one boundary and one invalid case. The code is a draft until that evidence is attached.")
        exercise=(f"Build a small {L['name']} exercise that uses {t['title']} to solve a realistic task. Include at least three test cases: a normal case, a boundary case and an invalid or failure case. Document expected behavior, verify it with {tool}, and explain why the design fits the language's semantics.")
        records.append({'type':'TUTORIAL','lang':t['language'],'topic':t['slug'],'title':tut_title,'slug':tut_slug,'summary':tut_summary,'markdown':tut_md,'code_language':L['name'],'version':version,'code':code,'expected':None,'walkthrough':walkthrough,'exercise':exercise,'difficulty':t['level'],'source':source,'source_title':source_title,'source_version':version,'source_section':t['title'],'code_hash':hashlib.sha256(code.encode()).hexdigest()})

        q_title=f"Explain {t['title']} in {L['name']}"
        q_slug=f"{t['slug']}-interview"
        question=(f"Explain {t['title']} in {L['name']}. Describe the language-specific rules, when you would use the feature, one important edge case, and how you would verify your understanding with a small example.")
        short=(f"A strong answer defines {t['title']} precisely in {L['name']}, explains the relevant semantics, and distinguishes language guarantees from runtime, compiler, library or host-environment behavior.")
        detailed=(f"Start with this language-specific point: {L['notes'][t['sort']-1]} Then connect it to the general reasoning pattern: {CATEGORY_GUIDE[cat]} A good interview answer should name the assumptions and version, show a small example, identify a failure or boundary case, and explain the trade-off. Do not claim a particular output, complexity or runtime behavior unless it follows from the language rules or has been measured in the stated environment.\n\nFor a complete answer, cite [{source_title}]({source}) and identify the exact section used. The example in the companion reference is illustrative and remains unverified until an execution record is reviewed.")
        follow=(f"1. What changes across versions or implementations?\n2. What edge case would you test first?\n3. How does this feature interact with {('type conversions and evaluation order' if cat=='control' else 'error handling and resource lifetime' if cat in ('errors','memory') else 'API design and maintainability')}?\n4. What is the most common misconception about this topic?\n5. How would you demonstrate the behavior in a minimal reproducible example?")
        intent=(f"Assesses whether the candidate can explain {t['title']} precisely, reason about an edge case, and separate guaranteed language semantics from toolchain- or platform-specific behavior.")
        records.append({'type':'INTERVIEW','lang':t['language'],'topic':t['slug'],'title':q_title,'slug':q_slug,'question':question,'short':short,'detailed':detailed,'difficulty':t['level'],'experience':'FRESHER' if t['level']=='BEGINNER' else ('INTERMEDIATE' if t['level'] in ('INTERMEDIATE','ADVANCED') else 'EXPERIENCED'),'follow':follow,'intent':intent,'source':source,'source_title':source_title,'source_version':version,'source_section':t['title']})
    return records


def generate_migrations(records):
    v7 = """-- Source traceability and code-verification evidence for Codivara learning content.\n-- Additive only; existing records and migrations are preserved.\nALTER TABLE learning_content_sources\n  ADD COLUMN source_section_hint VARCHAR(500) NULL,\n  ADD COLUMN source_version VARCHAR(160) NULL,\n  ADD COLUMN licence_notes TEXT NULL;\n\nCREATE TABLE learning_code_verifications (\n  id BIGINT NOT NULL AUTO_INCREMENT,\n  content_type VARCHAR(30) NOT NULL,\n  content_id BIGINT NOT NULL,\n  code_sha256 CHAR(64) NOT NULL,\n  expected_output_sha256 CHAR(64) NULL,\n  observed_output_sha256 CHAR(64) NOT NULL,\n  toolchain_name VARCHAR(160) NOT NULL,\n  toolchain_version VARCHAR(160) NOT NULL,\n  execution_command VARCHAR(1000) NOT NULL,\n  standard_output LONGTEXT NULL,\n  standard_error LONGTEXT NULL,\n  exit_code INT NULL,\n  execution_status VARCHAR(20) NOT NULL,\n  environment_label VARCHAR(240) NULL,\n  executed_at DATETIME(6) NOT NULL,\n  reviewer_label VARCHAR(120) NULL,\n  reviewer_notes TEXT NULL,\n  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),\n  PRIMARY KEY (id),\n  KEY idx_code_verification_content (content_type, content_id, executed_at),\n  KEY idx_code_verification_hash (code_sha256)\n) ENGINE=InnoDB;\n\nALTER TABLE language_reference_articles ADD COLUMN code_sha256 CHAR(64) NULL;\nALTER TABLE tutorials ADD COLUMN code_sha256 CHAR(64) NULL;
ALTER TABLE interview_questions ADD COLUMN code_sha256 CHAR(64) NULL;\nALTER TABLE language_reference_articles ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;\nALTER TABLE tutorials ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;\nALTER TABLE interview_questions ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;\n"""
    (MIGRATIONS/'V7__learning_source_traceability_and_code_verification.sql').write_text(v7,encoding='utf-8')
    lines=["-- Codivara: complete first-pass draft coverage for all 180 language topics.","-- 540 records (180 reference + 180 tutorial + 180 interview) are intentionally DRAFT.","-- Nothing is published and no output is claimed as verified. Exact source clauses and toolchain evidence are required before review/publishing.","SET NAMES utf8mb4;",""]
    for r in records:
        lang=r['lang']; topic=r['topic']; typ=r['type']
        if typ=='REFERENCE':
            lines += [f"INSERT INTO language_reference_articles(language_id,topic_id,title,slug,summary,content_markdown,code_language,language_version,code_example,expected_output,explanation,common_mistakes,best_practices,official_source_url,review_status,code_verification_status,status,code_sha256)",
                      f"SELECT l.id,t.id,{q(r['title'])},{q(r['slug'])},{q(r['summary'])},{q(r['markdown'])},{q(r['code_language'])},{q(DB_LANGUAGE_VERSIONS[lang])},{q(r['code'])},NULL,{q(r['explanation'])},{q(r['common'])},{q(r['best'])},{q(r['source'])},'DRAFT','PENDING','DRAFT',{q(r['code_hash'])}",
                      f"FROM languages l JOIN language_topics t ON t.language_id=l.id WHERE l.slug={q(lang)} AND t.slug={q(topic)} AND NOT EXISTS (SELECT 1 FROM language_reference_articles x WHERE x.language_id=l.id AND x.slug={q(r['slug'])});"]
            source_type='REFERENCE'; source_id=f"(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(r['slug'])})"
        elif typ=='TUTORIAL':
            lines += [f"INSERT INTO tutorials(language_id,topic_id,title,slug,summary,difficulty,estimated_minutes,prerequisites,content_markdown,code_language,language_version,code_example,expected_output,walkthrough,project_exercise,official_source_url,review_status,code_verification_status,status,code_sha256)",
                      f"SELECT l.id,t.id,{q(r['title'])},{q(r['slug'])},{q(r['summary'])},{q(r['difficulty'])},30,{q('Read the companion Programming Language Reference for this topic.')},{q(r['markdown'])},{q(r['code_language'])},{q(DB_LANGUAGE_VERSIONS[lang])},{q(r['code'])},NULL,{q(r['walkthrough'])},{q(r['exercise'])},{q(r['source'])},'DRAFT','PENDING','DRAFT',{q(r['code_hash'])}",
                      f"FROM languages l JOIN language_topics t ON t.language_id=l.id WHERE l.slug={q(lang)} AND t.slug={q(topic)} AND NOT EXISTS (SELECT 1 FROM tutorials x WHERE x.language_id=l.id AND x.slug={q(r['slug'])});"]
            source_type='TUTORIAL'; source_id=f"(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(r['slug'])})"
        else:
            lines += [f"INSERT INTO interview_questions(language_id,topic_id,title,slug,question_text,short_answer,detailed_answer,difficulty,experience_level,code_language,language_version,code_example,expected_output,follow_up_questions,interviewer_intent,official_source_url,review_status,code_verification_status,status)",
                      f"SELECT l.id,t.id,{q(r['title'])},{q(r['slug'])},{q(r['question'])},{q(r['short'])},{q(r['detailed'])},{q(r['difficulty'])},{q(r['experience'])},{q(LANG[lang]['name'])},{q(DB_LANGUAGE_VERSIONS[lang])},NULL,NULL,{q(r['follow'])},{q(r['intent'])},{q(r['source'])},'DRAFT','NOT_APPLICABLE','DRAFT'",
                      f"FROM languages l JOIN language_topics t ON t.language_id=l.id WHERE l.slug={q(lang)} AND t.slug={q(topic)} AND NOT EXISTS (SELECT 1 FROM interview_questions x WHERE x.language_id=l.id AND x.slug={q(r['slug'])});"]
            source_type='INTERVIEW'; source_id=f"(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(r['slug'])})"
        # Add exact source traceability metadata after the content row exists.
        lines += [f"INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,source_section_hint,source_version,licence_notes)",
                  f"SELECT {q(source_type)},{source_id},{q(r['source_title'])},{q(r['source'])},{q(SOURCE_KINDS[lang])},{q(r['source_section'])},{q(r['source_version'])},'Original Codivara explanation; do not reproduce source text. Confirm source licence/terms and exact section before publication.'",
                  f"WHERE {source_id} IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources s WHERE s.content_type={q(source_type)} AND s.content_id={source_id} AND s.source_url={q(r['source'])});", ""]
        if lang in SUPPLEMENTAL_SOURCES:
            extra = SUPPLEMENTAL_SOURCES[lang]
            lines += [f"INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,source_section_hint,source_version,licence_notes)",
                      f"SELECT {q(source_type)},{source_id},{q(extra['title'])},{q(extra['url'])},{q(extra['kind'])},{q(r['source_section'])},{q(r['source_version'])},{q(extra['notes'])}",
                      f"WHERE {source_id} IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources s WHERE s.content_type={q(source_type)} AND s.content_id={source_id} AND s.source_url={q(extra['url'])});", ""]
    # Link the independent domains: Reference -> Tutorial -> Interview.
    for t in extract_topics():
        lang, topic=t['language'],t['slug']
        rid=f"(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(topic+'-reference')})"
        tid=f"(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(topic+'-practical-lab')})"
        iid=f"(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(topic+'-interview')})"
        lines += [f"INSERT INTO learning_content_links(source_type,source_id,target_type,target_id,relationship) SELECT 'REFERENCE',{rid},'TUTORIAL',{tid},'PRACTICAL_COMPANION' WHERE {rid} IS NOT NULL AND {tid} IS NOT NULL ON DUPLICATE KEY UPDATE relationship=VALUES(relationship);",
                  f"INSERT INTO learning_content_links(source_type,source_id,target_type,target_id,relationship) SELECT 'TUTORIAL',{tid},'INTERVIEW_QUESTION',{iid},'INTERVIEW_FOLLOW_UP' WHERE {tid} IS NOT NULL AND {iid} IS NOT NULL ON DUPLICATE KEY UPDATE relationship=VALUES(relationship);",""]
    (MIGRATIONS/'V8__seed_codivara_all_language_content_drafts.sql').write_text('\n'.join(lines),encoding='utf-8')
    return records


def write_content_files(records):
    # Human-readable source bundle: one file per content type/topic.
    for r in records:
        lang=r['lang']; folder=CONTENT_ROOT/lang/r['topic']; folder.mkdir(parents=True,exist_ok=True)
        common=f"\n\n---\nStatus: DRAFT\nLanguage: {LANG[lang]['name']}\nVersion baseline: {r.get('version',r.get('source_version'))}\nPrimary source: {r['source']}\nTopic section to verify: {r['source_section']}\nCode verification: {'PENDING' if r['type']!='INTERVIEW' else 'Not applicable'}\n"
        if r['type']=='REFERENCE':
            body=r['markdown']+f"\n\n### Example explanation\n{r['explanation']}\n\n### Common mistakes\n{r['common']}\n\n### Best practices\n{r['best']}"
            name='reference.md'
        elif r['type']=='TUTORIAL':
            body=r['markdown']+f"\n\n## Walkthrough\n{r['walkthrough']}\n\n## Project exercise\n{r['exercise']}"
            name='tutorial.md'
        else:
            body=f"# {r['title']}\n\n## Interview question\n{r['question']}\n\n## Short answer\n{r['short']}\n\n## Detailed answer\n{r['detailed']}\n\n## Follow-up questions\n{r['follow']}\n\n## Interviewer intent\n{r['intent']}"
            name='interview.md'
        (folder/name).write_text(body+common,encoding='utf-8')


def main():
    topics=extract_topics()
    records=build_pack(topics)
    generate_migrations(records)
    write_content_files(records)
    summary={
      'language_count':len(LANG),'topic_count':len(topics),'reference_drafts':sum(r['type']=='REFERENCE' for r in records),
      'tutorial_drafts':sum(r['type']=='TUTORIAL' for r in records),'interview_drafts':sum(r['type']=='INTERVIEW' for r in records),
      'content_records':len(records),'source_records':len(records)+sum(r['lang'] in SUPPLEMENTAL_SOURCES for r in records),
      'content_relationships':2*len(topics),'all_records_status':'DRAFT','source_review_status':'PENDING_EXACT_SECTION_REVIEW',
      'editorial_review_status':'DRAFT','code_examples_status':'PENDING_VERIFICATION',
      'expected_outputs':'Not populated unless execution evidence is reviewed',
      'source_policy':'Official documentation and standards portals are recorded per language; exact section review is required before approval.',
      'generated_on':'2026-11-14'
    }
    (ROOT/'content/library-manifest.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()
