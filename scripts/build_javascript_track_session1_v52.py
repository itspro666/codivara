#!/usr/bin/env python3
"""Author topic-specific JavaScript DRAFT records and UPDATE-only V40 migration.

No environment files are read or written. All source materials are original
summaries, linked to official MDN/TC39/Node documentation. Publication, independent
editorial approval, trusted-runner and browser-runner checks stay pending.
"""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANG = "javascript"
LANGUAGE = "JavaScript"
EDITION = "ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific"
ACCESS_DATE = "2026-11-15"
BASE_SOURCE = "https://tc39.es/ecma262/"

T = {
"ecmascript-overview-and-execution-contexts": {
"refs":[
("ECMAScript 2026 Language Specification — Execution Contexts","https://tc39.es/ecma262/2026/#sec-execution-contexts","Section 9.4 Execution Contexts; running execution context and execution-context stack"),
("JavaScript language overview","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview","Language overview; execution model and JavaScript's first-class functions"),
],
"concept":"ECMAScript defines the language semantics; browser DOM APIs and Node.js APIs are host facilities layered around the language. The specification models evaluation with execution contexts and an execution-context stack. A function call creates an execution context with the state needed to evaluate that call; implementations do not expose the specification's internal stack as a general application API. Modules also have their own lexical environment and strict-mode semantics.",
"code":"import assert from 'node:assert/strict';\n\nconst moduleLabel = 'codivara';\nfunction evaluateFunctionCall(argument) {\n  const callLocal = argument.toUpperCase();\n  return `${moduleLabel}:${callLocal}`;\n}\n\nassert.equal(evaluateFunctionCall('scope'), 'codivara:SCOPE');\nconsole.log(evaluateFunctionCall('scope'));",
"why":"The module-level binding is resolved from the function's outer lexical environment, while `callLocal` belongs to the function call. This illustrates lexical lookup across a call boundary; it does not reveal the engine's internal execution-context objects, which remain specification machinery.",
"boundary":"A call stack is not a heap-object inspector, and recursive calls can exhaust the implementation's call stack. Host callbacks and jobs may run after the current synchronous execution completes; do not assume every asynchronous continuation is another ordinary nested function call.",
"mistakes":["Treating the ECMAScript specification as a browser or Node API catalogue.","Assuming code can inspect the engine's internal execution-context stack directly.","Confusing lexical scope with the lifetime of a single function call."],
"goal":"Explain which behavior belongs to ECMAScript, which behavior belongs to a host, and how a function call resolves lexical bindings.",
"prereq":"Basic JavaScript expressions, functions and module files.",
"steps":["Run the example as an ECMAScript module, not as an assumed browser script.","Identify the module-level binding and the function-local binding.","Trace how the function resolves `moduleLabel` from its lexical environment.","Add a nested call and draw the conceptual call sequence without claiming the engine exposes it.","List one DOM API and one Node API and explain why neither is defined by the ECMAScript language specification."],
"exercise":"Create a short call tree with two nested functions and one asynchronous continuation. Annotate which facts are specified by ECMAScript and which depend on the host's scheduling model.",
"question":"What is an execution context in ECMAScript, and why is it not the same thing as a JavaScript object an application can inspect?",
"short":"An execution context is a specification model for tracking evaluation state. The running context is the top of an agent's execution-context stack, but this internal specification machinery is not exposed as a normal application object.",
"detailed":"When control transfers to executable code that is not part of the currently running context, ECMAScript models a new execution context and pushes it on the agent's stack. That context carries implementation-specific state needed for evaluation. Lexical environments determine how identifiers resolve, while the host supplies APIs such as DOM or Node modules. A strong answer separates normative language semantics from host APIs and from implementation diagnostics.",
"follow":["What does an execution context stack model?","How is lexical scope different from the call stack?","Which APIs are defined by browsers rather than ECMAScript?","Why should code avoid depending on engine-private execution state?"]},
"values-types-coercion-and-equality": {
"refs":[
("Grammar and types","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types","Data structures and types; primitive values, objects and conversion behavior"),
("Equality comparisons and sameness","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness","Strict equality, loose equality and Object.is comparison algorithms"),
],
"concept":"JavaScript is dynamically typed: values have types, while bindings do not permanently constrain the types later assigned to them. Operators may trigger implicit coercion, and three comparison families have different semantics: `===`, `==`, and `Object.is`. `NaN` is unequal to itself under `===`, while `Object.is(NaN, NaN)` is true; `Object.is` distinguishes positive and negative zero.",
"code":"import assert from 'node:assert/strict';\n\nassert.equal('5' + 1, '51');\nassert.equal('5' - 1, 4);\nassert.ok(1 == true); // Intentional loose-equality demonstration.\nassert.equal(1 === true, false);\nassert.equal(Object.is(Number.NaN, Number.NaN), true);\nassert.equal(Object.is(0, -0), false);\nconsole.log('coercion=51/4; NaN-same=true; signed-zero-distinct=true');",
"why":"The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion. Loose equality performs specified coercions; strict equality does not. `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.",
"boundary":"Implicit conversion is context-sensitive and can make input validation surprising. Parse untrusted text explicitly, check `Number.isFinite`, define empty-string and whitespace behavior, and choose one equality operation deliberately. Do not use loose equality as a substitute for validation.",
"mistakes":["Assuming `+` always means numeric addition.","Using `==` in validation without understanding the coercion table.","Assuming `NaN === NaN` or that `0` and `-0` are identical under every comparison algorithm."],
"goal":"Predict coercion and comparison outcomes, then write explicit conversion and validation logic.",
"prereq":"Primitive values, operators and boolean expressions.",
"steps":["Run each assertion and explain the operator-specific conversion.","Change the text operand to an empty string, whitespace and an invalid numeric string.","Compare `===`, `==` and `Object.is` for `NaN`, `0` and `-0`.","Write a parser that rejects blank and non-finite numbers.","Add tests for valid, blank, malformed and boundary inputs."],
"exercise":"Implement a `parsePositiveQuantity` function that accepts only trimmed decimal integer text, rejects zero, negatives, exponent notation and unsafe integers, and reports typed errors for each failure class.",
"question":"How do `==`, `===` and `Object.is` differ, and which should be used for input validation?",
"short":"`==` performs abstract equality with coercion, `===` uses strict equality without that coercion, and `Object.is` uses SameValue semantics that treat `NaN` as equal to itself and distinguish signed zero. Validation should parse and validate input explicitly, not rely on a comparison operator to coerce it.",
"detailed":"For example, `'5' + 1` produces a string while `'5' - 1` produces a number. Loose equality may convert operands before comparison, which can make values such as `1` and `true` compare equal. Strict equality avoids that coercion but still treats `NaN` as unequal to itself and positive/negative zero as equal. Object.is differs on those edge cases. Production validation should define its accepted textual grammar, parse explicitly, check finiteness and range, and return a clear failure result.",
"follow":["Why does `NaN !== NaN`?","How does `Number.isNaN` differ from the global `isNaN`?","When is Object.is useful?","Why is implicit coercion dangerous at an API boundary?"]},
"bindings-scope-and-control-flow": {
"refs":[
("Grammar and types","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types","Declarations, variable scope and temporal dead zone"),
("Statements and declarations","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements","Block control flow, `let`, `const`, `var`, loops and declaration placement"),
],
"concept":"`let` and `const` create block-scoped lexical bindings; `var` is function- or globally scoped and has different hoisting behavior. A lexical binding exists in its scope before initialization but cannot be accessed in the temporal dead zone. `const` prevents rebinding, not mutation of an object stored in the binding. Control-flow statements determine which paths and loop iterations execute.",
"code":"import assert from 'node:assert/strict';\n\nconst readers = [];\nfor (let index = 0; index < 3; index += 1) {\n  readers.push(() => index);\n}\nassert.deepEqual(readers.map((read) => read()), [0, 1, 2]);\n\nconst settings = { mode: 'draft' };\nsettings.mode = 'review'; // The binding is constant; the object is still mutable.\nassert.equal(settings.mode, 'review');\nconsole.log('loop-bindings=0,1,2; const-object=mutable');",
"why":"The loop's `let` binding creates the expected per-iteration lexical value captured by each function. The `const` binding cannot be reassigned, but its referenced object may still be mutated. The example makes both rules observable.",
"boundary":"Using `var` in the loop would make all closures observe the same function-scoped binding after the loop. Accessing a `let` or `const` before its declaration initializes it throws a ReferenceError; this is not equivalent to reading an initialized `undefined` value.",
"mistakes":["Assuming `const` makes an object deeply immutable.","Using `var` without accounting for function scope and hoisting.","Confusing temporal-dead-zone access with a variable whose value is undefined."],
"goal":"Choose an appropriate binding form and predict closure behavior in loops and blocks.",
"prereq":"Variables, functions, arrays and basic loops.",
"steps":["Run the closure loop with `let` and inspect the captured values.","Replace `let` with `var` and explain why the observed values change.","Attempt a read before a lexical declaration and identify the ReferenceError.","Mutate an object held by `const`, then attempt to reassign the binding.","Use `if`, `switch`, `for...of` and `break` to implement a small decision process."],
"exercise":"Build a rate-limited retry loop with a maximum number of attempts, block-scoped loop state and explicit termination on success or permanent failure.",
"question":"What is the practical difference between `var`, `let` and `const`?",
"short":"`var` is function-scoped and hoisted with `undefined` initialization; `let` and `const` are block-scoped lexical bindings with a temporal dead zone. `const` prevents reassignment but does not deeply freeze referenced objects.",
"detailed":"Block scope keeps loop and branch variables local to the intended region. Per-iteration `let` bindings allow closures to retain distinct values. `var` is visible throughout its function and can create the classic closure-in-a-loop bug. `const` communicates a stable binding but object properties may still change. Good code selects the narrowest binding lifetime and uses explicit control flow for termination and error paths.",
"follow":["What is the temporal dead zone?","How does `let` behave in a `for` loop?","Does `const` make nested object properties immutable?","When is `var` still encountered in production code?"]},
"functions-closures-and-lexical-this": {
"refs":[
("Functions","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions","Function declarations, parameters, return values and function scope"),
("Closures","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures","Lexical environments, closure lifetime and loop capture"),
("this","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this","Call-site binding and lexical behavior of arrow functions"),
],
"concept":"Functions are first-class values that can be passed, returned and stored. A closure retains access to the lexical environment in which its function was created. For ordinary functions, `this` is determined by the call form (or explicit binding); arrow functions do not create their own `this` and capture it lexically from the surrounding context.",
"code":"import assert from 'node:assert/strict';\n\nconst multiplyBy = (factor) => (value) => factor * value;\nclass Counter {\n  #value = 0;\n  add(amount) { this.#value += amount; }\n  reader = () => this.#value;\n}\nconst double = multiplyBy(2);\nconst counter = new Counter();\ncounter.add(3);\nassert.equal(double(4), 8);\nassert.equal(counter.reader(), 3);\nconsole.log('closure=8; lexical-this=3');",
"why":"`multiplyBy` returns a function that retains `factor`. The arrow property `reader` captures the instance's `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.",
"boundary":"An ordinary method detached from its object may receive an unexpected `this` when called. Arrow functions cannot be rebound with `call`, `apply` or `bind` to replace their lexical `this`; use them when lexical capture is intended, not as a universal method replacement.",
"mistakes":["Assuming `this` is selected by where a function is written rather than how it is called.","Using arrow functions for methods that need a dynamic receiver.","Creating long-lived closures that retain large object graphs unintentionally."],
"goal":"Use a closure to encapsulate state and predict `this` for ordinary functions and arrow functions.",
"prereq":"Function parameters, return values, classes and object methods.",
"steps":["Run the multiplier factory and create two multipliers with different captured values.","Pass the arrow reader as a callback and inspect the retained instance value.","Detach an ordinary method and observe how its receiver differs.","Use `bind` where a fixed ordinary-function receiver is required.","Review captured values and release references when a long-lived closure is no longer needed."],
"exercise":"Implement a callback-based event adapter that uses a closure for private configuration and does not accidentally depend on a changing caller `this` value.",
"question":"What does a closure retain, and how is `this` different in an arrow function?",
"short":"A closure retains access to the lexical environment where its function was created. An ordinary function's `this` depends on the call form, whereas an arrow function captures `this` from its surrounding lexical context.",
"detailed":"Functions are objects and can be returned by factories or passed as callbacks. The returned function continues to resolve identifiers from the lexical environment created with it, which supports encapsulated state. `this` is not another lexical identifier for ordinary functions: method calls, plain calls, `call`/`apply`/`bind` and strict mode affect its value. Arrow functions intentionally have no own `this`, `arguments` or `super` binding. Correct design chooses the function form that matches the callback's receiver contract.",
"follow":["What is a closure's lexical environment?","How does a detached method lose its receiver?","Can `bind` replace an arrow function's `this`?","When can closures retain memory longer than expected?"]},
"objects-prototypes-and-classes": {
"refs":[
("Working with objects","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects","Object properties, object creation and property access"),
("Using classes","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes","Class declarations, constructors, fields, methods and inheritance"),
("Inheritance and the prototype chain","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain","Prototype lookup and property inheritance"),
],
"concept":"Objects hold own properties and have an internal prototype link used during property lookup. A class declaration provides constructor and inheritance syntax on top of JavaScript's prototype model; it does not create a separate class-based object system. Private fields (prefixed with `#`) are enforced by the language and are not ordinary string-keyed properties.",
"code":"import assert from 'node:assert/strict';\n\nclass Account {\n  #balance = 0;\n  deposit(amount) {\n    if (!Number.isFinite(amount) || amount <= 0) throw new RangeError('amount must be positive');\n    this.#balance += amount;\n  }\n  get balance() { return this.#balance; }\n}\nclass SavingsAccount extends Account {\n  accrue(rate) { this.deposit(this.balance * rate); }\n}\nconst account = new SavingsAccount();\naccount.deposit(100);\naccount.accrue(0.05);\nassert.equal(account.balance, 105);\nassert.equal(Object.hasOwn(account, 'balance'), false);\nassert.equal(Object.getPrototypeOf(account), SavingsAccount.prototype);\nconsole.log('balance=105; prototype=savings-account');",
"why":"The subclass inherits methods through the prototype chain. The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.",
"boundary":"Prototype lookup can find inherited properties that are not own properties. Do not treat an object as a plain dictionary for untrusted keys without considering prototypes; use `Object.hasOwn`, `Object.create(null)` or `Map` for the relevant data model. Private fields cannot be accessed by subclasses unless the declaring class exposes an API.",
"mistakes":["Assuming class methods are copied onto each instance.","Using `in` when the requirement is to check own properties only.","Mutating built-in prototypes or using object prototypes as an unguarded user-key store."],
"goal":"Model encapsulated state with a class and explain the inherited property lookup path.",
"prereq":"Objects, property access, functions and constructors.",
"steps":["Run the base and derived classes and inspect their prototype relationship.","Compare `Object.hasOwn` with the `in` operator for an inherited property.","Attempt an invalid deposit and verify that the domain invariant is enforced.","Add an own property and compare it with a prototype method.","Explain why arbitrary user-controlled property names should not be written into an ordinary object without a key-safety policy."],
"exercise":"Design a small class hierarchy for a fixed set of payment instruments, enforce private state invariants and write tests for inherited behavior and invalid state transitions.",
"question":"How do JavaScript classes relate to the prototype chain?",
"short":"Class syntax is an abstraction over JavaScript's prototype-based inheritance. Instance property lookup checks own properties and then walks the prototype chain; class methods are generally stored on the prototype and shared by instances.",
"detailed":"An object has an internal prototype link. If an own property is not found, lookup continues through the prototype chain until a matching property or the end (`null`) is reached. `class` and `extends` syntax create constructors and prototype relationships, while private fields provide language-enforced private state. A correct design distinguishes own from inherited properties, avoids modifying native prototypes, and uses maps or null-prototype objects for dictionary-like untrusted keys.",
"follow":["What does Object.getPrototypeOf return?","How does `in` differ from Object.hasOwn?","Where are instance methods stored?","Can a subclass directly read a base class's private field?"]},
"arrays-maps-sets-and-built-in-collections": {
"refs":[
("Indexed collections","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections","Arrays, array methods, sparse arrays and typed arrays overview"),
("Keyed collections","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections","Map, Set, insertion order and SameValueZero key semantics"),
("JavaScript typed arrays","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays","Typed-array views and ArrayBuffer-backed binary data"),
],
"concept":"Arrays are ordered indexed collections and may contain sparse slots; `map`, `filter` and `reduce` express transformations but do not automatically validate input. `Map` stores key/value pairs and supports arbitrary key types; `Set` stores unique values. Typed arrays provide fixed element-type views over binary buffers and are not interchangeable with ordinary arrays.",
"code":"import assert from 'node:assert/strict';\n\nconst orders = [{ id: 'a', total: 12 }, { id: 'b', total: 5 }, { id: 'c', total: 12 }];\nconst byId = new Map(orders.map((order) => [order.id, order]));\nconst totals = orders.filter((order) => order.total >= 10).map((order) => order.total);\nconst uniqueTotals = new Set(totals);\nconst sum = [...uniqueTotals].reduce((acc, value) => acc + value, 0);\nassert.equal(byId.get('b').total, 5);\nassert.deepEqual(totals, [12, 12]);\nassert.deepEqual([...uniqueTotals], [12]);\nassert.equal(sum, 12);\nconsole.log('orders=3; qualifying=2; unique-total=12');",
"why":"The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order. The reduction then operates on the distinct values.",
"boundary":"`map` and `filter` skip sparse holes, and object equality in Map/Set uses object identity rather than deep structural comparison. Mutating an array while iterating can change which elements are visited. Choose data structures based on ordering, lookup and equality requirements.",
"mistakes":["Assuming Map compares object keys by their contents.","Treating a sparse array slot as identical to an explicit `undefined` element.","Using a typed array as if it supported every normal Array operation."],
"goal":"Select an appropriate collection and build an explicit transformation pipeline.",
"prereq":"Arrays, objects, callback functions and basic iteration.",
"steps":["Create an array of records with stable IDs and numeric values.","Build a Map for keyed access and verify a missing-key result.","Filter and map the values needed by a report.","Use Set to deduplicate and explain the equality rule it applies.","Compare an ordinary Array with a Uint8Array and document the different element/storage contract."],
"exercise":"Build an in-memory order summary that supports lookup by ID, distinct customer IDs, stable insertion order and a computed total; test duplicate records and missing keys.",
"question":"When would you choose Map or Set instead of an Array or plain object?",
"short":"Use Array for ordered indexed sequences and transformation pipelines, Map for key/value lookup with arbitrary keys, and Set when uniqueness is the primary requirement. The collections use defined equality and iteration-order rules that affect results.",
"detailed":"Arrays suit sequences and indexed access. Map supports any key value and iterates entries in insertion order. Set stores unique values and uses SameValueZero equality, including treating NaN as equal to itself. Object keys in Map/Set are compared by identity, not by recursively comparing contents. Typed arrays represent numeric binary data views with fixed element types. The data structure should follow the application's required lookup, ordering, equality and memory semantics.",
"follow":["How does Map handle two objects with identical properties?","What does Set use for equality?","What is a sparse array?","How does a typed array differ from Array?"]},
"modules-and-module-resolution": {
"refs":[
("JavaScript modules","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules","Exporting, importing, module scope and module graph"),
("Modules: ECMAScript modules","https://nodejs.org/docs/latest-v22.x/api/esm.html","Node.js v22 ESM enabling, import specifiers, file URLs and resolution"),
],
"concept":"ECMAScript modules define explicit imports and exports, module-scoped bindings and a dependency graph. In Node.js, module interpretation and resolution also depend on file extensions, package metadata and specifier rules. A relative import is not the same as a bare package specifier, and CommonJS interoperability has defined limits.",
"code":"import assert from 'node:assert/strict';\nimport { mkdtemp, writeFile, rm } from 'node:fs/promises';\nimport { tmpdir } from 'node:os';\nimport { join } from 'node:path';\nimport { pathToFileURL } from 'node:url';\n\nconst directory = await mkdtemp(join(tmpdir(), 'codivara-module-'));\ntry {\n  const modulePath = join(directory, 'pricing.mjs');\n  await writeFile(modulePath, 'export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\\n', { flag: 'wx' });\n  const pricing = await import(pathToFileURL(modulePath).href);\n  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);\n  console.log('module-resolution=file-url; total-cents=11000');\n} finally {\n  await rm(directory, { recursive: true, force: true });\n}",
"why":"The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export. The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation. The `finally` block removes the temporary module directory even if import or assertion fails.",
"boundary":"Node's ESM resolution requires explicit relative file extensions and follows Node's documented package rules. Browser module loading additionally depends on HTTP origin, MIME type and CORS. Do not assume a module specifier resolves identically across browser, Node and bundler environments.",
"mistakes":["Omitting a required extension from a Node relative ESM specifier.","Confusing a package name (bare specifier) with a relative file path.","Assuming importing a module is equivalent to executing a classic browser script."],
"goal":"Create and import a named ESM export using a fully specified file URL.",
"prereq":"JavaScript functions, file paths and asynchronous operations; Node.js 22.x for this host example.",
"steps":["Create a module with a named export and a clear input/output contract.","Import it with a file URL and call the export.","Change the import specifier to a missing file and capture the resolution error.","Compare `.mjs` with package-level `type: module` behavior using a separate test project.","Explain how browser module loading differs from Node's file-based resolution."],
"exercise":"Create two local ES modules with a named export and a default export, then test their import paths and demonstrate a missing-export failure. Keep all temporary files inside a disposable test directory.",
"question":"How does Node.js resolve ECMAScript module specifiers, and why is a browser import not identical?",
"short":"Node.js ESM uses explicit specifier and package rules. Relative imports normally include file extensions, while bare specifiers are resolved as packages. Browser loading also depends on URL, origin, MIME and CORS behavior.",
"detailed":"A module exports bindings and imports dependencies into a module graph. Node determines module interpretation using `.mjs`, `.cjs` and package metadata, then resolves import specifiers under Node's ESM rules. `file:` URLs identify local modules, and dynamic import returns a promise for the module namespace. Browser modules are fetched over URLs and subject to web security and MIME rules. Production applications should use explicit module boundaries, stable package metadata and tests against the actual runtime/bundler combination.",
"follow":["What is the difference between a relative and bare specifier?","When does Node treat a file as ESM?","What is a module namespace object?","Why can a module load in Node but fail in the browser?"]},
"promises-async-functions-and-event-loop": {
"refs":[
("Using promises","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises","Promise chaining, composition, error handling and timing"),
("JavaScript language overview","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview","Asynchronous programming and event-loop overview"),
],
"concept":"A Promise represents the eventual fulfillment or rejection of an asynchronous operation. `.then` callbacks and `await` continuations are scheduled as promise jobs; `await` pauses the surrounding async function, not the entire JavaScript agent. `Promise.all` aggregates completion and rejects when an input promise rejects, but it does not automatically cancel the remaining operations.",
"code":"import assert from 'node:assert/strict';\n\nconst order = ['synchronous'];\nconst ready = Promise.resolve('ready').then((value) => {\n  order.push('promise-job');\n  return value.toUpperCase();\n});\norder.push('after-scheduling');\nconst result = await ready;\nassert.deepEqual(order, ['synchronous', 'after-scheduling', 'promise-job']);\nassert.equal(result, 'READY');\nconst values = await Promise.all([Promise.resolve(2), Promise.resolve(3)]);\nassert.deepEqual(values, [2, 3]);\nconsole.log('order=synchronous,after-scheduling,promise-job; all=5');",
"why":"The synchronous statements run before the promise reaction. Awaiting `ready` observes the completed reaction and returns its transformed value. `Promise.all` preserves input order in the fulfillment array even when operations complete at different times.",
"boundary":"An async function can still block the event loop if it runs CPU-heavy synchronous work before yielding. A rejected promise must be handled or propagated. `Promise.all` fail-fast behavior does not stop other input operations, so cancellation needs an explicit cooperative mechanism such as AbortController where supported.",
"mistakes":["Assuming `async` moves CPU-heavy work to another thread.","Forgetting to return or await a promise inside a chain.","Assuming Promise.all cancels every remaining operation after one rejection."],
"goal":"Trace synchronous work and promise reactions, then compose asynchronous operations with explicit error/cancellation handling.",
"prereq":"Functions, callbacks, promises and exception handling.",
"steps":["Run the ordering assertions and distinguish synchronous statements from promise jobs.","Replace one fulfilled promise with a rejection and handle it at the appropriate layer.","Use Promise.all for independent operations and inspect result ordering.","Add a slow operation and a cooperative cancellation token or AbortSignal.","Move CPU-heavy work to an appropriate worker or server-side execution boundary rather than assuming await makes it parallel."],
"exercise":"Implement a concurrent request coordinator with a concurrency bound, one AbortController per request group, deterministic aggregation and tests for rejection and caller cancellation.",
"question":"What does `await` do, and why does it not make CPU-bound JavaScript parallel?",
"short":"`await` suspends the current async function until its promise settles and resumes it through asynchronous scheduling. Synchronous CPU work still runs on the current agent and can block the event loop; parallel CPU execution requires workers or another execution agent.",
"detailed":"Promises model eventual completion and support composition through chaining, `Promise.all`, `Promise.race` and related methods. Promise reactions run asynchronously after the current synchronous work. `await` is syntax over promise-based continuation; it does not itself create a thread. A rejected promise propagates as an exception at the await point unless handled. Systems must define cancellation, timeout, concurrency limits and cleanup separately from the promise's settlement.",
"follow":["What is the difference between a promise job and a timer callback?","Does Promise.all cancel its remaining inputs?","How do you propagate AbortSignal?","When should CPU-intensive work use a worker?"]},
"iterators-generators-and-metaprogramming": {
"refs":[
("Iterators and generators","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators","Iterator protocol, iterables, generator functions and yield"),
("JavaScript typed arrays","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays","Typed-array views and iteration support"),
],
"concept":"An iterable supplies an iterator through `Symbol.iterator`; an iterator returns objects containing `value` and `done`. Generator functions (`function*`) produce iterators and suspend at `yield`, preserving their execution state between requests. This supports lazy processing, but a generator is usually a one-shot iterator rather than a reusable array.",
"code":"import assert from 'node:assert/strict';\n\nfunction* chunks(values, size) {\n  if (!Number.isInteger(size) || size <= 0) throw new RangeError('size must be a positive integer');\n  for (let index = 0; index < values.length; index += size) {\n    yield values.slice(index, index + size);\n  }\n}\nconst iterator = chunks([1, 2, 3, 4, 5], 2);\nassert.deepEqual(iterator.next(), { value: [1, 2], done: false });\nassert.deepEqual([...iterator], [[3, 4], [5]]);\nassert.throws(() => [...chunks([1], 0)], RangeError);\nconsole.log('first=1,2; remaining=3,4|5; invalid-size=RangeError');",
"why":"Calling the generator returns an iterator without running the full body. Each `next()` advances until the next `yield`; spreading consumes the remaining iterator. Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.",
"boundary":"An iterator can be stateful and exhausted. Reusing the same generator does not restart it; call the generator function again to get a new iterator. Lazy iteration can reduce intermediate arrays but may retain captured data and still requires memory bounds for untrusted streams.",
"mistakes":["Assuming generator functions execute fully when called.","Attempting to iterate the same generator repeatedly as if it were an array.","Building an unbounded lazy pipeline without cancellation or backpressure."],
"goal":"Implement and consume a lazy generator while handling invalid bounds and one-shot iterator state.",
"prereq":"Arrays, loops, functions and iterable collections.",
"steps":["Run the generator and inspect the first `next()` result.","Consume the remainder with `for...of` and with spread syntax.","Attempt to consume the exhausted iterator a second time.","Test invalid page sizes and an empty input sequence.","Design a generator for paginated records and explain where a streaming source needs backpressure."],
"exercise":"Write a generator that emits fixed-size pages from a large input source, validates the page size, supports early consumer termination and never materializes the entire source at once.",
"question":"How does a generator implement the iterable/iterator contract, and what is its lifecycle?",
"short":"Calling a generator function creates a generator object that implements the iterator protocol. Its body runs incrementally as `next()` is called, pauses at `yield`, and continues from that point. Once done, that generator is exhausted; call the generator function again for a fresh iterator.",
"detailed":"The iterable protocol exposes `Symbol.iterator`, while the iterator protocol provides `next()` results with `value` and `done`. Generator functions provide a concise stateful implementation: local variables persist across yields and execution resumes on the next request. This enables lazy transformations and early termination, but does not guarantee bounded memory or backpressure by itself. The consumer and source must define lifecycle, failure and cancellation behavior.",
"follow":["What is the difference between an iterable and an iterator?","When does generator code begin executing?","What happens after done becomes true?","How can a lazy pipeline still consume excessive memory?"]},
"errors-debugging-and-memory-behavior": {
"refs":[
("Control flow and error handling","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling","throw, try/catch/finally and Error objects"),
("Memory management","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management","Reachability, garbage collection and memory leaks"),
("WeakMap","https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap","Weakly held object keys and non-enumerable keyed metadata"),
],
"concept":"JavaScript errors should normally be represented by Error objects and handled at a layer that can recover or add useful context. The Error `cause` option preserves an underlying failure when wrapping it. Memory management is reachability-based; garbage collection timing is not deterministic. WeakMap can associate metadata with object keys without creating a strong reference to those keys, but it is not enumerable and does not prove that a key has been collected.",
"code":"import assert from 'node:assert/strict';\n\nfunction parseSettings(text) {\n  try {\n    return JSON.parse(text);\n  } catch (cause) {\n    throw new Error('Settings payload is invalid JSON', { cause });\n  }\n}\nassert.throws(() => parseSettings('{'), (error) => error.cause instanceof SyntaxError);\n\nconst diagnostics = new WeakMap();\nconst connection = { id: 'connection-7' };\ndiagnostics.set(connection, { lastEvent: 'connected' });\nassert.equal(diagnostics.get(connection).lastEvent, 'connected');\nconsole.log('cause=SyntaxError; weak-metadata=attached');",
"why":"The parsing function adds domain context while retaining the original SyntaxError as `cause`. The WeakMap attaches diagnostic metadata to the connection object without making the map an enumerable owner of every key. The example deliberately makes no claim about when garbage collection occurs.",
"boundary":"A WeakMap key can be collected only when no other strong references keep it reachable; the program cannot enumerate WeakMap keys or force a particular collection time. Catching an error and continuing without a recovery policy hides failure. Avoid logging credentials, tokens or personal data while debugging.",
"mistakes":["Throwing strings instead of Error objects for application failures.","Discarding an underlying exception when adding context.","Using forced-GC timing or WeakMap non-enumerability as a correctness guarantee.","Assuming a garbage collector will promptly release external resources."],
"goal":"Wrap a low-level parsing error with application context and associate non-owning metadata with an object.",
"prereq":"JSON parsing, try/catch, objects and garbage-collection basics.",
"steps":["Run valid and malformed JSON inputs and inspect the error cause chain.","Add a custom error type for one domain-specific validation failure.","Attach diagnostics to a live object through WeakMap and retrieve them.","Remove all application references to a test object and explain why collection timing cannot be asserted deterministically.","Review logs for secrets and define which error details may safely reach a user."],
"exercise":"Implement a parser that preserves the original cause, maps known validation errors to safe user messages and stores non-sensitive diagnostics using object-keyed metadata. Include tests for malformed and valid payloads.",
"question":"How should application errors preserve low-level causes, and what guarantees does WeakMap provide for memory behavior?",
"short":"Wrap an underlying exception with an Error that includes a `cause` so diagnostic context is preserved. WeakMap holds keys weakly and is not enumerable, but applications cannot use it to observe or force garbage-collection timing.",
"detailed":"A boundary layer can translate a low-level exception into domain context while chaining the cause for logs and diagnostics. It should catch only errors it can handle and avoid exposing sensitive details to callers. Garbage collection reclaims unreachable objects at runtime-controlled times. WeakMap keys are weakly held and cannot be enumerated, which is useful for metadata without a strong ownership list; it does not guarantee when collection happens. Resource cleanup must use explicit lifecycle APIs rather than waiting for GC.",
"follow":["Why use Error cause?","When should an exception be translated?","Can WeakMap keys be enumerated?","Why is garbage-collection timing not a business-logic contract?"]},
"browser-apis-and-dom-host-environment": {
"refs":[
("Document.querySelector()","https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector","Selecting the first element matching a CSS selector"),
("EventTarget.addEventListener()","https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener","Event listener registration, options and abortable listeners"),
("AbortController","https://developer.mozilla.org/en-US/docs/Web/API/AbortController","AbortController and AbortSignal lifecycle for cancellable operations"),
],
"concept":"The DOM is a browser host API, not part of the ECMAScript language core. `querySelector` returns the first matching element or null. Event listeners should be attached to the intended target and removed when their lifecycle ends; an AbortSignal can own listener cleanup. Browser globals such as `document` must not be assumed in Node.js or worker environments.",
"code":"import assert from 'node:assert/strict';\n\nfunction bindSearch(root, onSearch) {\n  const input = root.querySelector('[data-search]');\n  const button = root.querySelector('[data-submit]');\n  if (!input || !button) throw new Error('Search form elements are missing');\n  const controller = new AbortController();\n  button.addEventListener('click', () => onSearch(input.value.trim()), { signal: controller.signal });\n  return () => controller.abort();\n}\n\nclass MockButton extends EventTarget {}\nconst input = { value: '  codivara  ' };\nconst button = new MockButton();\nconst root = { querySelector: (selector) => selector === '[data-search]' ? input : selector === '[data-submit]' ? button : null };\nconst calls = [];\nconst dispose = bindSearch(root, (term) => calls.push(term));\nbutton.dispatchEvent(new Event('click'));\ndispose();\nbutton.dispatchEvent(new Event('click'));\nassert.deepEqual(calls, ['codivara']);\nconsole.log('mock-dom-listener=once; abort-cleanup=passed');",
"why":"The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal. The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.",
"boundary":"Selectors can return null, multiple matches require `querySelectorAll`, and event listeners can leak when component lifecycles are not cleaned up. A mock cannot validate layout, bubbling, focus, accessibility tree, browser CSP, cross-origin fetch or real DOM integration; those require browser automation on supported engines.",
"mistakes":["Assuming `document` exists in every JavaScript runtime.","Ignoring the null result from `querySelector`.","Attaching listeners without a disposal/lifecycle strategy.","Treating a mocked EventTarget test as a real browser integration pass."],
"goal":"Create a lifecycle-safe DOM event binding and distinguish mocked contract tests from real browser verification.",
"prereq":"HTML elements, CSS selectors, event listeners and basic JavaScript modules.",
"steps":["Create a form with the two data attributes used by the function.","Call the function with the form as the root and verify trimmed input reaches the callback.","Test missing input and missing button behavior.","Call the returned cleanup function and verify later clicks no longer invoke the callback.","Repeat in a real browser with keyboard, focus, accessibility and browser-engine tests before production use."],
"exercise":"Build a search form component that validates missing DOM elements, handles keyboard and button submission once, aborts listeners on teardown and passes real browser tests in Chromium and Firefox.",
"question":"Why is DOM code host-specific, and how should event listener lifetimes be controlled?",
"short":"The DOM is a browser API, not part of ECMAScript. `querySelector` can return null, and listeners should be registered with an explicit lifecycle; an AbortController can remove listeners registered with its signal. A Node mock is not a substitute for real browser tests.",
"detailed":"The document and element APIs exist in browser host environments. Code should query within a known root, validate required elements and avoid assuming browser globals in server-side JavaScript. Event listeners retain callback references and can outlive the intended component if not removed. AbortSignal options provide a lifecycle mechanism. Tests should cover null selectors, keyboard interaction, focus, accessibility and actual browsers; a mock only validates a narrower contract.",
"follow":["What does querySelector return when there is no match?","When should querySelectorAll be used?","How does AbortSignal remove listeners?","Why is a DOM mock insufficient for browser compatibility?"],
"executionClass":"PASSED_LOCAL_MOCKED_DOM_ONLY"},
"node-js-apis-and-runtime-host-environment": {
"refs":[
("File system","https://nodejs.org/docs/latest-v22.x/api/fs.html","Node.js v22 file-system APIs and promise-based operations"),
("Events","https://nodejs.org/docs/latest-v22.x/api/events.html","EventEmitter, event dispatch and once-based promise handling"),
("Process","https://nodejs.org/docs/latest-v22.x/api/process.html","Process runtime information and process lifecycle"),
],
"concept":"Node.js supplies server-side host APIs such as `node:fs/promises`, events and process metadata. These modules are not browser Web APIs and should be imported explicitly. File operations are asynchronous when using the promise API; code must still define path boundaries, collision behavior, cleanup and error handling. Runtime version data is operational evidence, not a guarantee that every platform behaves identically.",
"code":"import assert from 'node:assert/strict';\nimport { mkdtemp, writeFile, readFile, rm } from 'node:fs/promises';\nimport { tmpdir } from 'node:os';\nimport { join } from 'node:path';\nimport { EventEmitter, once } from 'node:events';\n\nconst directory = await mkdtemp(join(tmpdir(), 'codivara-node-'));\ntry {\n  const file = join(directory, 'record.txt');\n  await writeFile(file, 'ready\\n', { flag: 'wx' });\n  assert.equal(await readFile(file, 'utf8'), 'ready\\n');\n  const emitter = new EventEmitter();\n  const delivered = once(emitter, 'ready');\n  emitter.emit('ready', { id: 7 });\n  const [payload] = await delivered;\n  assert.deepEqual(payload, { id: 7 });\n  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);\n} finally {\n  await rm(directory, { recursive: true, force: true });\n}",
"why":"The example uses Node's promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`. The `finally` block removes the temporary directory regardless of success or failure.",
"boundary":"The `wx` flag prevents silently overwriting an existing file, but the example's temporary directory is not a substitute for validating user-supplied paths in a production service. File permissions, symlinks, path traversal, process termination and platform behavior must be considered at real trust boundaries.",
"mistakes":["Assuming Node built-in modules exist in a browser.","Using synchronous file APIs on latency-sensitive server request paths without a measured reason.","Trusting a user-provided path without root confinement and symlink-aware design.","Forgetting cleanup on error or process shutdown."],
"goal":"Use Node built-in asynchronous file and event APIs with unique temporary storage and reliable cleanup.",
"prereq":"Node.js 22.x, ECMAScript modules, promises and basic filesystem concepts.",
"steps":["Run the sample with Node.js 22.x and record `process.versions.node`.","Inspect the exclusive-create flag and verify that a second write to the same path fails.","Await an event using `events.once` and inspect its emitted arguments.","Force a controlled file error and confirm the temporary directory cleanup still runs.","For production, design allowed-root checks and safe file names before accepting external paths."],
"exercise":"Implement a temporary upload staging helper that uses an allowlisted directory, exclusive file creation, bounded file sizes, cleanup on all outcomes and explicit handling for permission and disk errors.",
"question":"How do Node.js host APIs differ from ECMAScript features and browser Web APIs?",
"short":"ECMAScript specifies language behavior; Node.js adds host modules such as `node:fs/promises`, `node:events` and `process`. Browser APIs such as `document` are not generally available in Node. Applications should label their runtime dependency and test it in that host.",
"detailed":"Node exposes built-in modules for file I/O, networking, events, process lifecycle and other server-side capabilities. Importing `node:` specifiers makes the runtime dependency explicit. Promise-based APIs allow asynchronous control flow, but do not remove the need for validation, path confinement, resource cleanup or error handling. Code intended to run in both browser and Node environments should isolate host-specific adapters behind explicit interfaces and run integration tests in each target host.",
"follow":["What is the benefit of a `node:` module specifier?","How does fs/promises differ from synchronous fs calls?","What does events.once return?","Why is path validation still required in Node applications?"]},
}


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def md_refs(refs):
    return "\n".join(f"- [{title}]({url}) — {section}." for title,url,section in refs)

def block(code):
    return f"```javascript\n{code}\n```"

def topic_title(slug):
    lang = next(x for x in CATALOGUE["languages"] if x["slug"] == LANG)
    return next(x["title"] for x in lang["topics"] if x["slug"] == slug)

CATALOGUE_PATH = ROOT / "content/source-catalogue.json"
CATALOGUE = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
lang_entry = next(x for x in CATALOGUE["languages"] if x["slug"] == LANG)
lang_entry["contentRevisionStatus"] = "DRAFT_CONTENT_AUTHORED_WITH_EXACT_SOURCE_SECTIONS_CHECKED"
lang_entry["editorialReviewStatus"] = "PENDING_INDEPENDENT_REVIEW"
lang_entry["trustedRunnerStatus"] = "PENDING_FOR_ALL_CODE_BEARING_RECORDS"

results = {}
for slug, data in T.items():
    code = data["code"]
    digest = sha(code)
    title = topic_title(slug)
    folder = ROOT / "content/library" / LANG / slug
    folder.mkdir(parents=True, exist_ok=True)
    links = md_refs(data["refs"])
    source_section = f"## Source sections checked\n{links}"
    gate = "\n\n---\nStatus: DRAFT\nLanguage: JavaScript\nCode SHA-256: `" + digest + "`\nCode verification: PENDING_TRUSTED_RUNNER\nEditorial review: PENDING_INDEPENDENT_REVIEW\nPublication: NOT_PUBLISHED\n"
    reference = f"""# {title} — JavaScript reference

## Core contract
{data['concept']}

## Worked example
{block(code)}

## Why the example works
{data['why']}

## Boundary and failure analysis
{data['boundary']}

## Common misconceptions
""" + "\n".join(f"- {x}" for x in data["mistakes"]) + f"""

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

{source_section}

Source edition: {EDITION}. Sources accessed: {ACCESS_DATE}. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.
{gate}"""
    tutorial = f"""# Practical lab: {title}

## Measurable outcome
{data['goal']}

## Prerequisites
{data['prereq']}

## Starting code
{block(code)}

## Guided investigation
""" + "\n".join(f"{i+1}. {step}" for i,step in enumerate(data["steps"])) + f"""

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
{data['exercise']}

## Evidence required before publication
- Exact sample SHA-256: `{digest}`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

{source_section}
{gate}"""
    interview = f"""# {title} — JavaScript interview

## Interview question
{data['question']}

## Short answer
{data['short']}

## Detailed answer
{data['detailed']}

## Follow-up questions
""" + "\n".join(f"{i+1}. {q}" for i,q in enumerate(data["follow"])) + f"""

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

{block(code)}

{source_section}
{gate}"""
    for kind, text in (("reference", reference), ("tutorial", tutorial), ("interview", interview)):
        (folder / f"{kind}.md").write_text(text, encoding="utf-8")
    # Persist the exact standalone runnable example; browser topic's local run is explicitly a mock.
    example_dir = ROOT / "content/examples/javascript" / slug
    example_dir.mkdir(parents=True, exist_ok=True)
    (example_dir / "index.mjs").write_text(code + "\n", encoding="utf-8")
    results[slug] = {"codeSha256": digest, "references": data["refs"], "executionClass": data.get("executionClass", "PASSED_LOCAL_NODE_ONLY")}
    topic = next(x for x in lang_entry["topics"] if x["slug"] == slug)
    topic["sourceReview"] = {
        "status": "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING",
        "sourceEdition": EDITION,
        "accessedOn": ACCESS_DATE,
        "references": [{"title": title, "url": url, "section": section} for title,url,section in data["refs"]],
        "notes": "The listed official MDN, TC39 or Node.js v22 documentation pages and exact sections were opened and checked against this topic during the Session 1 research pass. Independent editorial review of each claim remains pending."
    }

CATALOGUE["contentRevision"] = "V52_JAVASCRIPT_TRACK_AUTHORED_SOURCE_SECTIONS_CHECKED_DRAFT_ONLY"
CATALOGUE_PATH.write_text(json.dumps(CATALOGUE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

source_map = {
    "revision": "javascript-track-source-mapping-v1",
    "language": "JavaScript",
    "sourceEdition": EDITION,
    "accessedOn": ACCESS_DATE,
    "topicCount": 12,
    "topics": {slug: [{"title": a, "url": b, "section": c, "role": "official language/host documentation"} for a,b,c in data["refs"]] for slug,data in T.items()},
    "status": "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING",
    "limitations": ["Source mapping does not constitute independent editorial approval.", "Local Node.js execution does not constitute Codivara trusted-runner evidence.", "The browser API topic was exercised only against a Node EventTarget mock; real browser testing is pending.", "All content remains DRAFT and unpublished."]
}
(ROOT / "content/javascript-track-source-mapping-v1.json").write_text(json.dumps(source_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Construct a deliberately scoped UPDATE-only migration. Existing content IDs/relationships remain stable.
def q(value):
    if value is None: return "NULL"
    return "'" + str(value).replace("\\", "\\\\").replace("'", "''") + "'"

def update_record(table, slug, record_suffix, fields):
    record_slug = {"reference": f"{slug}-reference", "tutorial": f"{slug}-practical-lab", "interview": f"{slug}-interview"}[record_suffix]
    return "\n".join([
        f"UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id",
        "SET " + ",\n    ".join(f"x.{key}={q(value)}" for key,value in fields.items()),
        f"WHERE l.slug='javascript' AND t.slug={q(slug)} AND x.slug={q(record_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';"
    ])

migration = [
    "-- Codivara V40: topic-specific JavaScript curriculum authoring and exact official source mapping.",
    "-- UPDATE-only: existing topic/content IDs and relationships are preserved.",
    "-- Every record remains DRAFT; trusted-runner, browser-runner and editorial gates remain pending.",
    "-- Apply only after a verified MySQL 8.4 backup and clean/existing-schema rehearsal.",
    "SET NAMES utf8mb4;"
]
for slug, data in T.items():
    title = topic_title(slug)
    folder = ROOT / "content/library/javascript" / slug
    ref_text = (folder / "reference.md").read_text(encoding="utf-8")
    tut_text = (folder / "tutorial.md").read_text(encoding="utf-8")
    int_text = (folder / "interview.md").read_text(encoding="utf-8")
    code = data["code"]
    digest = sha(code)
    primary = data["refs"][0]
    mistakes = "\n".join("- " + item for item in data["mistakes"])
    practices = "\n".join("- " + item for item in [
        "Separate ECMAScript semantics from browser/Node host behavior.",
        "Define and test normal, boundary and failure paths.",
        "Record exact source hash, runtime and trusted-runner evidence before publication.",
        "Preserve error causes and release resources on all paths."
    ])
    summary = f"{title} in JavaScript: topic-specific explanation, host/runtime boundaries, practical investigation and a tested local sample."
    migration.append(update_record("language_reference_articles", slug, "reference", {
        "title": f"{title} — JavaScript reference", "summary": summary, "content_markdown": ref_text,
        "code_language": "JavaScript", "language_version": "ECMAScript 2026 / Node.js 22.x", "code_example": code,
        "expected_output": None, "explanation": data["why"], "common_mistakes": mistakes, "best_practices": practices,
        "official_source_url": primary[1], "code_sha256": digest, "review_status": "DRAFT",
        "code_verification_status": "PENDING", "status": "DRAFT"
    }))
    migration.append(update_record("tutorials", slug, "tutorial", {
        "title": f"{title} — practical JavaScript lab", "summary": summary,
        "difficulty": next(x["level"] for x in lang_entry["topics"] if x["slug"] == slug),
        "estimated_minutes": 45, "prerequisites": data["prereq"], "content_markdown": tut_text,
        "code_language": "JavaScript", "language_version": "ECMAScript 2026 / Node.js 22.x", "code_example": code,
        "expected_output": None, "walkthrough": data["why"], "project_exercise": data["exercise"],
        "official_source_url": primary[1], "review_status": "DRAFT", "code_verification_status": "PENDING",
        "status": "DRAFT", "code_sha256": digest
    }))
    migration.append(update_record("interview_questions", slug, "interview", {
        "title": f"{title} — JavaScript interview", "question_text": data["question"],
        "short_answer": data["short"], "detailed_answer": data["detailed"],
        "difficulty": next(x["level"] for x in lang_entry["topics"] if x["slug"] == slug),
        "experience_level": "FRESHER", "code_language": "JavaScript", "language_version": "ECMAScript 2026 / Node.js 22.x",
        "code_example": code, "expected_output": None, "follow_up_questions": "\n".join(f"{i+1}. {x}" for i,x in enumerate(data["follow"])),
        "interviewer_intent": f"Assess topic-specific JavaScript reasoning about {title}, host boundaries and evidence-based validation.",
        "official_source_url": primary[1], "review_status": "DRAFT", "code_verification_status": "NOT_APPLICABLE", "status": "DRAFT"
    }))
    for kind, table, suffix, row_slug in [
        ("REFERENCE", "language_reference_articles", "reference", f"{slug}-reference"),
        ("TUTORIAL", "tutorials", "tutorial", f"{slug}-practical-lab"),
        ("INTERVIEW", "interview_questions", "interview", f"{slug}-interview"),
    ]:
        migration.append("\n".join([
            "UPDATE learning_content_sources s",
            f"SET s.source_title={q(primary[0])}, s.source_url={q(primary[1])}, s.source_section_hint={q(primary[2])},",
            f"    s.source_version={q('ECMAScript 2026 / Node.js v22.x')}, s.source_review_status='PENDING', s.source_reviewed_by=NULL,",
            "    s.source_reviewed_at=NULL, s.source_review_notes=NULL",
            f"WHERE s.content_type='{kind}' AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug='javascript') AND slug={q(row_slug)})",
            f"  AND s.source_url={q(BASE_SOURCE)};"
        ]))

MIG = ROOT / "backend/src/main/resources/db/migration/V40__author_javascript_learning_track.sql"
MIG.write_text("\n\n".join(migration) + "\n", encoding="utf-8")

print("JavaScript topics authored:", len(T))
print("JavaScript Markdown records rewritten:", len(T) * 3)
print("Official source sections mapped:", sum(len(x["refs"]) for x in T.values()))
print("Standalone Node/browser-mock examples written:", len(T))
print("V40 migration statements:", sum(1 for x in migration if x.startswith(("UPDATE ", "SET NAMES"))))
print("All records remain DRAFT; no environment files were read.")
