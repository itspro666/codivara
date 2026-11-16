#!/usr/bin/env python3
"""Author a C# 14 / .NET 10 DRAFT track increment for Codivara Session 1.

The script intentionally preserves all content slugs and database relationships.
It writes only C# Markdown draft records, source-catalogue metadata, a source map,
an UPDATE-only Flyway migration and a dedicated validator. It never reads any
.env file and never promotes a record to PUBLISHED or VERIFIED.
"""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANG = "csharp"
LANGUAGE = "C#"
VERSION = "C# 14 / .NET 10; pin SDK, target framework and LangVersion independently"
BASE_SOURCE = "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/"
ACCESS_DATE = "2026-11-15"

# Exact Microsoft Learn pages were opened for this increment. Section titles
# below identify the page/section; independent editorial approval remains open.
TOPICS = {
"compilation-project-model-and-net-runtime": {
 "refs": [
  ("General structure of a C# program", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure", "General structure of a C# program; top-level statements and application entry point"),
  ("C# compiler options for language feature rules", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language", "LangVersion and language-feature compiler options"),
 ],
 "concept": "A C# project is more than a source file: the SDK evaluates project properties and items, Roslyn compiles source into assemblies containing IL and metadata, and a compatible .NET runtime executes the program. The SDK version, target framework (TFM), language version and runtime are related but distinct inputs. A build that succeeds on one workstation may rely on an implicit SDK selection, package cache or environment variable that is absent in CI.",
 "example": "// Run inside a .NET 10 console project.\nConsole.WriteLine($\"Runtime: {Environment.Version}\");\nConsole.WriteLine($\"Base directory: {AppContext.BaseDirectory}\");",
 "why": "The program reports a runtime version and the application base directory. Those values describe the process that actually started; they do not prove which SDK compiled the assembly. Capture `dotnet --info`, the TFM, `LangVersion`, restore inputs and publish command separately.",
 "boundary": "The target framework selects reference assemblies and runtime compatibility; LangVersion selects accepted language syntax. Pinning only one does not pin the other. `dotnet --version` is evaluated from the current working directory and SDK selection files can affect the result.",
 "mistakes": ["Treating the .NET SDK, target framework, C# language version and runtime as one version number.", "Assuming an SDK installed locally will be selected identically by CI.", "Confusing a successful `dotnet build` with a reproducible, trimmed, self-contained or framework-dependent publish."],
 "goal": "Create a minimal .NET console project and identify each versioned part of its build and execution contract.",
 "prereq": "A terminal, a .NET SDK and basic familiarity with source files and command-line tools.",
 "steps": ["Run `dotnet --info` and record installed SDKs and runtimes.", "Create a console project and inspect its target framework and package references.", "Set or inspect `LangVersion` explicitly; do not use `latest` for a reproducible teaching sample.", "Build from a clean checkout with restored dependencies and record the exact command.", "Run the resulting assembly and compare runtime information with the build metadata."],
 "exercise": "Add a CI job that builds the same project from a clean checkout with an SDK pinned by `global.json`. Record the TFM and compiler language version in the build artifact metadata; make the job fail if an unexpected SDK is selected.",
 "question": "Why is pinning only the .NET runtime insufficient to make a C# build reproducible?",
 "short": "The SDK and Roslyn compiler perform restore/build and determine available language features; the TFM determines reference assemblies and runtime compatibility; the installed runtime executes the output. Each must be specified and verified for the intended deployment.",
 "detailed": "A reproducible build records the SDK selection, compiler language version, target framework, package graph, build configuration and publish mode. `global.json` can constrain SDK selection, while `TargetFramework` and `LangVersion` control different compatibility surfaces. The runtime version observed by a program is execution evidence, not proof of the compiler used. CI should use a clean checkout, deterministic dependency restore and the same pinned build command as release packaging.",
 "follow": ["What does `global.json` pin and what does it not pin?", "Why can `LangVersion` differ from the target framework default?", "How do framework-dependent and self-contained deployment differ?", "Which build metadata should be retained for incident reproduction?"],
},
"types-variables-conversions-and-operators": {
 "refs": [
  ("The C# type system", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types", "Value types and reference types; type categories and assignment semantics"),
  ("Built-in types", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types", "Built-in value types and reference types"),
  ("C# operators and expressions", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators", "Arithmetic, comparison, Boolean, equality and conversion-related operators"),
 ],
 "concept": "C# variables are statically typed. Value-type assignment copies the value; reference-type assignment copies a reference, so two variables can refer to the same object. Numeric conversions may be implicit or explicit, and checked contexts can detect integral overflow where the selected operation is checked. `decimal` is generally appropriate for decimal financial quantities, while `double` is suited to binary floating-point calculations; neither choice removes the need to define rounding rules.",
 "example": "int units = 3;\ndecimal unitPrice = 12.50m;\ndecimal subtotal = units * unitPrice;\nint whole = checked((int)subtotal);\nConsole.WriteLine($\"{subtotal:0.00} / {whole}\");",
 "why": "The example keeps the monetary calculation in `decimal`, then makes a narrowing conversion explicit. The checked conversion throws if the value is outside the target integral range or cannot be represented as an integral value under the conversion rules.",
 "boundary": "A checked context detects overflow for the integral operations/conversions it covers; it does not reject an in-range fractional decimal conversion, which truncates toward zero. It also does not make floating-point arithmetic exact. A numeric representation is not a business rounding policy.",
 "mistakes": ["Assuming all assignments copy objects rather than distinguish values from references.", "Assuming a cast is a validation rule or preserves precision.", "Using binary floating point for currency without an explicit rounding and scale policy."],
 "goal": "Trace C# value and reference assignment and make numeric conversions explicit and testable.",
 "prereq": "Basic variables, literals, arithmetic and conditional expressions.",
 "steps": ["Declare one value type and one reference type, then assign each to a second variable.", "Mutate the second variable and observe which original variable sees the change.", "Compute a decimal amount and convert it to an integer inside a checked context.", "Test an in-range whole value, a fractional value (and observe truncation), and an out-of-range value (and observe checked overflow).", "Explain which behavior is a type-system rule and which is an application rounding decision."],
 "exercise": "Implement a quantity-and-price calculation with explicit currency scale, a checked quantity conversion and tests for zero, maximum supported quantity and overflow. Reject values outside the domain before persisting them.",
 "question": "What is the difference between copying a value type and copying a reference-type variable in C#?",
 "short": "A value-type assignment copies the value. A reference-type assignment copies the reference, so both variables may refer to the same object. This distinction affects observable mutation, not simply where a variable is stored.",
 "detailed": "For a value type such as `int` or a user-defined struct, assignment produces an independent value copy. For a class instance, assignment copies the object reference; both variables can then observe mutations to the same instance. Numeric conversions are separately governed by conversion rules and may narrow or lose information. A robust answer identifies the actual declared type, uses explicit conversions where intent is important, and tests boundary behavior rather than assuming a cast validates data.",
 "follow": ["Does a reference-type local variable contain the object itself?", "When can boxing occur?", "What does a checked context cover?", "Why is decimal often selected for currency values?"],
},
"control-flow-methods-and-parameters": {
 "refs": [
  ("Methods (C# Programming Guide)", "https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods", "Method declarations, invocation, parameters and return values"),
  ("Selection statements", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements", "if, if-else and switch statements"),
  ("Iteration statements", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements", "for, foreach, do and while statements"),
 ],
 "concept": "Control flow selects and repeats statements; methods create named units with parameter and return contracts. C# passes arguments by value by default, including reference values. `ref`, `out` and `in` change how a parameter aliases the caller's storage and impose additional call-site and definite-assignment rules. Prefer a return value or small result type for ordinary outputs; use ref-style parameters only when their semantics are required.",
 "example": "static bool TryGetDiscount(int points, out decimal discount)\n{\n    if (points < 0)\n    {\n        discount = 0m;\n        return false;\n    }\n\n    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;\n    return true;\n}\n\nif (TryGetDiscount(650, out var discount))\n    Console.WriteLine(discount);",
 "why": "The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter. The method assigns the out parameter on every return path, satisfying definite assignment.",
 "boundary": "A negative score is rejected; a score exactly at 500 or 1000 must be covered by tests because threshold inclusivity is part of the method contract. Avoid deeply nested conditional operators when a switch or ordinary if blocks are clearer.",
 "mistakes": ["Forgetting that ordinary parameter passing is by value, even for object references.", "Failing to assign an `out` parameter on every exit path.", "Writing boundary comparisons without defining whether the threshold itself belongs to the lower or upper interval."],
 "goal": "Design a method contract with defined return behavior, parameter semantics and threshold boundaries.",
 "prereq": "Boolean expressions, methods, local variables and conditional statements.",
 "steps": ["Write a method signature before writing its body; state input range and output meaning.", "Implement a success/failure return with an `out` result.", "Add branches for normal values and invalid input.", "Test values immediately below, equal to and immediately above every threshold.", "Review whether a tuple or record return would be clearer than an `out` parameter."],
 "exercise": "Build a shipping-cost calculator with a validated weight range and an explicit result type for either a quote or a validation error. Include exact threshold tests and avoid mutating caller state.",
 "question": "When should a C# method use `out`, and how does it differ from a normal parameter?",
 "short": "Use `out` for a value the method must assign for the caller. A normal parameter is passed by value; an `out` parameter is an output alias to the caller's variable and must be definitely assigned before the method returns.",
 "detailed": "C# passes ordinary arguments by value. For a reference type, the copied value is the object reference, which means a method can mutate the referenced object but cannot replace the caller's variable without a ref-style parameter. An `out` parameter explicitly communicates that the callee provides a value and the compiler enforces assignment on every returning path. `TryParse`-style APIs commonly pair a Boolean success result with an out value. For larger results, a named result type can be more readable and easier to extend.",
 "follow": ["How does `ref` differ from `out`?", "What restrictions apply to `in` parameters?", "Why are exact threshold tests important?", "When would a result record be clearer than multiple out parameters?"],
},
"classes-structs-records-and-interfaces": {
 "refs": [
  ("C# classes", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes", "Class declarations, constructors, members and object initializers"),
  ("C# structs", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/structs", "Structs as value types; copying and readonly structs"),
  ("C# record types", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records", "Record class, record struct, value equality and with expressions"),
  ("Interfaces", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces", "Interface contracts and implementation"),
 ],
 "concept": "A class defines a reference type; a struct defines a value type. A record adds compiler-generated data-oriented behavior such as value equality and `with` support, but `record class` remains a reference type and `record struct` remains a value type. An interface defines a contract that unrelated types can implement. Select the construct from identity, mutability, copying and abstraction requirements—not from a rule that records are always better for DTOs or structs are always faster.",
 "example": "public interface IHasId { Guid Id { get; } }\npublic sealed record Customer(Guid Id, string Email) : IHasId;\npublic readonly record struct Point(int X, int Y);\n\nIHasId customer = new Customer(Guid.NewGuid(), \"reader@example.test\");\nPoint origin = new(0, 0);\nConsole.WriteLine(customer.Id != Guid.Empty && origin.X == 0);",
 "why": "The interface exposes a small capability; the record class models an entity-like reference with value-based generated equality; the readonly record struct models a small value. The example intentionally distinguishes reference/value behavior rather than asserting performance.",
 "boundary": "Generated record equality includes the record's value components; that may not match domain identity. Struct copying duplicates the struct's fields and can be expensive or surprising when it contains mutable references. An interface does not guarantee immutability of implementations.",
 "mistakes": ["Assuming every record is a value type.", "Using record value equality when entity identity is the domain rule.", "Making a large or mutable struct and ignoring copying semantics.", "Treating an interface as a guarantee of thread safety or immutability."],
 "goal": "Choose and implement a class, struct, record and interface based on explicit domain semantics.",
 "prereq": "Types, constructors, properties, assignment and basic object-oriented design.",
 "steps": ["Model an entity with a class or record class and write down its identity rule.", "Model a small coordinate or measurement as a readonly struct.", "Extract a capability into an interface and implement it in two distinct types.", "Test record equality, reference equality and struct copying separately.", "Document when changing a type from class to struct would be a breaking semantic change."],
 "exercise": "Model a payment-method abstraction with two implementations and a separate immutable value type for currency amount. Write tests that distinguish identity from value equality.",
 "question": "How do class, struct, record class and record struct differ in C#?",
 "short": "Classes and record classes are reference types; structs and record structs are value types. The record modifier adds data-oriented generated behavior such as value equality and `with` expressions, but it does not change the underlying class-versus-struct category.",
 "detailed": "Choose a class when object identity, shared mutable state or inheritance is central. Choose a struct for a small value with clear copy semantics; prefer readonly structs when immutability is appropriate. Records are useful when value equality and data-centric operations are desired. `record class` still uses reference-type assignment, while `record struct` copies its value. Interfaces describe a contract and allow multiple implementations, but they do not impose immutability, ownership or performance properties.",
 "follow": ["Why can record equality be wrong for an entity with database identity?", "What happens when a struct is copied?", "When should a struct be readonly?", "Can an interface guarantee that an implementation is thread-safe?"],
},
"inheritance-polymorphism-and-pattern-matching": {
 "refs": [
  ("C# classes", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes", "Base classes, derived classes and virtual members"),
  ("Interfaces", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces", "Interface implementation and polymorphic contracts"),
  ("Pattern matching", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns", "Type, declaration, property, relational, logical and list patterns"),
 ],
 "concept": "Inheritance expresses an is-a relationship and allows derived types to specialize a base contract. Virtual dispatch selects an override based on the runtime type. Pattern matching tests a value against type, constant, relational or property shapes and can bind matched values. Prefer composition or interfaces when shared behavior does not form a stable substitutable base-type contract.",
 "example": "public abstract record Message;\npublic sealed record TextMessage(string Text) : Message;\npublic sealed record RetryMessage(int Attempt) : Message;\n\nstatic string Describe(Message message) => message switch\n{\n    TextMessage { Text.Length: > 0 } text => $\"text:{text.Text.Length}\",\n    TextMessage => \"text:empty\",\n    RetryMessage { Attempt: >= 3 } => \"retry:limit\",\n    RetryMessage retry when retry.Attempt >= 0 => $\"retry:{retry.Attempt}\",\n    _ => throw new ArgumentOutOfRangeException(nameof(message))\n};",
 "why": "The switch expression selects a branch from the runtime record type and property shape. The final discard branch makes the failure/unsupported case explicit instead of silently returning a default value.",
 "boundary": "Pattern order matters: a broader pattern placed before a narrower one can make the narrower case unreachable. Exhaustiveness depends on the type hierarchy and compiler analysis; adding a new derived case may require updating the switch.",
 "mistakes": ["Creating deep inheritance hierarchies for code reuse without a substitutability contract.", "Forgetting that virtual dispatch is based on the runtime object type.", "Ordering broad patterns before specific patterns.", "Assuming a switch expression will automatically cover future derived types."],
 "goal": "Use polymorphic contracts and ordered patterns to model a closed set of message variants safely.",
 "prereq": "Classes, records, interfaces, properties and switch expressions.",
 "steps": ["Define a base abstraction and two sealed derived record types.", "Write a switch expression using type and property patterns.", "Add a threshold branch and a fallback failure branch.", "Test each record variant, empty text and values at the threshold.", "Add a third derived type and inspect which compiler diagnostics or tests identify missing behavior."],
 "exercise": "Model order-payment events as a closed hierarchy and build a reducer that handles every event variant. Keep state transition behavior explicit and test all variants.",
 "question": "How does virtual dispatch differ from pattern matching in C#?",
 "short": "Virtual dispatch chooses an overridden instance member according to the runtime type. Pattern matching evaluates a value against explicit patterns at a particular expression or statement and can bind data from the matched shape.",
 "detailed": "Use virtual dispatch when behavior belongs to a stable polymorphic contract implemented by each subtype. Use pattern matching when a caller needs to branch over known data variants or inspect properties. Inheritance should preserve substitutability; a derived type that violates the base contract is a design defect even if the compiler accepts it. Pattern order and fallback behavior are part of correctness, particularly as a hierarchy evolves.",
 "follow": ["What does the Liskov substitution principle require?", "When is an interface preferable to a base class?", "Why does pattern order matter?", "How would you detect a new subtype not handled by a switch?"],
},
"generics-collections-and-linq": {
 "refs": [
  ("Generic types and methods", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics", "Generic type parameters, constraints, variance and generic methods"),
  ("Language Integrated Query (LINQ)", "https://learn.microsoft.com/en-us/dotnet/csharp/linq", "Query syntax, method syntax and query execution"),
 ],
 "concept": "Generics let a type or method operate over a type parameter while preserving compile-time type safety. Collection interfaces describe capabilities such as enumeration, indexing or mutation; the concrete collection determines performance and behavior. LINQ composes query operators over sequences. Many `IEnumerable<T>` operators use deferred execution, so source changes and side effects can be observed later when enumeration occurs; materialize deliberately when a stable snapshot is required.",
 "example": "var prices = new[] { 12.5m, 0m, 8m, 14m };\nvar positive = prices\n    .Where(price => price > 0m)\n    .OrderBy(price => price)\n    .Select(price => decimal.Round(price, 2));\n\nvar snapshot = positive.ToArray();\nConsole.WriteLine(snapshot.Length);",
 "why": "The query composes filtering, ordering and projection. `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.",
 "boundary": "An empty source produces an empty array; `First` and `Single` have different empty/multiple-element failure contracts. Re-enumerating a deferred query can repeat work or side effects. Do not confuse `IQueryable<T>` provider translation with in-memory `IEnumerable<T>` execution.",
 "mistakes": ["Assuming LINQ always executes when the query variable is assigned.", "Using `Single` when uniqueness is not enforced by the data contract.", "Assuming every LINQ query runs in memory or translates to SQL identically.", "Choosing a collection without considering lookup, insertion and ordering requirements."],
 "goal": "Compose a typed LINQ query and demonstrate exactly when it executes and materializes.",
 "prereq": "Arrays, generic types, lambda expressions and IEnumerable<T>.",
 "steps": ["Create a source sequence and a LINQ query using Where and Select.", "Change the source before enumeration and observe deferred execution.", "Materialize the query and verify that the resulting snapshot does not change.", "Test empty, single-item and duplicate data for the chosen terminal operator.", "Compare an in-memory IEnumerable query with a provider-backed IQueryable query at a conceptual level."],
 "exercise": "Build a product filtering pipeline that validates input criteria, applies deterministic ordering and returns a bounded page. Add tests for empty data, duplicate sort keys and stable pagination ordering.",
 "question": "What is deferred execution in LINQ, and why can it create surprising behavior?",
 "short": "Many LINQ operators return a query that runs when enumerated, not when defined. Re-enumeration can repeat source access, observe mutations or repeat side effects; materialize when a stable snapshot or single execution is required.",
 "detailed": "Sequence operators such as `Where` and `Select` commonly build an enumerable pipeline. The pipeline is evaluated as the consumer enumerates it. If the underlying collection changes before enumeration, the result can change; enumerating twice can repeat computation or external effects. `ToArray` or `ToList` materializes the sequence at a defined point. `IQueryable<T>` is different because an expression tree may be translated by a provider, such as a database provider, so SQL translation and server execution must be checked independently.",
 "follow": ["What is the difference between IEnumerable<T> and IQueryable<T>?", "When should you use ToArray or ToList?", "Why can First and Single fail differently?", "How can ordering affect paging correctness?"],
},
"delegates-events-and-lambda-expressions": {
 "refs": [
  ("Delegates (C# Programming Guide)", "https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates", "Delegate types, compatible method signatures and invocation"),
  ("Introduction to events", "https://learn.microsoft.com/en-us/dotnet/csharp/events-overview", "Event publishers, subscribers and event invocation"),
  ("Lambda expressions and anonymous functions", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions", "Expression lambdas, statement lambdas and conversions"),
 ],
 "concept": "A delegate is a type-safe reference to one or more compatible methods. A lambda expression can create an anonymous function that converts to a compatible delegate (or expression tree in supported contexts). Events provide a publisher-controlled subscription mechanism built on delegates: consumers can subscribe and unsubscribe, while only the declaring type can raise a field-like event. Subscriptions create references and can keep subscribers alive if they are not removed.",
 "example": "public sealed class ProgressSource\n{\n    public event EventHandler<int>? ProgressChanged;\n    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);\n}\n\nvar source = new ProgressSource();\nEventHandler<int> handler = (_, percent) => Console.WriteLine(percent);\nsource.ProgressChanged += handler;\nsource.Report(50);\nsource.ProgressChanged -= handler;",
 "why": "The lambda is stored as a compatible event handler, then explicitly removed after use. The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.",
 "boundary": "An event does not automatically manage subscription lifetime. Long-lived publishers can retain short-lived subscribers; unsubscribe or use a lifecycle-safe subscription pattern. Multicast delegate invocation stops if a handler throws unless the publisher isolates handlers deliberately.",
 "mistakes": ["Forgetting to unsubscribe from a long-lived publisher.", "Assuming an event is a queue or guarantees asynchronous delivery.", "Ignoring exceptions thrown by one subscriber in a multicast invocation list.", "Capturing mutable outer variables in a lambda without understanding the captured variable lifetime."],
 "goal": "Create a type-safe event subscription and manage its lifecycle explicitly.",
 "prereq": "Methods, method signatures, lambdas and object lifetime.",
 "steps": ["Declare a delegate-backed event on a publisher class.", "Subscribe a named method and a lambda handler.", "Raise the event only from the publisher type.", "Remove subscriptions when the consumer is disposed or no longer interested.", "Test repeated subscribe/unsubscribe and a throwing subscriber."],
 "exercise": "Implement a download-progress publisher and a UI/controller subscriber. Ensure the subscriber detaches on disposal and add a test proving it receives no later notifications.",
 "question": "How do delegates, lambdas and events relate in C#?",
 "short": "A delegate defines a type-safe callable signature. A lambda creates an anonymous function that can be converted to a compatible delegate. An event exposes controlled subscription to delegate handlers so a publisher can notify interested subscribers.",
 "detailed": "Delegates represent method references with a known parameter and return signature and can be combined into multicast invocation lists. Lambdas provide concise function bodies and may capture variables from their lexical environment. An event wraps delegate subscription and removal while restricting invocation to the declaring type. Correct event design must consider unsubscription, subscriber exceptions, synchronization and the possibility that a publisher outlives its consumers.",
 "follow": ["How does a delegate differ from an event?", "What is a closure capture?", "Why can event subscriptions create memory leaks?", "What happens when a multicast delegate handler throws?"],
},
"exceptions-resource-disposal-and-using": {
 "refs": [
  ("Exception-handling statements", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements", "throw, try-catch, try-finally and exception filters"),
  ("using statement", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using", "using statement and deterministic IDisposable cleanup"),
 ],
 "concept": "Exceptions represent exceptional control flow; handlers should recover only when the current layer can take a meaningful action. `finally` runs during normal or exceptional exit from the try construct. `using` translates resource lifetime into a disposal scope and calls `Dispose` when control leaves it, including when an exception is thrown. Garbage collection reclaims managed memory but does not provide timely release of file handles, sockets or other external resources.",
 "example": "using var reader = new StringReader(\"alpha\\nbeta\");\ntry\n{\n    string? first = reader.ReadLine();\n    Console.WriteLine(first);\n}\ncatch (IOException error)\n{\n    Console.Error.WriteLine(error.GetType().Name);\n    throw;\n}",
 "why": "The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope. `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures. A real file or stream operation should handle only exceptions for which the current layer has a recovery action, and should preserve the original stack when rethrowing with `throw;`.",
 "boundary": "Disposal is deterministic when control exits the using scope, but it does not make a multi-step operation transactional. Cleanup can itself fail. Catching an exception and returning a default value can conceal a failed operation; catching and using `throw error;` resets stack-trace context compared with `throw;`.",
 "mistakes": ["Relying on finalization or garbage collection to promptly close external resources.", "Catching Exception broadly and hiding failures without a recovery policy.", "Confusing deterministic disposal with transaction atomicity.", "Throwing the caught exception variable instead of using `throw;` when rethrowing the same exception."],
 "goal": "Implement structured cleanup and an exception boundary that preserves useful failure information.",
 "prereq": "Methods, scopes, interfaces and basic exception types.",
 "steps": ["Identify which objects own external resources and implement IDisposable where appropriate.", "Wrap resource usage in a using declaration or statement.", "Introduce an exception path and verify disposal still occurs.", "Catch only an exception the current layer can handle; preserve inner causes when translating errors.", "Explain why disposal is separate from transaction rollback."],
 "exercise": "Write a file-import service that opens a stream, parses rows and reports malformed input. Ensure the stream is disposed on success and failure, and do not silently convert I/O failures into empty data.",
 "question": "What guarantees does `using` provide, and what does it not guarantee?",
 "short": "`using` ensures `Dispose` is called when execution leaves the scope, including exceptional exit. It does not make the operation atomic, guarantee that Dispose cannot throw, or replace transaction rollback and error handling.",
 "detailed": "The compiler lowers a using statement/declaration to a try/finally-style disposal pattern for an IDisposable resource (with async disposal available for IAsyncDisposable). This gives deterministic release at the scope boundary. A transaction may still have committed earlier statements or require explicit rollback; a resource's Dispose can also fail. Catch exceptions at boundaries where the application can recover, translate errors with preserved causes, and avoid logging secrets or swallowing unexpected failures.",
 "follow": ["How does using differ from a finalizer?", "When would await using be appropriate?", "Does Dispose guarantee transaction rollback?", "What is the difference between `throw;` and `throw error;`?"],
},
"tasks-async-await-and-concurrency": {
 "refs": [
  ("Asynchronous programming with async and await", "https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming", "Task-based asynchronous pattern; asynchronous method flow and await"),
  ("Task asynchronous programming model", "https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model", "TAP model, responsiveness, task completion and cancellation concepts"),
 ],
 "concept": "An async method is compiled into a state machine that coordinates an operation represented by Task/Task<T> or another awaitable. `await` yields control while an incomplete awaitable progresses; it does not imply that the operation runs on a dedicated thread. I/O-bound work should use asynchronous APIs; CPU-bound work may need explicit scheduling or parallelism. Cancellation is cooperative and only works when the operation observes and propagates the token.",
 "example": "static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)\n{\n    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);\n    return 3;\n}\n\nusing var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));\nint count = await CountAfterDelayAsync(cancellation.Token);\nConsole.WriteLine(count);",
 "why": "The method returns a Task<int> and awaits a cancellable timer. The caller awaits the result and supplies a cancellation token. The delay is asynchronous; no claim is made that it uses a dedicated worker thread.",
 "boundary": "Cancellation requests do not forcibly terminate arbitrary code. A method must pass the token to cancellable dependencies and check it during long-running work. Blocking calls inside an async method still block the executing thread.",
 "mistakes": ["Using async/await around synchronous blocking I/O and assuming it became non-blocking.", "Using async void outside event handlers, making completion and exception observation difficult.", "Ignoring cancellation or failing to pass tokens to child operations.", "Creating unbounded concurrent tasks and exhausting downstream resources."],
 "goal": "Write a task-based asynchronous method that returns a typed result and cooperates with cancellation.",
 "prereq": "Methods, exceptions, Task and basic resource lifecycle.",
 "steps": ["Implement a method returning Task<T> and await a naturally asynchronous operation.", "Pass a CancellationToken through every supported dependency.", "Await the method and observe the result and exceptions.", "Test normal completion, cancellation before start and cancellation during the wait.", "Compare an I/O-bound example with CPU-bound work and select the correct concurrency tool."],
 "exercise": "Build a bounded fan-out fetch coordinator with a maximum concurrency limit, per-request cancellation and aggregate error handling. Ensure cancellation is propagated and all started tasks are observed.",
 "question": "Does `await` create a new thread, and how should cancellation work?",
 "short": "No. `await` suspends the async method when the awaitable is incomplete and arranges continuation when it completes. Cancellation is cooperative: the token must be observed by the operation or passed to APIs that support it.",
 "detailed": "The task-based asynchronous pattern provides a composable representation of completion, result and failure. The compiler lowers async methods into state machines; awaiting an incomplete task returns control to the caller or synchronization context so other work can proceed. An I/O API can complete without dedicating a thread for the whole wait. CPU-bound work may use Task.Run or parallel APIs when that is appropriate, but blindly wrapping everything is not a substitute for async I/O. CancellationToken communicates a request, not forced termination, and must be passed down and handled at safe points.",
 "follow": ["What happens when an awaited task faults?", "Why is async void usually discouraged?", "When is Task.Run appropriate?", "How do bounded concurrency and cancellation interact?"],
},
"nullable-reference-types-and-type-system": {
 "refs": [
  ("Nullable reference types", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types", "Nullable annotations, null-state analysis and compiler diagnostics"),
  ("C# compiler options for language feature rules", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language", "Nullable compiler option and warning context"),
 ],
 "concept": "Nullable reference types add compile-time annotations and flow analysis to express whether a reference is expected to be null. `string` and `string?` communicate different contracts when nullable analysis is enabled, but they are not distinct runtime CLR types. The compiler reports possible null dereferences and contract mismatches; external data, reflection, oblivious assemblies and suppressed warnings can still produce null at runtime.",
 "example": "static string NormalizeName(string? name)\n{\n    if (string.IsNullOrWhiteSpace(name))\n        return \"(unknown)\";\n\n    return name.Trim();\n}\n\nConsole.WriteLine(NormalizeName(null));\nConsole.WriteLine(NormalizeName(\"  Ada  \"));",
 "why": "The guard narrows the maybe-null parameter before Trim is called. The function makes its null policy explicit instead of using the null-forgiving operator to silence analysis.",
 "boundary": "Nullable analysis is a compile-time feature and does not validate JSON, database values or arbitrary runtime inputs. `!` changes compiler analysis, not the runtime value. A nullability annotation mismatch can cross assembly boundaries when one side was compiled with nullable analysis disabled.",
 "mistakes": ["Assuming nullable reference types create a runtime wrapper type.", "Using `!` to suppress a warning without proving the invariant.", "Treating a non-nullable annotation as runtime validation for untrusted input.", "Ignoring nullable warnings when integrating older or oblivious libraries."],
 "goal": "Express nullability in API contracts and handle untrusted nullable values without suppressing analysis.",
 "prereq": "Reference types, method contracts, conditional flow and compiler warnings.",
 "steps": ["Enable nullable analysis for the project.", "Annotate inputs and returns according to their actual contract.", "Add guards to narrow maybe-null values before use.", "Build with warnings visible and inspect nullability mismatches at API boundaries.", "Test null from deserialization or external data separately from compile-time analysis."],
 "exercise": "Design a user-profile parser that accepts nullable external fields and returns a validated domain object or a structured validation error. Do not use null-forgiving operators in the parsing path.",
 "question": "Do C# nullable reference types prevent NullReferenceException at runtime?",
 "short": "No. Nullable reference types are compile-time annotations and flow analysis. They help the compiler warn about possible null use, but runtime input, reflection, legacy APIs and suppressed warnings can still supply null.",
 "detailed": "Nullable reference annotations express developer intent and allow Roslyn to track whether a variable is maybe-null or not-null at a point in the program. The compiler emits warnings when code violates the declared contract. These annotations do not change the runtime representation of reference types and do not validate data arriving from a network, database or deserializer. Runtime validation remains necessary at trust boundaries; the null-forgiving operator should only be used when a stronger invariant is established elsewhere.",
 "follow": ["How does flow analysis learn that a value is not null?", "What does the null-forgiving operator change?", "How do nullable annotations interact with older assemblies?", "Where should runtime validation occur?"],
},
"garbage-collection-spans-and-memory": {
 "refs": [
  ("Fundamentals of garbage collection", "https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals", "Managed heap, roots, generations, collection triggers and unmanaged resources"),
  ("Memory-related and span types", "https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans", "Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views"),
 ],
 "concept": "The .NET garbage collector reclaims managed objects that are no longer reachable from roots; collection timing is runtime-controlled and should not be used as a resource-release schedule. `Span<T>` and `ReadOnlySpan<T>` represent contiguous memory regions without copying the underlying data, and span types have ref-safety restrictions so a view cannot outlive the memory it references. `Memory<T>` can represent memory across asynchronous boundaries where a span cannot be stored in a normal heap object.",
 "example": "Span<int> values = stackalloc int[] { 2, 4, 6 };\nvalues[1] = 10;\nint total = 0;\nforeach (int value in values)\n    total += value;\nConsole.WriteLine(total);",
 "why": "The span provides a bounded view over stack-allocated integers. Updating an element changes the underlying storage; no new array is created by the span assignment itself.",
 "boundary": "A Span<T> is a ref struct and cannot be boxed or stored in ordinary heap fields or across async suspension points. A span's validity depends on the lifetime of the referenced storage. `stackalloc` size must be bounded to avoid exhausting the stack.",
 "mistakes": ["Assuming the garbage collector promptly releases file handles or native resources.", "Returning or storing a span whose underlying storage lifetime has ended.", "Allocating an unbounded or very large buffer with stackalloc.", "Assuming Span<T> always improves performance without measurement."],
 "goal": "Use a bounded memory view safely and explain its lifetime and allocation trade-offs.",
 "prereq": "Arrays, value/reference types, method scope and basic runtime memory concepts.",
 "steps": ["Create a small stack-allocated span inside a method.", "Slice the span and verify that the slice refers to the same underlying region.", "Attempt to design an API that returns or stores the view and identify ref-safety restrictions.", "Compare the span approach with an allocated array using a benchmark only after correctness tests pass.", "Explain why unmanaged resources still require explicit disposal."],
 "exercise": "Implement a bounded parser over ReadOnlySpan<char> that returns a parsed value or failure without allocating intermediate substrings. Test empty input, maximum accepted length and malformed delimiters.",
 "question": "How do garbage collection and Span<T> solve different memory-management problems?",
 "short": "The GC automatically reclaims unreachable managed objects. Span<T> is a non-owning view over contiguous memory with lifetime restrictions; it can avoid copies but does not own or extend the underlying memory lifetime.",
 "detailed": "Garbage collection traces managed references from roots and reclaims unreachable heap objects at runtime-controlled times. It does not replace Dispose for operating-system or native resources. Span<T> describes a range of contiguous memory and enables safe slicing and indexing without copying the buffer. Its ref-struct restrictions prevent many lifetime escapes, but the caller must still ensure the underlying storage remains valid. Memory<T> is a different abstraction that can be stored and used across asynchronous boundaries. Performance benefits must be measured on the actual workload.",
 "follow": ["What are GC roots and generations?", "Why is finalization not a substitute for Dispose?", "Why can't Span<T> be stored in a normal class field?", "When is Memory<T> more appropriate than Span<T>?"],
},
"reflection-attributes-and-performance": {
 "refs": [
  ("Attributes and reflection", "https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes", "Custom attributes, metadata and reflection APIs"),
  ("C# compiler options for language feature rules", "https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language", "Language version and compiler feature configuration"),
  ("Fundamentals of garbage collection", "https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals", "Allocation behavior and GC performance context"),
 ],
 "concept": "Attributes attach declarative metadata to assemblies, types and members. Reflection reads that metadata and can inspect types or invoke members dynamically, but it introduces runtime coupling and may be constrained by trimming, ahead-of-time compilation or security policy. Performance work must begin with a measured workload and a reproducible benchmark; reflection, allocation counts and GC behavior should be measured rather than guessed.",
 "example": "[AttributeUsage(AttributeTargets.Class, Inherited = false)]\nsealed class ExportAttribute : Attribute\n{\n    public ExportAttribute(string key) => Key = key;\n    public string Key { get; }\n}\n\n[Export(\"invoice\")]\nsealed class Invoice { }\n\nvar export = typeof(Invoice).GetCustomAttributes(typeof(ExportAttribute), false)\n    .Cast<ExportAttribute>()\n    .Single();\nConsole.WriteLine(export.Key);",
 "why": "The custom attribute stores declarative metadata on a type; reflection reads the attribute instance at runtime. The example assumes a console project with the standard LINQ namespace available through implicit usings or an explicit `using System.Linq;`.",
 "boundary": "Reflection lookups can return no attribute or multiple attributes depending on AttributeUsage and inheritance settings. Trimming/AOT can remove metadata or members not statically visible to the linker unless the required members are preserved. Reflection-based activation can fail at runtime where direct calls would be compile-time checked.",
 "mistakes": ["Using reflection for behavior that can be expressed with ordinary interfaces or generic constraints.", "Assuming all metadata and members survive trimming or AOT publication.", "Using reflection lookup without handling missing or ambiguous results.", "Optimizing based on intuition instead of a representative benchmark."],
 "goal": "Define an attribute, inspect it through reflection and identify deployment constraints for metadata-dependent code.",
 "prereq": "Classes, attributes, generic collections and basic runtime deployment concepts.",
 "steps": ["Declare an Attribute-derived class with explicit AttributeUsage.", "Apply it to a known type and retrieve it through reflection.", "Test a type without the attribute and define the intended behavior.", "Review whether the application will use trimming or AOT and what metadata must be preserved.", "Benchmark a realistic reflection path against a direct interface/lookup only after profiling identifies it as material."],
 "exercise": "Create a plugin-discovery prototype based on attributes, then add explicit validation for missing/duplicate plugin keys and document what changes under trimmed publishing. Keep the prototype draft-only until tested in the actual publish mode.",
 "question": "What trade-offs does reflection introduce in a production .NET application?",
 "short": "Reflection enables metadata inspection and dynamic member access, but moves some errors to runtime, can add overhead and may conflict with trimming/AOT unless required metadata is preserved. Attributes provide declarative metadata; they do not themselves execute behavior.",
 "detailed": "Attributes store metadata on program elements, and reflection APIs such as Type and MemberInfo retrieve that information at runtime. This is useful for serializers, plugin discovery and frameworks, but dynamic access can be harder for compilers and linkers to analyze. A trimmed or AOT application may need explicit preservation annotations or generated alternatives. Performance should be measured with representative inputs, warm-up and the actual runtime/publish configuration; do not claim reflection is always slow or that caching always solves the problem without evidence.",
 "follow": ["How do AttributeUsage settings affect inheritance and multiplicity?", "Why can trimming affect reflection-based discovery?", "When is source generation preferable to reflection?", "What makes a microbenchmark representative?"],
},
}

# Correct course levels and topic descriptions stay in the catalogue; this file
# supplies a coherent per-topic educational increment for all 12 C# topics.

def sha(s: str) -> str:
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def md_refs(refs):
    return "\n".join(f"- [{title}]({url}) — {section}." for title,url,section in refs)

def example_block(code):
    return f"```csharp\n{code}\n```"

def write_topic(slug, data):
    folder = ROOT / 'content/library' / LANG / slug
    folder.mkdir(parents=True, exist_ok=True)
    code = data['example']
    digest = sha(code)
    ref = data
    source_links = md_refs(ref['refs'])
    concept = ref['concept']
    reference = f'''# {next(t['title'] for t in CATALOGUE['languages'] if t['slug']==LANG for t in t['topics'] if t['slug']==slug)}

## Core contract
{concept}

## Worked example
{example_block(code)}

{ref['why']}

## Boundary and failure analysis
{ref['boundary']}

## Common misconceptions
''' + "\n".join(f"- {x}" for x in ref['mistakes']) + f'''

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
{source_links}

Source edition: {VERSION}. Sources accessed: {ACCESS_DATE}. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `{digest}`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
'''
    tutorial = f'''# Practical lab: {next(t['title'] for t in CATALOGUE['languages'] if t['slug']==LANG for t in t['topics'] if t['slug']==slug)}

## Measurable outcome
{ref['goal']}

## Prerequisites
{ref['prereq']}

## Starting code
{example_block(code)}

## Guided investigation
''' + "\n".join(f"{i+1}. {step}" for i,step in enumerate(ref['steps'])) + f'''

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
{ref['exercise']}

## Evidence to attach before publication
- Exact code SHA-256: `{digest}`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
{source_links}

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
'''
    interview = f'''# {next(t['title'] for t in CATALOGUE['languages'] if t['slug']==LANG for t in t['topics'] if t['slug']==slug)} — C# interview

## Interview question
{ref['question']}

## Short answer
{ref['short']}

## Detailed answer
{ref['detailed']}

## Follow-up questions
''' + "\n".join(f"{i+1}. {q}" for i,q in enumerate(ref['follow'])) + f'''

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

{example_block(code)}

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
{source_links}

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
'''
    (folder/'reference.md').write_text(reference,encoding='utf-8')
    (folder/'tutorial.md').write_text(tutorial,encoding='utf-8')
    (folder/'interview.md').write_text(interview,encoding='utf-8')
    return {'slug':slug,'code_sha256':digest,'references':ref['refs']}

CATALOGUE_PATH = ROOT / 'content/source-catalogue.json'
CATALOGUE = json.loads(CATALOGUE_PATH.read_text(encoding='utf-8'))
lang_entry = next(x for x in CATALOGUE['languages'] if x['slug']==LANG)
lang_entry['contentRevisionStatus'] = 'DRAFT_CONTENT_AUTHORED_WITH_EXACT_SOURCE_SECTIONS_CHECKED'
lang_entry['editorialReviewStatus'] = 'PENDING_INDEPENDENT_REVIEW'
lang_entry['trustedRunnerStatus'] = 'PENDING_FOR_ALL_CODE_BEARING_RECORDS'
for topic in lang_entry['topics']:
    item = TOPICS[topic['slug']]
    topic['sourceReview'] = {
        'status':'SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING',
        'sourceEdition':VERSION,
        'accessedOn':ACCESS_DATE,
        'references':[{'title':title,'url':url,'section':section} for title,url,section in item['refs']],
        'notes':'The listed Microsoft Learn pages and sections were opened and checked against this topic in the Session 1 research pass. This records source-location research only; an independent editor must review each claim against the complete source before approval.'
    }
CATALOGUE['contentRevision'] = 'V51_CSHARP_TRACK_AUTHORED_SOURCE_SECTIONS_CHECKED_DRAFT_ONLY'
CATALOGUE_PATH.write_text(json.dumps(CATALOGUE,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

results=[]
for slug,data in TOPICS.items(): results.append(write_topic(slug,data))
source_map = {
 'revision':'csharp-track-source-mapping-v1',
 'language':'C#',
 'sourceEdition':VERSION,
 'accessedOn':ACCESS_DATE,
 'topicCount':12,
 'topics':{r['slug']:[{'title':t,'url':u,'section':s,'role':'primary/secondary source section'} for t,u,s in TOPICS[r['slug']]['refs']] for r in results},
 'status':'SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING',
 'limitations':['Source page mapping does not constitute independent editorial review.', 'Code samples have not been executed with the .NET SDK or Codivara trusted runner in this environment.', 'No content is approved or published.']
}
(ROOT/'content/csharp-track-source-mapping-v1.json').write_text(json.dumps(source_map,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Generate a deterministic UPDATE-only migration, preserving topic/content IDs.
def q(v):
    if v is None: return 'NULL'
    return "'" + str(v).replace('\\','\\\\').replace("'","''") + "'"

def first_code(text):
    m=re.search(r'```csharp\n(.*?)\n```',text,re.S)
    return m.group(1) if m else ''

def sql_update_record(table, kind, slug, fields):
    ref_slug=f'{slug}-reference'; tut_slug=f'{slug}-practical-lab'; int_slug=f'{slug}-interview'
    lines=[f"UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id",'SET '+',\n    '.join(f'x.{k}={q(v)}' for k,v in fields.items()),f"WHERE l.slug='csharp' AND t.slug={q(slug)} AND x.slug={q({'REFERENCE':ref_slug,'TUTORIAL':tut_slug,'INTERVIEW':int_slug}[kind])} AND x.status='DRAFT' AND x.review_status='DRAFT';"]
    return '\n'.join(lines)

migration=['-- Codivara V39: complete C# 14 / .NET 10 topic-specific draft authoring and source mapping.',
'-- UPDATE-only. Stable language/topic/content IDs, relationships and publication state are preserved.',
'-- All content remains DRAFT and PENDING trusted-runner / independent editorial review.',
'-- Apply only after a verified MySQL 8.4 backup and clean/existing-schema rehearsal.',
'SET NAMES utf8mb4;']
for slug,data in TOPICS.items():
    title=next(t['title'] for t in lang_entry['topics'] if t['slug']==slug)
    folder=ROOT/'content/library'/LANG/slug
    rtext=(folder/'reference.md').read_text(encoding='utf-8')
    ttext=(folder/'tutorial.md').read_text(encoding='utf-8')
    itext=(folder/'interview.md').read_text(encoding='utf-8')
    code=data['example']; digest=sha(code); primary=data['refs'][0]
    mistakes='\n'.join('- '+x for x in data['mistakes'])
    practices='\n'.join('- '+x for x in [
      'Pin the .NET SDK, target framework, C# language version and runtime separately.',
      'Test normal, boundary and invalid/failure cases with assertions.',
      'Record source hash and trusted-runner execution evidence before publication.',
      'Preserve errors and never infer output or performance without an execution record.'
    ])
    summary=f"{title} in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example."
    migration.append(sql_update_record('language_reference_articles','REFERENCE',slug,{
      'title':f'{title} — C# reference','summary':summary,'content_markdown':rtext,'code_language':'C#','language_version':VERSION,'code_example':code,'expected_output':None,
      'explanation':data['why'],'common_mistakes':mistakes,'best_practices':practices,'official_source_url':primary[1], 'code_sha256':digest,
      'review_status':'DRAFT','code_verification_status':'PENDING','status':'DRAFT'
    }))
    migration.append(sql_update_record('tutorials','TUTORIAL',slug,{
      'title':f'{title} — practical C# lab','summary':summary,'difficulty':next(t['level'] for t in lang_entry['topics'] if t['slug']==slug),
      'estimated_minutes':50,'prerequisites':data['prereq'],'content_markdown':ttext,'code_language':'C#','language_version':VERSION,
      'code_example':code,'expected_output':None,'walkthrough':data['why'],'project_exercise':data['exercise'],'official_source_url':primary[1],
      'review_status':'DRAFT','code_verification_status':'PENDING','status':'DRAFT','code_sha256':digest
    }))
    migration.append(sql_update_record('interview_questions','INTERVIEW',slug,{
      'title':f'{title} — C# interview','question_text':data['question'],'short_answer':data['short'],'detailed_answer':data['detailed'],
      'difficulty':next(t['level'] for t in lang_entry['topics'] if t['slug']==slug),'experience_level':'FRESHER','code_language':'C#','language_version':VERSION,
      'code_example':code,'expected_output':None,'follow_up_questions':'\n'.join(f'{i+1}. {x}' for i,x in enumerate(data['follow'])),'interviewer_intent':f'Assess topic-specific reasoning about {title}, its boundary cases and evidence-based verification.',
      'official_source_url':primary[1],'review_status':'DRAFT','code_verification_status':'NOT_APPLICABLE','status':'DRAFT'
    }))
    for content_type, table, record_slug in [('REFERENCE','language_reference_articles',f'{slug}-reference'),('TUTORIAL','tutorials',f'{slug}-practical-lab'),('INTERVIEW','interview_questions',f'{slug}-interview')]:
        migration.append(f"""UPDATE learning_content_sources s
SET s.source_title={q(primary[0])}, s.source_url={q(primary[1])}, s.source_section_hint={q(primary[2])},
    s.source_version={q(VERSION)}, s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='{content_type}' AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug={q(record_slug)})
  AND s.source_url={q(BASE_SOURCE)};""")

MIG=ROOT/'backend/src/main/resources/db/migration/V39__author_csharp_learning_track.sql'
MIG.write_text('\n\n'.join(migration)+'\n',encoding='utf-8')

print('C# topic records authored:',len(TOPICS))
print('C# Markdown records rewritten:',len(TOPICS)*3)
print('C# exact source sections:',sum(len(x['refs']) for x in TOPICS.values()))
print('V39 migration statements:',sum(1 for x in migration if x.startswith(('UPDATE ','SET NAMES'))))
print('No content was published; no environment files were read.')
