#!/usr/bin/env python3
"""Author a deeper DRAFT revision for the 14 non-Python Codivara tracks.

This tool preserves stable topic/content slugs, creates no new tables, and
never promotes records. It writes V38 as an additive UPDATE-only migration.
Exact source-clause review, independent editorial approval, trusted-runner
execution and MySQL/Flyway runtime validation remain separate release gates.
No environment files are read.
"""
from __future__ import annotations
import hashlib, importlib.util, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATIONS = ROOT / 'backend/src/main/resources/db/migration'
LIBRARY = ROOT / 'content/library'
CATALOGUE = ROOT / 'content/source-catalogue.json'
MANIFEST = ROOT / 'content/library-manifest.json'
REVISION = ROOT / 'content/non-python-track-revision-v1.json'

spec = importlib.util.spec_from_file_location('codivara_library_base', ROOT / 'scripts/build_learning_library.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

# Correct the most visibly mismatched examples in the existing topic/category map.
# These are candidate samples only; none has trusted-runner evidence.
SPECIAL = {
 ('javascript','browser-apis-and-dom-host-environment'): (
  'const button = document.querySelector("button[data-save]");\nif (button) {\n  button.addEventListener("click", () => {\n    document.body.dataset.lastAction = "saved";\n  });\n}',
  'This is a browser-hosted DOM example. `document` and event dispatch come from the browser environment, not the ECMAScript language core.'),
 ('javascript','node-js-apis-and-runtime-host-environment'): (
  'import { readFile } from "node:fs/promises";\n\nconst text = await readFile("notes.txt", "utf8");\nconsole.log(text.length);',
  'This is a Node.js ES-module example using the `node:fs/promises` host API. It requires a file named notes.txt and a compatible Node.js runtime.'),
 ('javascript','modules-and-module-resolution'): (
  'export function normalizeSku(value) {\n  return value.trim().toUpperCase();\n}',
  'This is an ECMAScript module export. Resolution of the importing specifier still depends on the selected host and package configuration.'),
 ('java','inheritance-interfaces-and-polymorphism'): (
  'interface Priced {\n    BigDecimal price();\n}\nrecord Book(BigDecimal price) implements Priced {}\nPriced item = new Book(new BigDecimal("12.50"));\nSystem.out.println(item.price());',
  'The reference is an interface; the record supplies the implementation, and invocation dispatches through the interface contract.'),
 ('java','lambdas-functional-interfaces-and-stream-api'): (
  'List<String> names = List.of("Mina", "Ari", "Mina");\nlong distinct = names.stream().distinct().count();\nSystem.out.println(distinct);',
  'The stream pipeline is lazy until the terminal `count` operation. `distinct` uses equality semantics and does not mutate the source list.'),
 ('java','concurrency-threads-and-virtual-threads'): (
  'try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {\n    var first = executor.submit(() -> "one");\n    var second = executor.submit(() -> "two");\n    System.out.println(first.get() + second.get());\n}',
  'This Java 21 example uses the virtual-thread-per-task executor. It illustrates task submission, not a claim that every workload becomes faster.'),
 ('java','jvm-class-loading-and-memory-areas'): (
  'Class<?> type = Class.forName("java.util.ArrayList");\nSystem.out.println(type.isAssignableFrom(ArrayList.class));',
  'Class.forName requests class loading/initialization according to its overload and context; it does not expose a portable physical heap layout.'),
 ('c','arrays-strings-and-pointer-arithmetic'): (
  '#include <stddef.h>\n#include <stdio.h>\n\nstatic size_t count_chars(const char *text) {\n    size_t count = 0;\n    while (text[count] != \'\\0\') ++count;\n    return count;\n}\nint main(void) {\n    const char word[] = "C17";\n    printf("%zu\\n", count_chars(word));\n}',
  'The function receives a pointer to the first character; the sentinel is valid because the caller passes a null-terminated string.'),
 ('c','function-pointers-and-callbacks'): (
  '#include <stdio.h>\n\nstatic int twice(int value) { return value * 2; }\nstatic int apply(int value, int (*transform)(int)) { return transform(value); }\nint main(void) {\n    printf("%d\\n", apply(21, twice));\n}',
  'The callback parameter is a pointer to a function with the exact `int(int)` signature. Calling through an incompatible function-pointer type is not portable.'),
 ('cpp','move-semantics-and-value-categories'): (
  '#include <iostream>\n#include <string>\n#include <utility>\nint main() {\n    std::string source = "Codivara";\n    std::string destination = std::move(source);\n    std::cout << destination << \'\\n\';\n}',
  '`std::move` casts to an xvalue; the selected move operation transfers resources where the type provides that behavior. The moved-from string remains valid but its value is unspecified.'),
 ('csharp','tasks-async-await-and-concurrency'): (
  'static async Task<int> ReadCountAsync(CancellationToken token)\n{\n    await Task.Delay(10, token);\n    return 3;\n}\n\nint count = await ReadCountAsync(CancellationToken.None);\nConsole.WriteLine(count);',
  'The task represents an asynchronous operation; `await` does not itself guarantee a dedicated thread. Cancellation is cooperative and must be passed through APIs.'),
 ('typescript','javascript-interoperability-and-runtime-validation'): (
  'function parsePayload(value: unknown): { id: string } {\n  if (typeof value !== "object" || value === null || !("id" in value) || typeof value.id !== "string") {\n    throw new TypeError("Invalid payload");\n  }\n  return { id: value.id };\n}',
  'The `unknown` input forces runtime validation. A TypeScript type annotation is erased and cannot validate untrusted JSON by itself.'),
 ('go','goroutines-channels-and-select'): (
  'package main\nimport "fmt"\nfunc main() {\n    result := make(chan int, 1)\n    go func() { result <- 42 }()\n    fmt.Println(<-result)\n}',
  'The buffered channel coordinates a goroutine result. Production code must also define cancellation and channel ownership/closure rules.'),
 ('go','synchronization-and-memory-model'): (
  'package main\nimport ("fmt"; "sync")\nfunc main() {\n    var wg sync.WaitGroup\n    total := 0\n    var mu sync.Mutex\n    for i := 0; i < 3; i++ {\n        wg.Add(1)\n        go func() { defer wg.Done(); mu.Lock(); total++; mu.Unlock() }()\n    }\n    wg.Wait()\n    fmt.Println(total)\n}',
  'The mutex protects the shared counter and WaitGroup waits for task completion. The synchronization relation, not goroutine start order, provides safe coordination.'),
 ('rust','unsafe-rust-and-ffi-boundaries'): (
  'fn main() {\n    let mut value = 7;\n    let pointer: *mut i32 = &mut value;\n    // SAFETY: pointer comes from a live, uniquely borrowed local and is dereferenced once here.\n    unsafe { *pointer += 1; }\n    println!("{value}");\n}',
  'The `unsafe` block makes the programmer responsible for the pointer validity and aliasing invariants. It does not disable all compiler checks.'),
 ('kotlin','coroutines-cancellation-and-structured-concurrency'): (
  'import kotlinx.coroutines.delay\nimport kotlinx.coroutines.runBlocking\n\nfun main() = runBlocking {\n    val value = loadValue()\n    println(value)\n}\n\nsuspend fun loadValue(): Int {\n    delay(1)\n    return 42\n}',
  'This example requires the kotlinx-coroutines-core dependency. The coroutine is scoped to `runBlocking`; cancellation propagates through the structured scope and suspending operations.'),
 ('swift','ownership-features-and-performance'): (
  'struct Buffer {\n    var bytes: [UInt8]\n}\n\nfunc checksum(_ buffer: borrowing Buffer) -> Int {\n    buffer.bytes.reduce(0) { $0 + Int($1) }\n}',
  'This uses Swift ownership parameter syntax, whose availability depends on the pinned Swift language/compiler mode. Verify the minimum supported toolchain before relying on it.'),
 ('ruby','symbols-reflection-and-metaprogramming'): (
  'class Metric\n  define_method(:double) { |value| value * 2 }\nend\n\nputs Metric.new.double(21)',
  '`define_method` creates an instance method dynamically. Reflection and metaprogramming should remain explicit and constrained to avoid surprising public APIs.'),
 ('dart','isolates-and-concurrency'): (
  'import "dart:isolate";\n\nFuture<void> main() async {\n  final result = await Isolate.run(() => 42);\n  print(result);\n}',
  '`Isolate.run` computes in a separate isolate and returns a result. Isolates have separate memory; mutable objects are not shared like ordinary threads.'),
}

# Resolve remaining repeated category samples with short topic-specific examples.
SPECIAL.update({
 ('c','compilation-model-and-translation-units'): (
  '#include <stdio.h>\n\n/* This function has internal linkage in this translation unit. */\nstatic int parse_status(void) { return 0; }\nint main(void) { printf("%d\\n", parse_status()); return 0; }',
  'The `static` function has internal linkage. A second translation unit cannot call it by an external symbol name.'),
 ('c','types-declarations-and-conversions'): (
  '#include <stdio.h>\nint main(void) {\n    int completed = 3, total = 4;\n    double ratio = (double)completed / (double)total;\n    printf("%.2f\\n", ratio);\n}',
  'The explicit conversions occur before division; without them, integer division would discard the fractional part.'),
 ('c','dynamic-allocation-and-object-lifetime'): (
  '#include <stdlib.h>\n#include <stdio.h>\nint main(void) {\n    size_t count = 3;\n    int *values = calloc(count, sizeof *values);\n    if (values == NULL) return 1;\n    values[0] = 7;\n    int *grown = realloc(values, 2 * count * sizeof *values);\n    if (grown == NULL) { free(values); return 1; }\n    values = grown;\n    printf("%d\\n", values[0]);\n    free(values);\n}',
  'The temporary pointer preserves the original allocation if `realloc` fails. The successful allocation is released exactly once.'),
 ('c','undefined-behavior-alignment-and-portability'): (
  '#include <limits.h>\n#include <stdio.h>\nint main(void) {\n    unsigned int value = 1u;\n    unsigned int shift = sizeof value * CHAR_BIT - 1u;\n    if (shift < sizeof value * CHAR_BIT) {\n        printf("%u\\n", value << shift);\n    }\n}',
  'The guard keeps the shift count below the width of the promoted left operand. Review signed overflow, alignment and object bounds separately; the sample is not a general UB detector.'),
 ('cpp','classes-constructors-destructors-and-raii'): (
  '#include <iostream>\n#include <memory>\nstruct Session {\n    ~Session() { std::cout << "closed\\n"; }\n};\nint main() {\n    auto session = std::make_unique<Session>();\n}',
  'The owning smart pointer destroys the object at scope exit, and the destructor performs deterministic C++ object cleanup. External resources still need an appropriate RAII wrapper.'),
 ('cpp','exceptions-error-handling-and-resource-safety'): (
  '#include <iostream>\n#include <stdexcept>\nint main() {\n    try { throw std::runtime_error("invalid order"); }\n    catch (const std::exception& error) { std::cout << error.what() << \'\\n\'; }\n}',
  'The exception is caught by a const reference to the polymorphic base class, avoiding a copy and preserving dynamic exception type behavior.'),
 ('cpp','stl-containers-iterators-and-algorithms'): (
  '#include <algorithm>\n#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> scores{4, 1, 3};\n    std::sort(scores.begin(), scores.end());\n    for (int score : scores) std::cout << score << \' \' ;\n}',
  'The algorithm operates on the iterator half-open range `[begin, end)`. The vector owns its elements; iterator validity must be reconsidered after structural modification.'),
 ('csharp','classes-structs-records-and-interfaces'): (
  'public interface ITotal { decimal Total { get; } }\npublic sealed class Invoice : ITotal {\n    public decimal Total { get; }\n    public Invoice(decimal total) => Total = total;\n}',
  'The class implements an interface contract. The example uses reference-type identity; it is distinct from a value-type struct or a record declaration.'),
 ('csharp','compilation-project-model-and-net-runtime'): (
  '<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <TargetFramework>net10.0</TargetFramework>\n    <Nullable>enable</Nullable>\n  </PropertyGroup>\n</Project>',
  'This is an SDK-style project file, not C# source. The target framework and compiler language version are related but separate settings.'),
 ('csharp','control-flow-methods-and-parameters'): (
  'static decimal ApplyDiscount(decimal total, decimal rate)\n{\n    if (total < 0m || rate is < 0m or > 1m)\n        throw new ArgumentOutOfRangeException();\n    return total * (1m - rate);\n}',
  'The relational pattern validates the discount range before arithmetic. Decimal is selected for decimal financial calculations; this does not replace domain validation.'),
 ('csharp','delegates-events-and-lambda-expressions'): (
  'Func<int, int> square = value => value * value;\nConsole.WriteLine(square(6));',
  'The lambda is converted to a compatible delegate type. A delegate instance can encapsulate a callable target and captured state.'),
 ('csharp','exceptions-resource-disposal-and-using'): (
  'try\n{\n    using var reader = File.OpenText("notes.txt");\n    Console.WriteLine(reader.ReadLine());\n}\ncatch (IOException error)\n{\n    Console.Error.WriteLine(error.GetType().Name);\n}',
  'The using declaration ensures disposal when scope exits; the IOException is handled separately. The example requires a readable file and the relevant System.IO namespace.'),
 ('csharp','generics-collections-and-linq'): (
  'static T? FindFirst<T>(IEnumerable<T> values, Predicate<T> match)\n{\n    foreach (var value in values)\n        if (match(value)) return value;\n    return default;\n}',
  'The generic method preserves the element type and returns the first match. A nullable annotation does not encode whether `default` is a valid domain value for every T.'),
 ('csharp','garbage-collection-spans-and-memory'): (
  'Span<int> window = stackalloc int[3];\nwindow[0] = 4;\nwindow[1] = 5;\nwindow[2] = 6;\nConsole.WriteLine(window[1]);',
  'Span<T> is a stack-only view over contiguous memory; its lifetime restrictions prevent it from escaping to an ordinary heap object. It is not itself a garbage collector.'),
 ('dart','collections-records-and-iterables'): (
  'void main() {\n  final (String name, int score) result = ("Ada", 9);\n  print("${result.$1}: ${result.$2}");\n}',
  'A record is a fixed-shape, immutable aggregate with positional or named fields; it differs from a growable List.'),
 ('dart','dart-sdk-project-structure-and-execution'): (
  'import "dart:io";\n\nvoid main() {\n  print(Platform.operatingSystem);\n}',
  '`dart:io` is a Dart SDK library for command-line and server environments; it is not available in every compilation target, such as browser JavaScript.'),
 ('dart','exceptions-and-asynchronous-errors'): (
  'Future<int> loadCount() async {\n  try {\n    return int.parse("not-a-number");\n  } on FormatException {\n    rethrow;\n  }\n}',
  'The async function completes with an error Future when the parsing exception is rethrown. Callers must await or otherwise observe that asynchronous error.'),
 ('go','packages-modules-and-dependency-management'): (
  'module example.com/codivara/billing\n\ngo 1.27\n\nrequire example.com/codivara/money v1.2.0',
  'This is go.mod metadata. The module path identifies the module; the go directive and dependency version affect compatibility and dependency selection.'),
 ('go','go-toolchain-workspace-and-package-structure'): (
  'package main\nimport "fmt"\nfunc main() {\n    fmt.Println("module entry point")\n}',
  'The executable command package is named `main`; a normal library package is imported by its module path and is not itself an executable entry point.'),
 ('go','interfaces-and-type-assertions'): (
  'package main\nimport "fmt"\ntype Stringer interface { String() string }\ntype Invoice struct{ ID int }\nfunc (i Invoice) String() string { return fmt.Sprint("invoice:", i.ID) }\nfunc main() { var value Stringer = Invoice{ID: 7}; fmt.Println(value.String()) }',
  'The method set of Invoice satisfies Stringer implicitly. Assignment to the interface stores a concrete value and its dynamic type.'),
 ('go','testing-profiling-and-tooling'): (
  'package billing\n\nfunc Add(a, b int) int { return a + b }\n\n// In billing_test.go:\n// func TestAdd(t *testing.T) { if Add(2, 3) != 5 { t.Fatal("wrong total") } }',
  'The test portion belongs in a `_test.go` file in the same package. It is an annotated fragment until the imports and test file are supplied.'),
 ('java','garbage-collection-and-performance-tuning'): (
  'List<String> labels = new ArrayList<>();\nlabels.add("active");\nlong start = System.nanoTime();\nfor (int i = 0; i < 1_000; i++) labels.size();\nlong elapsedNanos = System.nanoTime() - start;\nSystem.out.println(labels.size() + ":" + (elapsedNanos >= 0));',
  'The timer is only a measurement sketch, not a benchmark. Use a harness such as JMH, warm up the JVM and control measurement conditions before drawing performance conclusions.'),
 ('javascript','values-types-coercion-and-equality'): (
  'console.log(Number("5") === 5);\nconsole.log(Number.isNaN(Number("five")));\nconsole.log(null == undefined);\nconsole.log(null === undefined);',
  'The snippet contrasts explicit numeric conversion, NaN detection and loose versus strict equality. Avoid coercive equality in domain logic unless its exact rule is intentional.'),
 ('javascript','functions-closures-and-lexical-this'): (
  'function makeCounter() {\n  let count = 0;\n  return () => ++count;\n}\nconst next = makeCounter();\nconsole.log(next(), next());',
  'The returned arrow function closes over the lexical binding `count`; calls share that state through the closure.'),
 ('kotlin','classes-objects-data-classes-and-inheritance'): (
  'open class Account(val id: String)\nclass SavingsAccount(id: String, val rate: Double) : Account(id)\nval account: Account = SavingsAccount("A-1", 0.02)',
  'Kotlin classes are final by default; `open` explicitly permits inheritance. The base-typed variable refers to a SavingsAccount instance.'),
 ('kotlin','collections-sequences-and-higher-order-functions'): (
  'val result = sequenceOf(1, 2, 3, 4)\n    .filter { it % 2 == 0 }\n    .map { it * it }\n    .toList()\nprintln(result)',
  'A Sequence pipeline is lazy until the terminal `toList` operation; it can reduce intermediate collection allocation for suitable workloads.'),
 ('kotlin','exceptions-scope-functions-and-dsls'): (
  'fun parsePort(raw: String): Int = raw.toIntOrNull()\n    ?.takeIf { it in 1..65535 }\n    ?: throw IllegalArgumentException("invalid port")',
  'This example combines nullable conversion and a domain range check. A successful integer parse is not enough to establish that a port is valid.'),
 ('php','arrays-strings-and-common-library-functions'): (
  '<?php\n$values = [3, 1, 3];\n$unique = array_values(array_unique($values));\necho implode(",", $unique), PHP_EOL;',
  '`array_unique` removes duplicate values while preserving keys; `array_values` reindexes the result for a packed list.'),
 ('php','opcache-performance-and-deployment-concerns'): (
  '<?php\n$enabled = function_exists("opcache_get_status") ? opcache_get_status(false) : false;\nvar_export(is_array($enabled));\n',
  'OPcache is an optional runtime extension and its availability/configuration is deployment-specific. Do not infer cache effectiveness from a single status call.'),
 ('php','types-union-types-and-static-analysis'): (
  '<?php\ndeclare(strict_types=1);\nfunction formatId(int|string $id): string {\n    return (string) $id;\n}\necho formatId(42), PHP_EOL;\n',
  'The union accepts either int or string. Strict typing affects scalar coercion at call boundaries; it does not make PHP a fully static type system.'),
 ('ruby','objects-literals-variables-and-expressions'): (
  'state = :queued\nlabel = "queued"\nputs state == label\nputs state.to_s == label',
  'A Symbol and a String are different objects/types even when their textual representation matches.'),
 ('ruby','arrays-hashes-ranges-and-enumerables'): (
  'prices = {"book" => 12, "pen" => 3}\nselected = prices.select { |_name, price| price >= 5 }\nputs selected.keys.join(",")',
  'Hash#select returns a new hash containing entries accepted by the block; enumeration preserves the hash insertion order in supported Ruby versions.'),
 ('ruby','classes-modules-and-mixins'): (
  'module Auditable\n  def audit_label = "recorded"\nend\nclass Invoice\n  include Auditable\nend\nputs Invoice.new.audit_label',
  'Including a module adds its instance methods to the class lookup chain; it is composition of behavior rather than class inheritance.'),
 ('ruby','inheritance-method-lookup-and-visibility'): (
  'class BasePrice\n  def total = 10\nend\nclass DiscountedPrice < BasePrice\n  def total = super - 2\nend\nputs DiscountedPrice.new.total',
  '`super` continues method lookup from the current method context. Visibility and lookup order should be considered when modules and subclasses are combined.'),
 ('ruby','gems-bundler-and-project-structure'): (
  '# Gemfile:\n# source "https://rubygems.org"\n# gem "rake", "~> 13.2"\n\n# Run `bundle install`, then use `bundle exec rake` to run within the resolved bundle.',
  'This is a project workflow fragment, not a standalone Ruby program. Commit the lockfile for applications so dependency resolution is reproducible.'),
 ('ruby','blocks-procs-lambdas-and-closures'): (
  'def apply_twice(value)\n  yield(value) + yield(value)\nend\nputs apply_twice(3) { |number| number * 2 }',
  'The block is passed implicitly to the method and invoked with `yield`; it is not automatically stored as a Proc object.'),
 ('ruby','ruby-installation-irb-and-script-execution'): (
  '#!/usr/bin/env ruby\nputs RUBY_VERSION\n',
  'The shebang selects the interpreter through the operating system environment; `RUBY_VERSION` reports the running interpreter version.'),
 ('rust','ownership-moves-and-borrowing'): (
  'fn byte_length(text: &String) -> usize { text.len() }\nfn main() {\n    let title = String::from("Codivara");\n    println!("{}", byte_length(&title));\n    println!("{title}");\n}',
  'The function borrows the String through a shared reference and does not take ownership; the owner remains usable after the call.'),
 ('rust','toolchain-cargo-and-crate-structure'): (
  '[package]\nname = "codivara-lab"\nversion = "0.1.0"\nedition = "2024"\n\n[dependencies]\n',
  'This is Cargo.toml package metadata, not Rust source. The lockfile and exact rustc/Cargo versions are part of reproducibility for applications.'),
 ('swift','control-flow-functions-and-closures'): (
  'func makeMultiplier(_ factor: Int) -> (Int) -> Int {\n    return { value in value * factor }\n}\nlet triple = makeMultiplier(3)\nprint(triple(7))',
  'The returned closure captures `factor` from its lexical context; the function type describes the input and output relationship.'),
 ('swift','protocols-extensions-and-protocol-oriented-design'): (
  'protocol IdentifiableOrder { var id: String { get } }\nextension IdentifiableOrder {\n    func label() -> String { "order:\\(id)" }\n}\nstruct Order: IdentifiableOrder { let id: String }\nprint(Order(id: "A-1").label())',
  'The protocol specifies a requirement and the extension provides a default method. The conforming value type supplies the required property.'),
 ('typescript','functions-object-types-and-arrays'): (
  'type Line = { sku: string; quantity: number };\nfunction total(lines: readonly Line[]): number {\n  return lines.reduce((sum, line) => sum + line.quantity, 0);\n}',
  'The readonly array prevents mutation through this parameter type. It does not make the underlying JavaScript array immutable at runtime.'),
 ('typescript','everyday-types-and-type-inference'): (
  'const retryLimit = 3;\nconst label = "ready";\nconst isReady = label === "ready";\nconsole.log(retryLimit, isReady);',
  'TypeScript infers literal and primitive types from declarations according to context and widening rules; `const` does not universally imply a literal type for every nested value.'),
 ('typescript','interfaces-type-aliases-and-structural-typing'): (
  'interface HasId { id: string }\ntype HasName = { name: string };\nconst user: HasId & HasName = { id: "u-1", name: "Ada" };',
  'TypeScript checks compatibility structurally. An intersection combines required members; it does not create nominal runtime identity.'),
 ('typescript','generics-and-reusable-type-safe-apis'): (
  'function pair<T, U>(left: T, right: U): [T, U] {\n  return [left, right];\n}\nconst item = pair("order", 7);',
  'The type parameters preserve the relationship between each argument and tuple position without using `any`.'),
 ('typescript','conditional-mapped-and-template-literal-types'): (
  'type ApiResult<T> = T extends Error ? { ok: false; error: T } : { ok: true; value: T };\ntype UserResult = ApiResult<{ id: string }>;\ntype ErrorResult = ApiResult<Error>;',
  'The conditional type selects a result shape based on the type argument. Distribution over unions and `never` require deliberate review in advanced cases.'),
 ('typescript','utility-types-and-type-level-programming'): (
  'type User = { id: string; email: string; displayName?: string };\ntype UserPatch = Partial<Pick<User, "email" | "displayName">>;\nconst patch: UserPatch = { email: "ada@example.test" };',
  '`Pick` selects a subset of keys and `Partial` makes those properties optional. Neither operation validates a runtime object.'),
 ('typescript','modules-declaration-files-and-module-resolution'): (
  'export type InvoiceId = string & { readonly __brand: "InvoiceId" };\nexport function invoiceId(value: string): InvoiceId {\n  return value as InvoiceId;\n}',
  'This declaration exports a type and a value from an ES module. The assertion is a compile-time trust boundary and must follow real runtime validation.'),
})

CATEGORY_STEPS = {
 'tooling': [
  'Inspect the source file, project manifest and declared language/toolchain version; record which part is language syntax and which part belongs to the build or host tool.',
  'Run the documented compile/build command in a clean project directory and inspect the generated artifact or runtime entry point.',
  'Repeat from a second working directory to expose hidden path assumptions, undeclared dependencies or environment coupling.',
  'Introduce one deliberate configuration or dependency failure and record the diagnostic without suppressing it.',
  'Restore the intended configuration and verify the artifact starts through the documented entry point.' ],
 'control': [
  'Write down the type and value of each operand before evaluation; identify conversions and the language-defined precedence/short-circuit rules.',
  'Trace the selected branch and the state changes in evaluation order; remove any dependency on unspecified ordering.',
  'Test the smallest valid value, the boundary value and a value outside the accepted domain.',
  'Add a case where a short-circuit or conversion changes the result, then explain why.',
  'Turn the observed rule into an assertion so a future refactor cannot silently change it.' ],
 'functions': [
  'Define the input contract, return contract and side effects before writing the function or callback.',
  'Implement the smallest function that demonstrates the topic and annotate captured state, parameter passing or callback type where relevant.',
  'Call it with a normal input and record the return value and state changes.',
  'Add empty, invalid and repeated-call cases; verify whether the function mutates, throws, returns an error value or retains captured state.',
  'Add a focused test for the contract rather than testing implementation details.' ],
 'collections': [
  'Choose the collection/view from its required ordering, uniqueness, key semantics and mutability; state whether iteration materializes data.',
  'Insert a normal set of values and exercise the exact lookup, traversal or transformation from the topic.',
  'Repeat with an empty collection, a duplicate key/value and a boundary-size input.',
  'Mutate the source after deriving a view/copy and observe whether the derived value changes.',
  'Document the expected complexity and iterator invalidation/ownership rules only after checking the selected implementation contract.' ],
 'objects': [
  'Identify the type contract, instance state, construction path and dispatch rule involved in the topic.',
  'Create a minimal implementation with one normal instance and one alternate implementation or state.',
  'Exercise the operation through the declared base type/interface/protocol where applicable.',
  'Test invalid construction, subclass/override behavior or resource cleanup as appropriate to the topic.',
  'Explain when composition, value types or an interface is preferable to adding another inheritance layer.' ],
 'errors': [
  'List the failure conditions and decide whether each is represented by an exception, result/option, error value, null state or database condition.',
  'Implement the success path and check the failure discriminator before using the result.',
  'Exercise malformed input, missing data and one downstream failure.',
  'Verify that cleanup runs and that the original failure context is not discarded.',
  'Write assertions for both success and failure paths; do not replace a meaningful error with a success-shaped default.' ],
 'concurrency': [
  'Identify the scheduler, unit of concurrency, shared state and cancellation/termination owner.',
  'Implement one small task and collect its result through the language-supported coordination primitive.',
  'Run with multiple tasks and check that every result is accounted for without assuming completion order.',
  'Add cancellation, timeout or worker failure and verify cleanup and bounded resource use.',
  'Explain which synchronization guarantee prevents a race; do not infer it merely from observed timing.' ],
 'memory': [
  'Draw the ownership/aliasing relationships and mark the lifetime of every pointer, reference, buffer or resource.',
  'Implement the smallest safe acquisition/use/release path for the topic.',
  'Test an empty/boundary buffer and an early-return or error path.',
  'Use the language’s checked APIs or diagnostics to detect an invalid lifetime, bound or alignment assumption.',
  'State which guarantees come from the language and which depend on the compiler, runtime or operating system.' ],
 'types': [
  'State the intended input/output types and the invariant the type system should preserve.',
  'Implement a minimal generic/union/inferred/nullable example that exercises the topic.',
  'Add a valid value and a value that should be rejected at compile time or at a runtime validation boundary.',
  'Inspect the inferred/instantiated type and explain the relevant variance, erasure or narrowing rule.',
  'Keep runtime validation for untrusted data; a static type declaration is not a substitute for checking external input.' ],
 'modules': [
  'Separate source-level names, package/module identity and runtime loading or dependency resolution.',
  'Create a small producer module/package and import it using the documented project configuration.',
  'Run from the project root and from a different working directory to reveal resolution assumptions.',
  'Test a missing/ambiguous dependency or visibility violation and preserve the resulting diagnostic.',
  'Pin dependency versions and keep import-time side effects out of reusable module initialization.' ],
 'sql': [
  'Create a minimal MySQL 8.4 schema and insert representative rows; use only the declared MySQL dialect in this lab.',
  'Run the topic query/statement against the fixture and inspect the exact row set or database state change.',
  'Add NULL, duplicate, unmatched and boundary rows to expose the relevant SQL semantics.',
  'For mutations, use a transaction and verify affected-row counts; for query plans, compare EXPLAIN output before drawing performance conclusions.',
  'Repeat after resetting the fixture so the test is reproducible and does not depend on prior database state.' ],
 'fundamentals': [
  'Write the behavior as an invariant before choosing syntax.',
  'Build the smallest example that expresses the invariant and state the host/runtime assumptions.',
  'Trace one ordinary input from start to finish.',
  'Change one input to trigger the most important boundary or failure behavior.',
  'Summarize what is guaranteed and what must be verified in the concrete toolchain.' ],
}

CATEGORY_MISCONCEPTIONS = {
 'tooling': ['Assuming the compiler, interpreter, build tool and runtime are interchangeable.', 'Assuming a successful local build proves reproducibility on a clean machine.', 'Treating a tool-specific option as a language guarantee.'],
 'control': ['Assuming precedence removes the need for parentheses in code with side effects.', 'Assuming all operands are evaluated when a language defines short-circuit evaluation.', 'Ignoring implicit conversions and boundary overflow/precision behavior.'],
 'functions': ['Assuming parameter passing or closure capture works the same across languages.', 'Ignoring lifetime and mutation of captured/shared values.', 'Treating an exception or callback failure as impossible because the happy path works.'],
 'collections': ['Assuming every collection preserves insertion order or permits duplicates.', 'Confusing a view/iterator with a snapshot or copy.', 'Ignoring empty input and mutation/iterator invalidation rules.'],
 'objects': ['Assuming a value type and a reference type have identical copy/identity behavior.', 'Assuming inheritance is always preferable to composition.', 'Ignoring initialization, dispatch or resource-lifetime rules.'],
 'errors': ['Treating absence, invalid input and infrastructure failure as one condition.', 'Catching or suppressing errors without preserving context.', 'Assuming cleanup occurs unless the language construct guarantees it.'],
 'concurrency': ['Equating asynchronous execution with parallel execution.', 'Assuming task completion order or shared-state visibility without a synchronization guarantee.', 'Forgetting cancellation, backpressure and resource limits.'],
 'memory': ['Assuming a pointer/reference is valid for as long as its variable remains in scope.', 'Assuming garbage collection or RAII makes every resource lifecycle automatic.', 'Ignoring aliasing, bounds, alignment or early-error cleanup.'],
 'types': ['Assuming a static type annotation validates untrusted runtime input.', 'Ignoring inference, variance or conversion boundaries.', 'Treating compiler acceptance as proof of business-invariant correctness.'],
 'modules': ['Confusing a language module/namespace with a package manager or runtime loader.', 'Relying on the current working directory or undeclared global dependencies.', 'Adding expensive side effects to module initialization.'],
 'sql': ['Assuming SQL result order without ORDER BY.', 'Using `= NULL` instead of IS NULL or IS NOT NULL.', 'Assuming MySQL-specific syntax, isolation or optimizer behavior is portable across database engines.'],
 'fundamentals': ['Applying rules from a neighboring language without checking this language’s specification.', 'Omitting version and host assumptions.', 'Inferring expected output without executing the exact example.'],
}

# Topic-specific SQL fixtures and queries; MySQL 8.4 syntax is intentional.
SQL_SAMPLES = {
 'relational-model-tables-and-sql-dialects': "CREATE TEMPORARY TABLE customer (customer_id BIGINT PRIMARY KEY, email VARCHAR(200) NOT NULL UNIQUE);\nINSERT INTO customer VALUES (1, 'ada@example.test');\nSELECT customer_id, email FROM customer;",
 'select-projection-filtering-and-ordering': "CREATE TEMPORARY TABLE orders (order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL, total DECIMAL(10,2) NOT NULL);\nINSERT INTO orders VALUES (1, 7, 19.50), (2, 8, 5.00), (3, 7, 30.00);\nSELECT order_id, total FROM orders WHERE total >= 10 ORDER BY total DESC, order_id;",
 'null-semantics-and-three-valued-logic': "CREATE TEMPORARY TABLE shipment (order_id BIGINT PRIMARY KEY, shipped_at DATETIME NULL);\nINSERT INTO shipment VALUES (1, NULL), (2, '2026-01-01 10:00:00');\nSELECT order_id, shipped_at IS NULL AS not_shipped FROM shipment WHERE shipped_at IS NULL OR shipped_at >= '2026-01-01';",
 'joins-set-operations-and-relationships': "CREATE TEMPORARY TABLE customer (id INT PRIMARY KEY, name VARCHAR(30));\nCREATE TEMPORARY TABLE orders (id INT PRIMARY KEY, customer_id INT NULL);\nINSERT INTO customer VALUES (1, 'Ada'), (2, 'Lin');\nINSERT INTO orders VALUES (10, 1);\nSELECT c.name, o.id FROM customer AS c LEFT JOIN orders AS o ON o.customer_id = c.id ORDER BY c.id;",
 'aggregate-functions-group-by-and-having': "CREATE TEMPORARY TABLE orders (customer_id INT, total DECIMAL(10,2));\nINSERT INTO orders VALUES (1, 10.00), (1, 15.00), (2, 4.00);\nSELECT customer_id, SUM(total) AS spend FROM orders GROUP BY customer_id HAVING SUM(total) >= 10 ORDER BY customer_id;",
 'subqueries-ctes-and-recursive-queries': "WITH RECURSIVE sequence_numbers(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM sequence_numbers WHERE n < 5) SELECT n FROM sequence_numbers ORDER BY n;",
 'insert-update-delete-and-merge': "CREATE TEMPORARY TABLE inventory (sku VARCHAR(20) PRIMARY KEY, quantity INT NOT NULL);\nINSERT INTO inventory VALUES ('A-1', 5);\nUPDATE inventory SET quantity = quantity - 1 WHERE sku = 'A-1' AND quantity > 0;\nSELECT sku, quantity FROM inventory;",
 'constraints-keys-and-data-integrity': "CREATE TEMPORARY TABLE account (account_id BIGINT PRIMARY KEY, email VARCHAR(200) NOT NULL UNIQUE, balance DECIMAL(12,2) NOT NULL CHECK (balance >= 0));\nINSERT INTO account VALUES (1, 'ada@example.test', 0.00);\nSELECT account_id, balance FROM account;",
 'transactions-isolation-and-locking': "CREATE TEMPORARY TABLE wallet (id INT PRIMARY KEY, balance DECIMAL(10,2) NOT NULL);\nINSERT INTO wallet VALUES (1, 100.00);\nSTART TRANSACTION;\nSELECT balance FROM wallet WHERE id = 1 FOR UPDATE;\nUPDATE wallet SET balance = balance - 10.00 WHERE id = 1 AND balance >= 10.00;\nCOMMIT;\nSELECT balance FROM wallet WHERE id = 1;",
 'indexes-query-plans-and-optimization': "CREATE TEMPORARY TABLE orders (id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL, created_at DATETIME NOT NULL, KEY idx_orders_customer_created (customer_id, created_at));\nINSERT INTO orders VALUES (1, 7, '2026-01-01 10:00:00');\nEXPLAIN SELECT id FROM orders WHERE customer_id = 7 ORDER BY created_at;",
 'views-procedures-triggers-and-functions': "-- Run only in a disposable MySQL 8.4 schema; the demo objects are deliberately cleaned up.\nDROP VIEW IF EXISTS codivara_demo_customer_totals;\nDROP TABLE IF EXISTS codivara_demo_orders;\nCREATE TABLE codivara_demo_orders (customer_id INT NOT NULL, total DECIMAL(10,2) NOT NULL);\nINSERT INTO codivara_demo_orders VALUES (1, 12.00), (1, 8.00);\nCREATE OR REPLACE VIEW codivara_demo_customer_totals AS SELECT customer_id, SUM(total) AS total FROM codivara_demo_orders GROUP BY customer_id;\nSELECT customer_id, total FROM codivara_demo_customer_totals;\nDROP VIEW codivara_demo_customer_totals;\nDROP TABLE codivara_demo_orders;",
 'window-functions-and-analytical-queries': "CREATE TEMPORARY TABLE sales (seller_id INT, sale_id INT, amount DECIMAL(10,2));\nINSERT INTO sales VALUES (1, 10, 5.00), (1, 11, 8.00), (2, 12, 7.00);\nSELECT seller_id, sale_id, amount, ROW_NUMBER() OVER (PARTITION BY seller_id ORDER BY amount DESC, sale_id) AS seller_rank FROM sales ORDER BY seller_id, seller_rank;",
}

# Additional topic-specific snippets for hosts/features that the category sample cannot represent.
# Snippets remain unverified and keep Code verification pending in every generated record.

def sql_quote(value): return base.q(value)

def source_data(lang, topic):
    L=base.LANG[lang]
    return L['source'], L['source_title'], L['source_version'], L['tool']

def sample_for(topic):
    lang=topic['language']; slug=topic['slug']; L=base.LANG[lang]
    if lang=='sql':
        return SQL_SAMPLES[slug], 'The statement is a MySQL 8.4 candidate example. Confirm it on a clean MySQL 8.4 instance and record actual rows/diagnostics before attaching execution evidence.'
    if (lang,slug) in SPECIAL:
        return SPECIAL[(lang,slug)]
    cat=base.category(topic['title'],lang)
    return base.EXAMPLES[lang].get(cat,base.EXAMPLES[lang]['fundamentals'])

def source_boundary(lang, slug):
    if lang=='javascript' and slug=='browser-apis-and-dom-host-environment':
        return 'Browser DOM/Web API behavior is host-defined; do not attribute `document`, event propagation or rendering behavior to ECMAScript itself.'
    if lang=='javascript' and slug=='node-js-apis-and-runtime-host-environment':
        return 'Node.js APIs are runtime-host facilities. Pin the Node.js major and verify ESM/CommonJS mode and filesystem permissions.'
    if lang=='sql':
        return 'MySQL 8.4 is the example dialect. Validate transaction isolation, DDL behavior, constraints and optimizer output on the exact server patch; do not generalize to other engines.'
    if lang=='c':
        return 'C17 is the portable baseline. Integer ranges, object representations and implementation-defined behavior must be checked against the target implementation; do not use a public draft as a substitute for the published ISO text.'
    if lang=='cpp':
        return 'C++20 is the baseline. The public Eel draft is a working draft mirror, not the published ISO standard; reviewers must check the published edition and applicable defect reports.'
    if lang=='csharp':
        return 'C# language version and target .NET runtime are separate. Pin both, and distinguish language rules from BCL and runtime behavior.'
    if lang=='typescript':
        return 'TypeScript checks are compile-time only. Runtime values from JSON, JavaScript or external APIs still require validation; pin `tsc`, module mode and ECMAScript target.'
    if lang=='kotlin':
        return 'Kotlin common-language semantics and JVM/JS/Native platform behavior are not interchangeable. State the compiler, language version and target for each example.'
    if lang=='swift':
        return 'Separate Swift language features from Foundation and Apple-platform APIs. Ownership syntax and concurrency diagnostics depend on the selected Swift compiler/language mode.'
    if lang=='ruby':
        return 'State CRuby/MRI or another implementation and exact patch release where behavior relies on VM scheduling, object representation or native extensions.'
    if lang=='dart':
        return 'Dart language semantics are distinct from Flutter APIs. Pin Dart SDK and execution target; isolate scheduling and platform interop must be verified on that target.'
    if lang=='rust':
        return 'Pin rustc, Cargo and the Rust 2024 edition. The stable Reference changes with releases; verify any edition-sensitive syntax against the pinned toolchain.'
    if lang=='go':
        return 'Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.'
    if lang=='php':
        return 'Pin PHP patch release, SAPI and required extensions. Web-server, session and PDO behavior is not identical to CLI behavior.'
    return f'Pin the {base.LANG[lang]["tool"]} release and target; distinguish language guarantees from library and host behavior.'

def steps_for(cat, title):
    steps=CATEGORY_STEPS.get(cat,CATEGORY_STEPS['fundamentals'])
    return '\n'.join(f'{i}. {s}' for i,s in enumerate(steps,1))

def make_records():
    all_topics=base.extract_topics(); result=[]
    for t in all_topics:
        lang=t['language']
        if lang=='python': continue
        L=base.LANG[lang]; cat=base.category(t['title'],lang)
        code, code_note=sample_for(t)
        source, source_title, version, tool=source_data(lang,t)
        core=L['notes'][t['sort']-1]
        boundary=source_boundary(lang,t['slug'])
        misconceptions=CATEGORY_MISCONCEPTIONS.get(cat,CATEGORY_MISCONCEPTIONS['fundamentals'])
        common='\n'.join('- '+x for x in misconceptions)
        best='\n'.join([
            f'- Pin {tool} and record the complete version/build mode before comparing behavior.',
            '- Add normal, boundary and invalid-input tests that isolate the rule being taught.',
            '- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.',
            '- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.'
        ])
        summary=f'{t["title"]} in {L["name"]}: a topic-specific draft explaining the core contract, key trade-offs, failure boundaries and practical verification plan.'
        ref_md=(f'# {t["title"]} in {L["name"]}\n\n'
          f'## Concept and motivation\n{core}\n\n'
          f'## Design and reasoning model\n{base.CATEGORY_GUIDE[cat]}\n\n'
          f'## Worked starting example\n```{lang}\n{code}\n```\n\n'
          f'{code_note}\n\n'
          f'## Boundary conditions for this topic\n{boundary}\n\n'
          f'Before treating this example as a complete treatment, extend it to cover the exact feature named by the topic, including one valid case, one boundary case and one failure/invalid case. The snippet is illustrative and its output has not been asserted.\n\n'
          f'## Common misconceptions\n{common}\n\n'
          f'## Engineering checklist\n{best}\n\n'
          f'## Source research target\nPrimary documentation: [{source_title}]({source}). The exact normative chapter, clause or API entry for this topic has **not yet been checked**. Record the exact page/section, edition, access date and licensing/attribution review before requesting source approval. For a language standard that is not freely available, do not describe a draft mirror or secondary reference as the published normative edition.\n')
        ref_md += (f'\n---\nStatus: DRAFT\nLanguage: {L["name"]}\nVersion baseline: {version}\nPrimary source: {source}\nTopic section to verify: {t["title"]} — exact clause/API entry not yet verified\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\n')
        digest=hashlib.sha256(code.encode('utf-8')).hexdigest()
        ref_explanation=f'{core} The sample is a starting point; the exact rule and its boundary cases must be checked against the cited primary source and the pinned {tool} version.'
        result.append({'language':lang,'language_name':L['name'],'topic':t['slug'],'topic_title':t['title'],'kind':'REFERENCE','title':f'{t["title"]} — {L["name"]} reference','slug':t['slug']+'-reference','summary':summary,'markdown':ref_md,'code_language':L['name'],'version':version,'code':code,'code_hash':digest,'explanation':ref_explanation,'common':common,'best':best,'source':source,'source_title':source_title,'source_version':version,'source_section_hint':'EXACT_SECTION_RESEARCH_PENDING: '+t['title']})

        prerequisites={
          'tooling':'A working compiler/interpreter or database client for the pinned toolchain, plus a clean project directory.',
          'sql':'An isolated, disposable MySQL 8.4 schema. Some labs create temporary fixtures; the view lab also creates and drops explicitly named codivara_demo_* objects. Never run these labs in a production schema.',
          'concurrency':'Basic familiarity with functions and the selected runtime’s task/thread model.',
          'memory':'Basic familiarity with the language’s types, references/pointers and resource lifecycle.',
          'types':'Familiarity with declarations and the compile/type-check workflow.',
          'modules':'A small project with the selected package/module system available.',
        }.get(cat,'The companion reference for this topic and the pinned language toolchain.')
        tut_md=(f'# Practical lab: {t["title"]} in {L["name"]}\n\n'
          f'## Measurable outcome\nDemonstrate the central contract of **{t["title"]}** in a minimal, reproducible {L["name"]} project, then explain one boundary that can change correctness.\n\n'
          f'## Prerequisites\n{prerequisites}\n\n'
          f'## Starter example\n```{lang}\n{code}\n```\n\n'
          f'{code_note}\n\n'
          f'## Guided investigation\n{steps_for(cat,t["title"])}\n\n'
          f'## Test matrix\n| Case | What to vary | Evidence to capture |\n|---|---|---|\n| Normal | A representative valid input/state | Actual result and exit status |\n| Boundary | Empty, minimum/maximum, duplicate, missing or cancellation case as relevant to this topic | Result, state and diagnostic |\n| Failure | Invalid value, unavailable dependency or deliberate error path | Failure mode, cleanup and preserved context |\n\n'
          f'## Extension exercise\nDesign a small **{t["title"]}** scenario from a realistic application. State the invariant first, implement the smallest solution, add automated assertions for all three test classes, and explain what would change under a different runtime/version or host. Do not invent expected output; record it only after a clean run.\n\n'
          f'## Verification record to attach\n- Exact source bytes and SHA-256\n- Pinned compiler/interpreter/database, patch version and flags\n- Exact command and clean environment description\n- stdout, stderr, exit code and output hash\n- Reviewer confirmation that the sample actually demonstrates this topic\n- Trusted-runner identity and passing result; a local subprocess is not sufficient for publication\n\n'
          f'## Source research target\n[{source_title}]({source}) — exact section for **{t["title"]}** must be identified and checked before this draft can enter source review.\n')
        tut_md += (f'\n---\nStatus: DRAFT\nLanguage: {L["name"]}\nVersion baseline: {version}\nPrimary source: {source}\nTopic section to verify: {t["title"]} — exact clause/API entry not yet verified\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\n')
        walk='\n'.join(CATEGORY_STEPS.get(cat,CATEGORY_STEPS['fundamentals']))
        exercise=f'Create a focused {L["name"]} exercise about {t["title"]}. Include a normal input, the topic’s most important boundary condition, and a failure case; assert observable behavior, explain the language-specific guarantee and record the pinned toolchain. Keep the exercise isolated from network and external credentials.'
        result.append({'language':lang,'language_name':L['name'],'topic':t['slug'],'topic_title':t['title'],'kind':'TUTORIAL','title':f'{t["title"]} — practical {L["name"]} lab','slug':t['slug']+'-practical-lab','summary':summary,'markdown':tut_md,'code_language':L['name'],'version':version,'code':code,'code_hash':digest,'walkthrough':walk,'exercise':exercise,'difficulty':t['level'],'source':source,'source_title':source_title,'source_version':version,'source_section_hint':'EXACT_SECTION_RESEARCH_PENDING: '+t['title']})

        question=f'You are reviewing a {L["name"]} implementation that uses **{t["title"]}**. Explain the language/runtime contract, identify the most important boundary or failure mode, and describe a test that would distinguish a correct implementation from a plausible but incorrect one.'
        short=f'{core} A complete answer must also state the pinned version/host assumptions and identify the key boundary case for this topic.'
        detailed=(f'**Start with the guarantee.** {core}\n\n'
          f'**Apply it to a concrete design.** {base.CATEGORY_GUIDE[cat]}\n\n'
          f'**Expose the boundary.** {boundary} {misconceptions[0]} A technically strong answer distinguishes what the language or standard guarantees from what depends on a compiler, runtime, library, database engine or host platform.\n\n'
          f'**Show how you would verify it.** Use the companion lab as a starting point, add a normal case, the most relevant boundary case and a failure case, then run the exact sample with a pinned toolchain. Do not infer runtime output, timing, scheduling or memory layout from the source alone.')
        follow='\n'.join([
          f'1. Give a counterexample that looks correct but violates the {t["title"]} contract.',
          f'2. Which part of this behavior is guaranteed by {L["name"]}, and which part depends on its runtime, standard library or host?',
          f'3. What boundary or failure test would catch the most likely production defect?',
          f'4. How does this topic interact with error handling, resource lifetime or API compatibility?',
          f'5. Which measurements or toolchain evidence would be required before making a performance or portability claim?'])
        intent=f'Assesses whether the candidate can reason precisely about {t["title"]} in {L["name"]}, state the correct version/host boundary, identify a realistic failure mode, and propose evidence-based tests rather than reciting a generic definition.'
        interview_md=(f'# {t["title"]} — {L["name"]} interview\n\n## Interview question\n{question}\n\n## Short answer\n{short}\n\n## Detailed answer\n{detailed}\n\n## Follow-up questions\n{follow}\n\n## Interviewer intent\n{intent}\n\n---\nStatus: DRAFT\nLanguage: {L["name"]}\nVersion baseline: {version}\nPrimary source: {source}\nTopic section to verify: {t["title"]} — exact clause/API entry not yet verified\nEditorial review: PENDING_INDEPENDENT_REVIEW\n')
        result.append({'language':lang,'language_name':L['name'],'topic':t['slug'],'topic_title':t['title'],'kind':'INTERVIEW','title':f'{t["title"]} — {L["name"]} interview','slug':t['slug']+'-interview','summary':summary,'markdown':interview_md,'question':question,'short':short,'detailed':detailed,'follow':follow,'intent':intent,'difficulty':t['level'],'source':source,'source_title':source_title,'source_version':version,'source_section_hint':'EXACT_SECTION_RESEARCH_PENDING: '+t['title']})
    return result

def build_sql(records):
    lines = [
        '-- Codivara V38: substantive DRAFT content revision for 14 non-Python tracks.',
        '-- UPDATE-only: stable IDs/slugs and all existing relations are preserved.',
        '-- Every row remains DRAFT; source sections, independent review and trusted-runner execution remain pending.',
        '-- Apply only through Flyway after clean V36/V37 MySQL 8.4 validation and backup of any representative existing database.',
        'SET NAMES utf8mb4;',
        ''
    ]
    for r in records:
        lang = sql_quote(r['language'])
        topic = sql_quote(r['topic'])
        slug = sql_quote(r['slug'])
        if r['kind'] == 'REFERENCE':
            table, ctype = 'language_reference_articles', 'REFERENCE'
            lines.extend([
                'UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id',
                f"SET x.title={sql_quote(r['title'])}, x.summary={sql_quote(r['summary'])}, x.content_markdown={sql_quote(r['markdown'])},",
                f"    x.code_language={sql_quote(r['code_language'])}, x.language_version={sql_quote(base.DB_LANGUAGE_VERSIONS[r['language']])}, x.code_example={sql_quote(r['code'])}, x.expected_output=NULL,",
                f"    x.explanation={sql_quote(r['explanation'])}, x.common_mistakes={sql_quote(r['common'])}, x.best_practices={sql_quote(r['best'])},",
                f"    x.official_source_url={sql_quote(r['source'])}, x.code_sha256={sql_quote(r['code_hash'])}, x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'",
                f"WHERE l.slug={lang} AND t.slug={topic} AND x.slug={slug} AND x.status='DRAFT' AND x.review_status='DRAFT';",
                ''
            ])
        elif r['kind'] == 'TUTORIAL':
            table, ctype = 'tutorials', 'TUTORIAL'
            lines.extend([
                'UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id',
                f"SET x.title={sql_quote(r['title'])}, x.summary={sql_quote(r['summary'])}, x.difficulty={sql_quote(r['difficulty'])},",
                f"    x.estimated_minutes=40, x.prerequisites={sql_quote('Read the companion reference; use the pinned toolchain and a clean local fixture.')}, x.content_markdown={sql_quote(r['markdown'])},",
                f"    x.code_language={sql_quote(r['code_language'])}, x.language_version={sql_quote(base.DB_LANGUAGE_VERSIONS[r['language']])}, x.code_example={sql_quote(r['code'])}, x.expected_output=NULL,",
                f"    x.walkthrough={sql_quote(r['walkthrough'])}, x.project_exercise={sql_quote(r['exercise'])}, x.official_source_url={sql_quote(r['source'])},",
                f"    x.code_sha256={sql_quote(r['code_hash'])}, x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'",
                f"WHERE l.slug={lang} AND t.slug={topic} AND x.slug={slug} AND x.status='DRAFT' AND x.review_status='DRAFT';",
                ''
            ])
        else:
            table, ctype = 'interview_questions', 'INTERVIEW'
            lines.extend([
                'UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id',
                f"SET x.title={sql_quote(r['title'])}, x.question_text={sql_quote(r['question'])}, x.short_answer={sql_quote(r['short'])},",
                f"    x.detailed_answer={sql_quote(r['detailed'])}, x.difficulty={sql_quote(r['difficulty'])}, x.follow_up_questions={sql_quote(r['follow'])},",
                f"    x.interviewer_intent={sql_quote(r['intent'])}, x.official_source_url={sql_quote(r['source'])},",
                "    x.review_status='DRAFT', x.code_verification_status='NOT_APPLICABLE', x.status='DRAFT'",
                f"WHERE l.slug={lang} AND t.slug={topic} AND x.slug={slug} AND x.status='DRAFT' AND x.review_status='DRAFT';",
                ''
            ])
        content_id = f"(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug={lang}) AND slug={slug})"
        lines.extend([
            'UPDATE learning_content_sources s',
            f"SET s.source_section_hint={sql_quote(r['source_section_hint'])}, s.source_version={sql_quote(r['source_version'])},",
            "    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL",
            f"WHERE s.content_type={sql_quote(ctype)} AND s.content_id={content_id} AND s.source_url={sql_quote(r['source'])};",
            ''
        ])
    return '\n'.join(lines)


# V38 is immutable after application. Keep its historical baseline values here;
# V58 carries the later wording corrections as a forward-only data migration.
V38_VERSION_TEXT_UPDATES = (
    ("C17 baseline for portable examples; identify C23 features separately; compiler flags must be recorded", "C17 baseline; identify C23 features and compiler flags separately"),
    ("C++20 baseline for examples; identify C++23 additions and compiler support explicitly", "C++20 baseline; label C++23 features and compiler support"),
    ("C# 14 / .NET 10 baseline; pin LangVersion, target framework and SDK independently", "C# 14 / .NET 10; pin LangVersion, target framework and SDK"),
    ("Pin TypeScript compiler version, ECMAScript target and module mode for each verified example", "Pin TypeScript version, ECMAScript target and module mode"),
    ("Go 1.27 specification snapshot; verify exact compiler/toolchain and go directive before publishing", "Go 1.27 spec snapshot; pin compiler/toolchain and go directive"),
    ("Pin Kotlin compiler version and target platform (JVM, JS, Native or Multiplatform)", "Pin Kotlin compiler and target platform (JVM, JS, Native, Multiplatform)"),
    ("Pin Swift compiler version and Swift language mode; distinguish language from Apple frameworks", "Pin Swift compiler and language mode; separate Apple frameworks"),
    ("Ruby 4.0 documentation baseline; identify MRI or another implementation where relevant", "Ruby 4.0 docs; identify MRI or another implementation"),
    ("MySQL 8.4 dialect for executable examples; standard SQL and vendor-specific behavior must be labelled separately", "MySQL 8.4 dialect; label standard SQL and vendor-specific behavior separately"),
)

def build_v38_legacy_sql(records):
    sql = build_sql(records)
    for historical, current in V38_VERSION_TEXT_UPDATES:
        if current not in sql:
            raise ValueError(f'V38 generated SQL is missing current version text: {current}')
        sql = sql.replace(current, historical)
    return sql

def build_v58_sql():
    lines = [
        '-- V58: apply the post-V38 wording corrections as a forward-only data migration.',
        '-- V38 is restored to the exact checksum already recorded by existing databases.',
        'SET NAMES utf8mb4;',
        ''
    ]
    for historical, current in V38_VERSION_TEXT_UPDATES:
        old_q, new_q = sql_quote(historical), sql_quote(current)
        lines.append(f'UPDATE language_reference_articles SET content_markdown = REPLACE(content_markdown, {old_q}, {new_q}) WHERE LOCATE({old_q}, content_markdown) > 0;')
        lines.append(f'UPDATE tutorials SET content_markdown = REPLACE(content_markdown, {old_q}, {new_q}) WHERE LOCATE({old_q}, content_markdown) > 0;')
    lines.extend(['', 'UPDATE learning_content_sources', 'SET source_version = CASE source_version'])
    for historical, current in V38_VERSION_TEXT_UPDATES:
        lines.append(f'  WHEN {sql_quote(historical)} THEN {sql_quote(current)}')
    lines.extend(['  ELSE source_version', 'END', 'WHERE source_version IN ('])
    lines.append(',\n'.join(f'  {sql_quote(historical)}' for historical, _ in V38_VERSION_TEXT_UPDATES))
    lines.extend([');', ''])
    return '\n'.join(lines)

def write_files(records):
    for r in records:
      p=LIBRARY/r['language']/r['topic']
      name={'REFERENCE':'reference.md','TUTORIAL':'tutorial.md','INTERVIEW':'interview.md'}[r['kind']]
      (p/name).write_text(r['markdown'],encoding='utf-8')

def main():
    records=make_records()
    if len(records)!=504: raise SystemExit(f'Expected 504 records; got {len(records)}')
    # Refuse to overwrite a pre-existing V38 migration with different content.
    migration=MIGRATIONS/'V38__deepen_non_python_learning_tracks.sql'
    if migration.exists(): raise SystemExit('V38 migration already exists; inspect before replacing')
    migration.write_text(build_v38_legacy_sql(records),encoding='utf-8')
    write_files(records)
    catalogue=json.loads(CATALOGUE.read_text(encoding='utf-8'))
    for item in catalogue['languages']:
      if item['slug']=='python': continue
      item['contentRevisionStatus']='DRAFT_CONTENT_REVISED_SOURCE_SECTION_RESEARCH_PENDING'
      item['editorialReviewStatus']='PENDING_INDEPENDENT_REVIEW'
      item['trustedRunnerStatus']='PENDING_FOR_ALL_CODE_BEARING_RECORDS'
      for topic in item['topics']:
        topic['sourceReview']={
          'status':'EXACT_SECTION_NOT_YET_VERIFIED',
          'sourceEdition':item.get('sourceVersionPolicy','Version baseline must be pinned'),
          'references':[],
          'notes':'The official source portal is a research starting point only. An editor must identify and open the exact page/section supporting this topic before source approval.'
        }
    catalogue['status']='DRAFT_CONTENT_REVISED_14_TRACKS_EXACT_SOURCE_REVIEW_PENDING'
    catalogue['contentRevision']='non-python-track-revision-v1'
    CATALOGUE.write_text(json.dumps(catalogue,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    manifest=json.loads(MANIFEST.read_text(encoding='utf-8'))
    manifest['source_review_status']='PARTIAL: Python 12/12 exact-section map; remaining 168 topics explicitly pending exact source-section verification'
    manifest['editorial_review_status']='PENDING_INDEPENDENT_EDITORIAL_REVIEW_ALL_TRACKS'
    manifest['code_examples_status']='PENDING_TRUSTED_RUNNER: Python local-only evidence 12/12; all other track samples pending; current trusted runner language support and live deployment gates not satisfied'
    manifest['all_records_status']='DRAFT'
    manifest['generated_on']='2026-11-15'
    MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    revision={
      'revision':'non-python-track-revision-v1','languageTracksRevised':14,'topicsRevised':168,'contentRecordsRevised':504,
      'status':'DRAFT','sourceSectionReview':'PENDING_FOR_ALL_168_TOPICS','editorialReview':'PENDING_INDEPENDENT_REVIEW',
      'trustedRunnerVerification':'PENDING_FOR_ALL_CODE_BEARING_RECORDS','migration':'V38__deepen_non_python_learning_tracks.sql',
      'expectedOutputs':'None recorded; must be captured from exact code on approved trusted runner',
      'notes':['Stable language/topic/content slugs preserved.','V38 is UPDATE-only and guarded to rows that remain DRAFT with review_status DRAFT.','No record was promoted or published.','Exact source clauses were not claimed as checked.','Samples are candidate drafts; some still require editorial relevance review and exact trusted-runner execution.','SQL examples use MySQL 8.4 and require live MySQL/Flyway verification.']
    }
    REVISION.write_text(json.dumps(revision,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Wrote {len(records)} DRAFT record revisions across 168 topics / 14 tracks')
    print(f'Wrote UPDATE-only migration: {migration} ({migration.stat().st_size} bytes)')

if __name__=='__main__': main()
