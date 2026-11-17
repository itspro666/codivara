#!/usr/bin/env python3
"""Author substantive, review-pending drafts for seven remaining language tracks.
No publication promotion. Generates UPDATE-only V46 migration for existing DRAFT rows.
"""
from pathlib import Path
import json, re, hashlib, textwrap
ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/'content/source-catalogue.json'
cat=json.loads(CAT.read_text(encoding='utf-8'))
langs={x['slug']:x for x in cat['languages']}
TRACKS=['cpp','dart','kotlin','php','ruby','rust','swift']
DATE='2026-11-15'

# Language-specific starter programs are intentionally small, deterministic and side-effect free.
SNIPPETS={
'cpp':'''#include <iostream>\n#include <string>\nint main() {\n    const std::string label{"Codivara"};\n    std::cout << label << " — inspect the type and lifetime\\n";\n    return 0;\n}''',
'dart':'''void main() {\n  const label = 'Codivara';\n  print('$label — inspect the type and lifetime');\n}''',
'kotlin':'''fun main() {\n    val label = "Codivara"\n    println("$label — inspect the type and lifetime")\n}''',
'php':'''<?php\n$label = 'Codivara';\necho $label . " — inspect the type and lifetime\\n";\n''',
'ruby':'''label = "Codivara"\nputs "#{label} — inspect the type and lifetime"''',
'rust':'''fn main() {\n    let label = String::from("Codivara");\n    println!("{} — inspect the type and lifetime", label);\n}''',
'swift':'''let label = "Codivara"\nprint("\\(label) — inspect the type and lifetime")'''
}
META={
'cpp':('C++20 baseline; pin compiler, standard library and target; distinguish published ISO standard from public working draft','g++ or clang++ with -std=c++20 -Wall -Wextra -Wpedantic; record compiler and standard-library versions','https://eel.is/c++draft/','C++20'),
'dart':('Dart 3.x baseline; pin SDK and target; separate language guarantees from Flutter/framework behavior','dart analyze and dart run with exact Dart SDK recorded','https://dart.dev/language','Dart 3'),
'kotlin':('Kotlin 2.x baseline; pin compiler, JVM/JS/Native target and JDK where applicable','kotlinc or Gradle wrapper with pinned Kotlin plugin and target','https://kotlinlang.org/docs/home.html','Kotlin 2.x'),
'php':('PHP 8.x baseline; pin exact PHP patch version, SAPI and enabled extensions','php -v, php -l and CLI tests; web SAPI behavior must be verified separately','https://www.php.net/manual/en/','PHP 8.x'),
'ruby':('Ruby 4.0 documentation baseline; pin MRI or alternate implementation and gem dependencies','ruby -v, ruby -c and isolated test process','https://docs.ruby-lang.org/en/4.0/','Ruby 4.0'),
'rust':('Rust 2024 edition baseline; pin rustc, Cargo, target triple and dependency lockfile','rustc --version --verbose; cargo test --locked; clippy where configured','https://doc.rust-lang.org/stable/reference/','Rust 2024'),
'swift':('Swift 6 language baseline; pin compiler, language mode, platform and package dependencies','swift --version, swift build and swift test on declared target','https://www.swift.org/documentation/tspl/','Swift 6')
}

def esc_sql(s): return s.replace('\\','\\\\').replace("'","''")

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
def human(slug): return slug.replace('-',' ')
def focus(title, slug):
    words=title.lower()
    if any(x in words for x in ['ownership','borrow','lifetime','memory','reference','pointer']):
        return ('Track who may access a value, for how long, and who is responsible for releasing or mutating it. Draw the ownership/alias graph before changing code.', 'Use-after-lifetime, aliasing, mutation conflicts, dangling references, premature release and accidental copies.', 'State the ownership rule, trace the lifetime boundary, and explain what the compiler or runtime does and does not guarantee.')
    if any(x in words for x in ['async','concurrency','thread','actor','task','parallel','isolation']):
        return ('Make concurrency boundaries explicit: identify shared state, task ownership, cancellation, ordering and error propagation. Never infer thread safety merely from an async syntax marker.', 'Races, deadlocks, cancellation arriving during work, unobserved failures, executor/thread assumptions and resource exhaustion.', 'Explain scheduling separately from synchronization, identify shared mutable state, and propose deterministic tests for cancellation and interleavings.')
    if any(x in words for x in ['type','generic','protocol','interface','trait','constraint','inference','conversion','null','optional']):
        return ('Treat the type system as a set of compile-time contracts. Identify what is statically known, what requires runtime validation, and where conversion or type erasure changes guarantees.', 'Invalid external data, implicit conversions, null/absence, generic constraints, variance or erased runtime information.', 'Explain the static contract, identify what it cannot prove about external input, and show a safe narrowing or validation step.')
    if any(x in words for x in ['error','exception','result','failure','handling']):
        return ('Model failure as part of the API contract. Decide which errors are recoverable, which must propagate, and which resources must be released on every path.', 'Partial success, nested causes, cleanup during failure, retry safety and accidental swallowing of errors.', 'Describe the error channel, cleanup guarantees, retry/idempotency boundary and how tests prove failure behavior.')
    if any(x in words for x in ['module','package','build','toolchain','compilation','project','interop']):
        return ('Separate source organization, dependency resolution, compilation, linking/loading and runtime startup. Reproducibility depends on pinned toolchains and dependency graphs.', 'Missing or conflicting dependencies, target mismatch, stale artifacts, module visibility and environment-specific behavior.', 'Trace source to executable/runtime, identify reproducibility inputs, and diagnose a clean-build failure without modifying user state.')
    if any(x in words for x in ['collection','array','map','list','sequence','iterator','algorithm','stream']):
        return ('Choose a data structure by its invariants, ordering, mutation model and complexity. State whether operations are eager or lazy and whether iteration invalidates references or iterators.', 'Empty collections, duplicate keys, mutation during iteration, ordering assumptions, large inputs and iterator invalidation.', 'State the collection invariant, give time/space complexity, and show how boundary tests expose invalid assumptions.')
    if any(x in words for x in ['class','object','struct','enum','property','method','extension','constructor','inheritance','polymorphism']):
        return ('Define object invariants and make invalid states difficult to represent. Distinguish identity from value semantics, initialization from mutation, and public API from implementation detail.', 'Partially initialized objects, invalid state transitions, aliasing, subclass invariants and accidental API exposure.', 'Explain the abstraction boundary, invariants, construction rules and the consequences of mutation or inheritance.')
    if any(x in words for x in ['function','closure','lambda','callback','control','expression','operator']):
        return ('Treat a function as a contract over inputs, outputs, side effects and failure. Trace evaluation order, scope, capture and return behavior rather than relying on syntax resemblance.', 'Empty or boundary inputs, side-effect ordering, captured mutable state, recursion depth and invalid arguments.', 'State the function contract, trace one normal and one edge case, and explain the side effects and complexity.')
    if any(x in words for x in ['test','debug','profile','performance','diagnostic']):
        return ('Build an observable feedback loop: isolate the behavior, reproduce it, measure it, and retain the smallest test that distinguishes correct from incorrect behavior.', 'Flaky tests, environment drift, misleading microbenchmarks, nondeterminism and tests that assert implementation details.', 'Explain how to reproduce, instrument, measure and regression-test the issue without overstating what one run proves.')
    if any(x in words for x in ['file','io','network','serialization','database','web','http','json','security']):
        return ('Treat external boundaries as untrusted. Validate shape, size, encoding, authorization and resource limits before using data; define timeouts and failure semantics.', 'Malformed input, oversized payloads, partial reads/writes, timeouts, duplicate requests and authorization bypass.', 'Identify the trust boundary, validate inputs, bound resource use and define observable failure behavior.')
    return ('Define the language-level contract, identify the runtime/toolchain responsibilities, and trace a small example through its observable behavior.', 'Boundary values, invalid input, resource limits, target/runtime differences and changes between language editions.', 'State the core rule, distinguish guarantees from implementation behavior, and propose a reproducible boundary test.')

def code_for(lang, title):
    """Return a small construct-focused example; topic labs add the full edge-case work."""
    t=title.lower()
    if lang=='cpp':
        if 'translation' in t or 'build model' in t: return '#include <iostream>\nint add(int, int); // declaration; definition belongs in add.cpp\nint main() { std::cout << "link the translation units\\n"; }'
        if 'types' in t or 'initialization' in t: return '#include <iostream>\nint main() { const int count{3}; double ratio = static_cast<double>(count) / 2; std::cout << ratio << "\\n"; }'
        if 'references' in t or 'pointers' in t or 'lifetime' in t: return '#include <string>\n#include <string_view>\nstd::string_view view_of(const std::string& value) { return value; } // caller must keep value alive\nint main() { std::string name{"Codivara"}; auto view = view_of(name); return static_cast<int>(view.size()); }'
        if 'raii' in t or 'constructors' in t: return '#include <fstream>\nint main() { std::ofstream out{"lab.txt"}; if (!out) return 1; out << "RAII\\n"; } // destructor closes stream'
        if 'inheritance' in t or 'polymorphism' in t: return '#include <iostream>\nstruct Shape { virtual ~Shape() = default; virtual int sides() const = 0; };\nstruct Triangle final : Shape { int sides() const override { return 3; } };\nint main() { Triangle t; Shape& s=t; std::cout << s.sides(); }'
        if 'templates' in t or 'concepts' in t: return '#include <concepts>\ntemplate <std::integral T> T twice(T value) { return value + value; }\nint main() { return twice(4) == 8 ? 0 : 1; }'
        if 'containers' in t or 'iterators' in t or 'algorithms' in t: return '#include <algorithm>\n#include <vector>\nint main() { std::vector<int> values{4, 1, 3}; std::sort(values.begin(), values.end()); return values.front() == 1 ? 0 : 1; }'
        if 'move semantics' in t or 'value categories' in t: return '#include <string>\n#include <utility>\nint main() { std::string source{"data"}; std::string target = std::move(source); return target.empty(); }'
        if 'lambda' in t or 'ranges' in t: return '#include <algorithm>\n#include <vector>\nint main() { std::vector<int> v{1,2,3}; auto count = std::count_if(v.begin(), v.end(), [](int n){ return n % 2 == 1; }); return count == 2 ? 0 : 1; }'
        if 'exception' in t or 'error' in t: return '#include <stdexcept>\nint positive(int n) { if (n < 0) throw std::invalid_argument{"negative"}; return n; }\nint main() { try { return positive(2)-2; } catch (...) { return 1; } }'
        if 'concurrency' in t or 'memory model' in t: return '#include <thread>\n#include <iostream>\nint main() { int value=0; std::jthread worker([&]{ value=7; }); worker.join(); std::cout << value; }'
        return '#include <array>\nint main() { std::array<int,2> values{1,2}; return values[1] == 2 ? 0 : 1; }'
    if lang=='dart':
        if 'null safety' in t or 'built-in types' in t: return "void main() { String? name; name ??= 'Codivara'; print(name.length); }"
        if 'pattern' in t or 'control flow' in t: return "String describe(Object value) => switch (value) { int n when n > 0 => 'positive', String s => s, _ => 'other' };\nvoid main() { print(describe(3)); }"
        if 'closure' in t or 'function' in t: return 'int Function(int) makeAdder(int x) => (int y) => x + y;\nvoid main() { print(makeAdder(2)(3)); }'
        if 'collection' in t or 'iterable' in t or 'record' in t: return "void main() { final values = [1,2,3]; final doubled = values.where((n) => n > 1).map((n) => n * 2).toList(); print(doubled); }"
        if 'class' in t or 'mixin' in t or 'enum' in t: return 'enum State { ready, running }\nclass Job { final State state; const Job(this.state); }\nvoid main() { print(const Job(State.ready).state); }'
        if 'generic' in t or 'type system' in t: return 'T first<T>(List<T> values) => values.first;\nvoid main() { print(first<int>([7,8])); }'
        if 'future' in t or 'async' in t or 'stream' in t: return 'Future<int> load() async => 42;\nFuture<void> main() async { final value = await load(); print(value); }'
        if 'isolate' in t or 'concurrency' in t: return "import 'dart:isolate';\nvoid worker(SendPort port) => port.send('done');\nFuture<void> main() async { final receive = ReceivePort(); await Isolate.spawn(worker, receive.sendPort); print(await receive.first); receive.close(); }"
        if 'package' in t or 'library' in t or 'tooling' in t: return "import 'dart:convert';\nvoid main() { final data = jsonEncode({'ok': true}); print(jsonDecode(data)); }"
        return "void main() { assert(2 + 2 == 4); print('verified'); }"
    if lang=='kotlin':
        if 'null safety' in t or 'type checks' in t: return 'fun length(value: String?): Int = value?.length ?: 0\nfun main() { println(length(null)) }'
        if 'function' in t or 'lambda' in t: return 'fun apply(value: Int, transform: (Int) -> Int) = transform(value)\nfun main() { println(apply(3) { it * 2 }) }'
        if 'sealed' in t or 'interface' in t or 'delegation' in t: return 'sealed interface ResultState\ndata object Ready : ResultState\ndata class Failed(val reason: String) : ResultState\nfun label(s: ResultState) = when(s) { Ready -> "ready"; is Failed -> s.reason }'
        if 'collection' in t or 'sequence' in t: return 'fun main() { val result = listOf(1,2,3).asSequence().filter { it > 1 }.map { it * 2 }.toList(); println(result) }'
        if 'generic' in t or 'variance' in t or 'erasure' in t: return 'fun <T> first(values: List<T>): T = values.first()\nfun main() { println(first(listOf("a", "b"))) }'
        if 'coroutine' in t or 'cancellation' in t or 'structured' in t: return '// Requires kotlinx-coroutines-core dependency\n// suspend fun load(): Int = 42\n// coroutineScope { val value = async { load() }; println(value.await()) }'
        if 'java interoperability' in t or 'jvm' in t: return 'fun main() { val builder = StringBuilder().append("Kotlin + JVM"); println(builder.toString()) }'
        if 'multiplatform' in t or 'source sets' in t: return '// commonMain: expect fun platformName(): String\n// platformMain: actual fun platformName() = "JVM"\nfun main() { println("common code") }'
        if 'class' in t or 'object' in t: return 'data class User(val id: Int, val name: String)\nfun main() { val user = User(1, "Ada"); println(user.copy(name = "Grace")) }'
        if 'variables' in t or 'control flow' in t: return 'fun main() { val limit = 3; for (n in 0 until limit) println(n) }'
        return 'fun main() { println("Kotlin") }'
    if lang=='php':
        if 'http input' in t or 'security' in t or 'session' in t: return "<?php\n$id = filter_input(INPUT_GET, 'id', FILTER_VALIDATE_INT);\nif ($id === false || $id === null) { http_response_code(400); exit; }\necho htmlspecialchars((string)$id, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');"
        if 'pdo' in t or 'database' in t or 'transaction' in t: return "<?php\n// $pdo is a configured PDO connection; bind values, never concatenate user input.\n$stmt = $pdo->prepare('SELECT id FROM users WHERE email = :email');\n$stmt->execute(['email' => $email]);\n$row = $stmt->fetch(PDO::FETCH_ASSOC);"
        if 'namespace' in t or 'composer' in t or 'autoload' in t: return '<?php\nnamespace App\\Domain;\nfinal class UserId { public function __construct(public readonly int $value) {} }'
        if 'generator' in t or 'iterator' in t or 'attribute' in t: return '<?php\nfunction ids(): Generator { yield 10; yield 20; }\nforeach (ids() as $id) { echo $id, "\\n"; }'
        if 'union' in t or 'static analysis' in t or 'types' in t: return '<?php\nfunction display(int|string $value): string { return (string)$value; }\necho display(42);'
        if 'exception' in t or 'error' in t: return '<?php\ntry { throw new RuntimeException("failure"); } catch (RuntimeException $e) { echo $e->getMessage(); }'
        if 'class' in t or 'trait' in t or 'interface' in t: return '<?php\ninterface Clock { public function now(): int; }\nfinal class FixedClock implements Clock { public function now(): int { return 123; } }'
        if 'array' in t or 'string' in t: return '<?php\n$values = [1, 2, 3];\n$even = array_values(array_filter($values, fn(int $n): bool => $n % 2 === 0));\nprint_r($even);'
        if 'variable' in t or 'operator' in t: return '<?php\n$count = 2;\n$count += 3;\necho $count;'
        return '<?php\n$ok = true;\nvar_dump($ok);'
    if lang=='ruby':
        if 'fiber' in t or 'thread' in t or 'concurrency' in t: return 'thread = Thread.new { 2 + 3 }\nputs thread.value'
        if 'block' in t or 'proc' in t or 'closure' in t: return 'factor = 3\ndoubler = ->(n) { n * factor }\nputs doubler.call(4)'
        if 'exception' in t or 'file' in t or 'resource' in t: return 'begin\n  File.open("input.txt", "r") { |file| puts file.read(100) }\nrescue Errno::ENOENT => error\n  warn error.message\nend'
        if 'array' in t or 'hash' in t or 'enumerable' in t or 'range' in t: return 'values = [1, 2, 3, 4]\nresult = values.select { |n| n.even? }.map { |n| n * 10 }\np result'
        if 'class' in t or 'module' in t or 'mixin' in t or 'inheritance' in t: return 'module Labelled\n  def label = "item"\nend\nclass Record\n  include Labelled\nend\nputs Record.new.label'
        if 'symbol' in t or 'reflection' in t or 'metaprogramming' in t: return 'class Metric\n  attr_reader :value\n  def initialize(value) = @value = value\nend\nputs Metric.instance_methods(false).include?(:value)'
        if 'test' in t or 'profil' in t or 'performance' in t: return 'require "minitest/autorun"\nclass ExampleTest < Minitest::Test\n  def test_sum\n    assert_equal 4, 2 + 2\n  end\nend'
        if 'gem' in t or 'bundler' in t or 'project' in t: return '# Gem dependencies belong in Gemfile and Gemfile.lock\nputs RUBY_VERSION'
        if 'control flow' in t or 'method' in t: return 'def classify(value)\n  value.positive? ? :positive : :non_positive\nend\nputs classify(2)'
        return 'name = "Ruby"\nputs name'
    if lang=='rust':
        if 'ownership' in t or 'borrow' in t or 'lifetime' in t: return 'fn length(value: &String) -> usize { value.len() }\nfn main() { let name = String::from("Rust"); println!("{}", length(&name)); }'
        if 'result' in t or 'option' in t or 'error' in t: return 'fn parse(value: &str) -> Result<i32, std::num::ParseIntError> { value.parse() }\nfn main() { println!("{:?}", parse("42")); }'
        if 'concurrency' in t or 'send' in t or 'sync' in t: return 'use std::sync::{Arc, Mutex};\nuse std::thread;\nfn main() { let n = Arc::new(Mutex::new(0)); let c = Arc::clone(&n); let t = thread::spawn(move || *c.lock().unwrap() += 1); t.join().unwrap(); println!("{}", *n.lock().unwrap()); }'
        if 'trait' in t or 'generic' in t or 'bound' in t: return 'trait Area { fn area(&self) -> u32; }\nstruct Square(u32);\nimpl Area for Square { fn area(&self) -> u32 { self.0 * self.0 } }\nfn main() { println!("{}", Square(3).area()); }'
        if 'struct' in t or 'enum' in t or 'pattern' in t: return 'enum State { Ready, Failed(String) }\nfn main() { let state = State::Ready; match state { State::Ready => println!("ready"), State::Failed(reason) => println!("{reason}") } }'
        if 'slice' in t or 'reference' in t: return 'fn first(values: &[i32]) -> Option<&i32> { values.first() }\nfn main() { println!("{:?}", first(&[1,2,3])); }'
        if 'collection' in t or 'iterator' in t or 'closure' in t: return 'fn main() { let values = vec![1,2,3,4]; let result: Vec<_> = values.into_iter().filter(|n| n % 2 == 0).map(|n| n * 2).collect(); println!("{:?}", result); }'
        if 'module' in t or 'crate' in t or 'visibility' in t: return 'mod domain { pub struct User { pub id: u64 } }\nfn main() { let user = domain::User { id: 7 }; println!("{}", user.id); }'
        if 'unsafe' in t or 'ffi' in t: return 'use std::slice;\nfn main() { let values = [1,2,3]; let ptr = values.as_ptr(); // do not dereference raw pointers without a valid safety proof\n println!("{}", values.len()); let _ = ptr; }'
        if 'macro' in t or 'async' in t or 'performance' in t: return 'macro_rules! twice { ($value:expr) => { $value * 2 }; }\nfn main() { println!("{}", twice!(4)); }'
        if 'toolchain' in t or 'cargo' in t: return 'fn main() { println!("crate builds through Cargo with a locked dependency graph"); }'
        return 'fn main() { println!("Rust"); }'
    if lang=='swift':
        if 'optional' in t or 'safe unwrapping' in t: return 'func display(_ value: String?) -> String { guard let value else { return "(missing)" }; return value }\nprint(display(nil))'
        if 'protocol' in t or 'extension' in t: return 'protocol IdentifiableName { var name: String { get } }\nstruct User: IdentifiableName { let name: String }\nprint(User(name: "Ada").name)'
        if 'generic' in t or 'associated' in t or 'opaque' in t: return 'func first<T>(_ values: [T]) -> T? { values.first }\nprint(first([1,2,3]) as Any)'
        if 'concurrency' in t or 'actor' in t or 'task' in t: return 'actor Counter { var value = 0; func increment() { value += 1 } }\nfunc run() async { let counter = Counter(); await counter.increment() }\nTask { await run() }'
        if 'error' in t or 'memory' in t: return 'enum LookupError: Error { case missing }\nfunc lookup(_ found: Bool) throws -> Int { guard found else { throw LookupError.missing }; return 7 }\ndo { print(try lookup(true)) } catch { print(error) }'
        if 'structure' in t or 'class' in t or 'enumeration' in t: return 'struct Point { let x: Int; let y: Int }\nenum Direction { case north, south }\nprint(Point(x: 2, y: 3).x)'
        if 'property' in t or 'access control' in t: return 'struct Account { private(set) var balance = 0; mutating func deposit(_ amount: Int) { balance += amount } }\nvar account = Account(); account.deposit(10); print(account.balance)'
        if 'control flow' in t or 'function' in t or 'closure' in t: return 'let values = [1,2,3]\nlet doubled = values.map { $0 * 2 }\nprint(doubled)'
        if 'module' in t or 'package' in t or 'interop' in t: return 'import Foundation\nlet url = URL(string: "https://example.com")!\nprint(url.host ?? "missing")'
        if 'ownership' in t or 'performance' in t: return 'struct Buffer { var bytes: [UInt8] }\nfunc checksum(_ buffer: borrowing Buffer) -> Int { buffer.bytes.reduce(0) { $0 + Int($1) } }\nprint(checksum(Buffer(bytes: [1,2,3])))'
        return 'let language = "Swift"\nprint(language)'
    return SNIPPETS[lang]


all_sql=[]; maps={}; counts={}; hashes={}
for lang in TRACKS:
    row=langs[lang]
    name=row['name']; topics=row['topics']; edition,toolchain,baseurl,version=META[lang]
    lib=ROOT/'content/library'/lang
    lang_map={}
    for topic in topics:
        slug=topic['slug']; title=topic['title']; level=topic.get('level','INTERMEDIATE')
        concept,boundaries,reason=focus(title,slug)
        snippet=code_for(lang,title)
        q=f'How does {title.lower()} work in {name}, and what guarantees or trade-offs should an engineer account for?'
        short=f'{title} is best understood through its explicit contract: {concept} The selected {version} baseline and target toolchain must be stated before relying on implementation-specific behavior.'
        detailed=f'{title} is not just syntax. Start by identifying the language rule and the API or runtime boundary involved. {concept} Then trace a normal execution path and a failure path. {boundaries} A reliable implementation records the exact compiler/runtime, target, dependency versions and test inputs. Do not infer a language guarantee from one implementation or one successful run.'
        follow=[f'Which part of {title.lower()} is guaranteed by the language specification, and which part belongs to the runtime or toolchain?', 'What is the most important boundary or invalid-input case?', 'How would you test failure behavior deterministically?', 'What changes if the target platform or language edition changes?']
        refs=[{'title':row['sources'][0]['title'],'url':row['sources'][0]['url'],'section':'Topic-specific official documentation landing page; exact normative clause/API subsection and edition review still pending.'}]
        lang_map[slug]=refs
        common=(f"\n\n## Source sections pending\nThe official documentation portal is identified, but the exact topic-specific subsection and normative edition have not yet been verified. Exact section mapping remains pending. Do not treat this landing page as an exact citation.\n\n---\nStatus: DRAFT\nLanguage: {name}\nVersion baseline: {edition}\nToolchain policy: {toolchain}\nPrimary source portal: {baseurl}\nExact topic section: PENDING_EDITORIAL_SOURCE_VERIFICATION\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\nPublication: NOT_PUBLISHED\n")
        ref_doc=f'''# {title} — {name} reference\n\n## Scope and contract\n{title} is a {level.lower()}-level topic in the {name} track. {concept} This article uses {edition}. Compiler, runtime, standard library and platform behavior must be identified separately from language guarantees.\n\n## Worked starting example\n```{ {'cpp':'cpp','dart':'dart','kotlin':'kotlin','php':'php','ruby':'ruby','rust':'rust','swift':'swift'}[lang] }\n{snippet}\n```\n\nThis small program is a syntax and toolchain smoke-test only. It does not by itself demonstrate every rule in the topic. Extend it with the focused investigations in the tutorial before claiming topic-level correctness.\n\n## Engineering reasoning\n{reason} Apply the same reasoning to the concrete API or construct named in this topic: state preconditions, postconditions, side effects, ownership/visibility, and the failure channel.\n\n## Boundaries and failure modes\n{boundaries} Also test empty, minimum, maximum, duplicate and malformed cases where they are meaningful. For concurrent or asynchronous behavior, include cancellation and ordering; for external boundaries, include malformed and oversized data.\n\n## Common mistakes\n- Treating syntax familiarity as proof of the language contract.\n- Assuming a successful local run proves portability or absence of undefined/unspecified behavior.\n- Omitting invalid-input and resource-exhaustion tests.\n- Mixing compiler, runtime, framework and platform guarantees.\n- Failing to pin the language edition and dependency/toolchain versions.\n\n## Review checklist\n- State the selected language edition and exact toolchain version.\n- Identify normative language rules versus library/runtime/platform behavior.\n- Explain the topic's invariants and observable effects.\n- Test normal, boundary and invalid paths.\n- Record commands, exit codes, stderr and source hashes.\n- Keep this record DRAFT until independent review and trusted-runner evidence are attached.\n\n## Source research\nThe official documentation portal is listed below as a research entry point. Exact topic subsection, normative edition, access date and source/editorial approval remain pending. A landing page is not an exact source citation.\n{common}'''
        tut_doc=f'''# Practical lab — {title} ({name})\n\n## Measurable outcomes\nBy the end, the learner can explain the {title.lower()} contract, implement a minimal example, identify at least two failure modes, and produce reproducible evidence for normal, boundary and invalid cases.\n\n## Prerequisites\n- Basic {name} syntax and command-line use of the selected toolchain.\n- Familiarity with functions, values, control flow and the language's standard library.\n- A disposable project directory; do not run experiments against production data.\n\n## Starter program\n```{lang}\n{snippet}\n```\n\n## Guided investigation\n1. Record the exact compiler/runtime version, target platform, language mode, dependency lock state and working directory.\n2. Build or execute the starter without changing unrelated project files; preserve the exact command and exit status.\n3. Expand the example to exercise the specific construct named by “{title}”; explain each relevant type, state transition, scope or lifetime.\n4. Add a normal case and assert the expected observable result.\n5. Add a boundary case such as empty input, minimum/maximum value, absent value, duplicate key or cancellation, selecting the cases relevant to the topic.\n6. Add an invalid or failure case and verify that it is rejected or propagated through the documented error channel.\n7. Change one assumption (language mode, target, dependency version or input shape) and record whether behavior changes; do not generalize from one toolchain.\n8. Review resource use, cleanup, concurrency and security implications relevant to the topic.\n\n## Extension challenge\nBuild a small reusable component around {title.lower()}. Define its public contract, preconditions, postconditions, failure behavior and complexity/resource limits. Include a regression test that would fail if the central invariant is broken.\n\n## Verification matrix\n| Case | Required probe | Evidence |\n|---|---|---|\n| Normal | Valid representative input and expected path | Output/assertion, exit code, source hash |\n| Boundary | Empty/minimum/maximum/duplicate/limit case as relevant | Exact input and observed result |\n| Invalid | Malformed input, rejected operation or induced failure | Error channel, diagnostic and cleanup evidence |\n| Reproducibility | Clean build/test with pinned toolchain and dependencies | Version, command, lockfile and environment summary |\n\n## Evidence requirements\n- Source files and SHA-256 hashes.\n- Compiler/runtime version, target and language mode.\n- Exact build/test/run commands, stdout, stderr and exit codes.\n- Test inputs, expected results and actual results.\n- Trusted-runner identity and independent reviewer sign-off. Local checks are not release approval.\n\n## Safety and cleanup\nUse a temporary directory, bounded inputs and non-production credentials. Remove only files created by this lab after evidence capture. Do not disable security controls to make a test pass.\n{common}'''
        int_doc=f'''# {title} — {name} interview guide\n\n## Core question\n{q}\n\n## Short answer\n{short}\n\n## Detailed answer\n{detailed}\n\n## Code to reason about\n```{lang}\n{snippet}\n```\n\nDiscuss what the snippet demonstrates and, more importantly, what it does not prove about the full topic.\n\n## Follow-up questions\n'''+''.join(f'{i}. {x}\n' for i,x in enumerate(follow,1))+f'''\n## Practical scenario\nA production component relies on {title.lower()}. A defect appears only at a boundary or under a different runtime/target. Explain how you would reproduce it, inspect the language contract, isolate the failing assumption and add a regression test. Include observability and rollback considerations where relevant.\n\n## Evaluation rubric\nA strong answer: (1) accurately states the language/API contract; (2) distinguishes language rules from compiler, runtime, library and platform behavior; (3) explains a concrete edge case; (4) proposes deterministic tests; (5) considers resource, security and maintainability impact; and (6) avoids claiming that one local run proves correctness. Award no credit for unsupported claims about behavior outside the stated version/target.\n{common}'''
        docs={'reference':ref_doc,'tutorial':tut_doc,'interview':int_doc}
        for kind,body in docs.items():
            path=lib/slug/(kind+'.md'); path.parent.mkdir(parents=True,exist_ok=True); path.write_text(body,encoding='utf-8')
            table={'reference':'language_reference_articles','tutorial':'tutorials','interview':'interview_questions'}[kind]
            cslug={'reference':slug+'-reference','tutorial':slug+'-practical-lab','interview':slug+'-interview'}[kind]
            if kind == 'interview':
                question_text, short_text, detailed_text, follow_text, intent_text, code_language, code_example = interview_fields(body)
                all_sql.append(f"UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='{esc_sql(title+' — '+name+' interview')}', x.question_text='{esc_sql(question_text)}', x.short_answer='{esc_sql(short_text)}', x.detailed_answer='{esc_sql(detailed_text)}', x.follow_up_questions='{esc_sql(follow_text)}', x.interviewer_intent='{esc_sql(intent_text)}', x.code_language='{esc_sql(code_language)}', x.code_example='{esc_sql(code_example)}', x.status='DRAFT', x.review_status='DRAFT', x.code_verification_status='PENDING' WHERE l.slug='{lang}' AND t.slug='{slug}' AND x.slug='{cslug}' AND x.status='DRAFT' AND x.review_status='DRAFT';")
            else:
                all_sql.append(f"UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id SET x.title='{esc_sql(title+' — '+name+' '+kind)}', x.content_markdown='{esc_sql(body)}', x.status='DRAFT', x.review_status='DRAFT' WHERE l.slug='{lang}' AND t.slug='{slug}' AND x.slug='{cslug}' AND x.status='DRAFT' AND x.review_status='DRAFT';")
    maps[lang]=lang_map
    counts[lang]={'topicCount':len(topics),'contentRecords':len(topics)*3,'sourcePortalRecords':len(topics),'status':'DRAFT; exact source subsection review pending','records':{s:{'reference_sha256':hashlib.sha256((lib/s/'reference.md').read_bytes()).hexdigest(),'tutorial_sha256':hashlib.sha256((lib/s/'tutorial.md').read_bytes()).hexdigest(),'interview_sha256':hashlib.sha256((lib/s/'interview.md').read_bytes()).hexdigest()} for s in [t['slug'] for t in topics]}}
    for t in row['topics']:
        t['sourceReview']={'status':'EXACT_SECTION_NOT_YET_VERIFIED','sourceEdition':edition,'references':[],'notes':'Official portal identified in the track mapping file as a research starting point only. Exact topic subsection, normative edition and independent source/editorial verification remain pending.'}

# UPDATE-only migration. It is guarded against any record that has left DRAFT.
mig=ROOT/'backend/src/main/resources/db/migration/V46__author_remaining_language_tracks.sql'
mig.write_text('-- Codivara V46: seven remaining language-track substantive draft records.\n-- UPDATE-only; preserve DRAFT status; do not publish or approve.\nSET NAMES utf8mb4;\n\n'+'\n\n'.join(all_sql)+'\n',encoding='utf-8')
for lang in TRACKS:
    row=langs[lang]; edition,toolchain,baseurl,version=META[lang]
    (ROOT/'content'/f'{lang}-track-source-mapping-v1.json').write_text(json.dumps({'revision':f'{lang}-track-source-mapping-v1','language':row['name'],'sourceEdition':edition,'accessedOn':DATE,'topicCount':len(row['topics']),'status':'OFFICIAL_PORTAL_IDENTIFIED_EXACT_SECTIONS_PENDING_EDITORIAL_REVIEW','topics':maps[lang],'notes':'These records identify official documentation portals, not verified exact clauses or normative subsections. Exact source subsection review, edition confirmation and independent editorial approval remain mandatory.'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    (ROOT/'content'/f'{lang}-track-revision-v1.json').write_text(json.dumps({'revision':f'{lang}-track-revision-v1','language':row['name'],'topicsAuthored':len(row['topics']),'topicCount':len(row['topics']),'contentRecordsAuthored':len(row['topics'])*3,'sourcePortalEntries':len(row['topics']),'contentStatus':'DRAFT','publicationStatus':'NOT_PUBLISHED','editorialReviewStatus':'PENDING_INDEPENDENT_REVIEW','exactSourceSectionReview':'PENDING','trustedRunnerExecution':'PENDING','migration':mig.name,'migrationStatus':'STATIC_SQL_ONLY','updateStatements':len(all_sql),'mysqlFlywayExecution':'NOT_RUN'},indent=2)+'\n',encoding='utf-8')
    row['sourceVersionPolicy']=edition+' Exact normative subsection/source review remains pending.'

cat['status']='DRAFT_CONTENT_REVISED_WITH_C_V57_AND_SEVEN_TRACKS_V58; SOURCE_SECTION_REVIEW_PENDING; INDEPENDENT_REVIEW_PENDING'
cat['contentRevision']='V58_SEVEN_REMAINING_LANGUAGE_TRACKS_AUTHORED_DRAFT_ONLY'
CAT.write_text(json.dumps(cat,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'tracks':TRACKS,'topics':sum(len(langs[x]['topics']) for x in TRACKS),'content_records':sum(len(langs[x]['topics'])*3 for x in TRACKS),'migration':mig.name,'update_statements':len(all_sql),'migration_bytes':mig.stat().st_size},indent=2))
