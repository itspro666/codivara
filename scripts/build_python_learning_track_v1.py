#!/usr/bin/env python3
"""Build the first source-reviewed Codivara language-track revision: Python.

This is an additive content revision for the existing 12 Python curriculum topics.
It preserves all content IDs and DRAFT/review/code-verification states. The companion
Flyway V37 migration updates only matching existing DRAFT rows and their source
metadata. It never edits an applied migration or publishes content.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content/library/python"
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
ACCESSED = "2026-11-15"
DOC_VERSION = "Python 3.15.2 documentation snapshot"
CODE_VERSION = "CPython 3.13.5 local execution; target runtime pin pending"

TRACK = [
    {
        "slug": "getting-started-and-execution",
        "title": "Getting started and execution",
        "level": "BEGINNER",
        "primary": {"title": "Python Language Reference — Execution model", "url": "https://docs.python.org/3.15/reference/executionmodel.html", "section": "§4.1 Structure of a program; §4.4 Runtime components"},
        "sources": [
            {"title": "Python Language Reference — Execution model", "url": "https://docs.python.org/3.15/reference/executionmodel.html", "section": "§4.1 Structure of a program; §4.4 Runtime components"},
            {"title": "Python Tutorial — Using the Python Interpreter", "url": "https://docs.python.org/3.15/tutorial/interpreter.html", "section": "§2.1 Invoking the Interpreter"},
        ],
        "concept": "A Python program is executed as code blocks, including module bodies, function bodies and class definitions. The interpreter creates execution frames for those blocks. A module run as the top-level program is named `__main__`; importing that same module normally executes its top-level statements under its module name instead. This distinction is why reusable modules should define functions and classes at import time but put command-line startup behind an `if __name__ == \"__main__\":` guard.\n\nThe interpreter is a program launched by the operating system. Command-line options, the current working directory, environment, import path and the selected Python executable influence how a script is found and run. Those are execution-environment concerns, not all language semantics. Prefer `python -m package.module` when you want Python to resolve a module within a package context; invoking a file path directly can give a different `sys.path[0]`.\n\nA useful mental model is: the shell selects an interpreter process, the interpreter locates and compiles source as needed, then executes code blocks in frames with namespaces. A successful launch does not prove that all imports, runtime dependencies, filesystem permissions or external services will be available later.",
        "example": "def main() -> None:\n    print(\"Codivara script entry\")\n\n\nif __name__ == \"__main__\":\n    main()",
        "explanation": "When this file is executed as the top-level script, its module name is `__main__` and `main()` runs. When imported by another module, the function is defined but the guarded call is skipped. This makes the file importable without triggering command-line behavior.",
        "edge": ["Importing a module executes its top-level statements once per module cache entry; import-time network calls, file writes and expensive work create surprising side effects.", "The `__main__` guard does not make code safe to import if side effects already occur before the guard.", "A script can launch successfully and still fail later because its working directory, permissions or dependencies differ."],
        "mistakes": ["Confusing the Python interpreter with the shell or operating system.", "Assuming direct file execution and `-m` package execution always produce identical import paths.", "Putting application startup, prompts or network calls at module import time."],
        "practice": ["Pin the interpreter executable and version in development and CI instructions.", "Keep import-time work declarative; put side effects in explicit entry points.", "Use a package-aware launch command for package modules and test both import and script behavior."],
        "goal": "Create one file that can be imported by tests and also launched as a command-line program without starting twice.",
        "prereq": "A terminal, a Python 3 interpreter and familiarity with functions and module files.",
        "steps": ["Define the reusable work inside `main()` rather than at module scope.", "Add the `__main__` guard so only top-level script execution calls the entry point.", "Run the file directly and observe the entry-point message.", "Import the file from a second Python process; confirm import defines `main` without printing the message.", "Repeat with `python -m package.module` when the file belongs to a package."],
        "exercise": "Create a small report module that exposes `build_report(rows)` and a CLI `main()`. Add a test that imports `build_report` and prove the test import does not print, prompt or write files.",
        "question": "What is the purpose of the `if __name__ == \"__main__\":` guard, and what still executes when a module is imported?",
        "short": "Python assigns `__main__` to the module used as the top-level program. The guard runs startup code only in that case; module-level statements above the guard still execute during import.",
        "detailed": "A module is a code block with its own global namespace. When a file is executed as the program, its `__name__` is `__main__`; when imported, the module is normally named by its import name and cached in `sys.modules`. A guard around the entry-point call keeps reusable definitions importable without launching the application. It does not suppress other top-level code, so imports should avoid hidden side effects. For package applications, `python -m package.module` uses the import machinery and can establish package context more consistently than running an internal file path directly. The correct choice depends on packaging and deployment, not on a universal rule that one command is always superior.",
        "follow": ["Why can direct execution of a package file break a relative import?", "What does Python place in `sys.modules`, and how does it affect repeated imports?", "Which work belongs at import time and which belongs in `main()`?", "How would you test import side effects?"],
        "intent": "Checks whether a candidate understands Python's module execution model and can design import-safe application entry points rather than memorizing the guard syntax.",
    },
    {
        "slug": "names-objects-and-built-in-types",
        "title": "Names, objects and built-in types",
        "level": "BEGINNER",
        "primary": {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.1 Objects, values and types; §3.2 The standard type hierarchy"},
        "sources": [
            {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.1 Objects, values and types"},
            {"title": "Python Library Reference — Built-in Types", "url": "https://docs.python.org/3.15/library/stdtypes.html", "section": "Truth Value Testing; Numeric Types; Sequence Types; Mapping Types"},
        ],
        "concept": "Python variables are names bound to objects; assignment does not copy an object. Every object has an identity, a type and a value. Identity remains stable during an object's lifetime, while the value of a mutable object can change. A list, for example, can be modified in place; a tuple cannot have its item references replaced, although a tuple may contain a mutable object whose own state changes.\n\nEquality (`==`) asks whether two values compare equal. Identity (`is`) asks whether two expressions refer to the same object. Use identity checks for singletons such as `None`, not as a substitute for value comparison. A type controls supported operations, and built-in types have documented behavior for truth testing, comparison, iteration and mutability.\n\nThe key mental model is a graph of names and references pointing to objects. Two names may point to one mutable object, so a mutation through either name is visible through the other. A shallow copy creates a new outer container but still shares nested objects; deep copying has different cost and semantics and should not be automatic.",
        "example": "original = [\"red\"]\nalias = original\nalias.append(\"blue\")\n\nprint(original)\nprint(original is alias)\nprint(original == [\"red\", \"blue\"])",
        "explanation": "The assignment to `alias` binds a second name to the same list. Appending through `alias` mutates that shared object. Identity and equality are both true here, but they answer different questions.",
        "edge": ["`is` may appear true for some equal immutable values because implementations can reuse objects; never rely on interning for program logic.", "A tuple is immutable as a container, but an object stored inside it may still be mutable.", "`bool` is a subclass of `int`; validation that requires an integer but forbids booleans should test for `bool` explicitly."],
        "mistakes": ["Assuming `b = a` creates an independent copy.", "Using `is` to compare strings, numbers or container values.", "Calling a tuple containing a list deeply immutable.", "Assuming all objects are truthy or that a false-like value is necessarily `None`."],
        "practice": ["Document whether a function mutates an input or returns a new value.", "Use immutable value objects where shared mutation would be risky.", "Use `is None` for sentinel checks and `==` for value equality.", "Choose shallow or deep copying based on the nested ownership model."],
        "goal": "Predict aliasing and mutation behavior, then write a defensive function that does not unexpectedly mutate caller-owned data.",
        "prereq": "Basic Python assignment, lists, tuples and function calls.",
        "steps": ["Bind two names to one list and inspect identity with `is`.", "Mutate through the second name and inspect the first name.", "Create a shallow copy with `list(original)` and show that the outer list is different.", "Add a nested list to the source and demonstrate that a shallow copy still shares that inner list.", "Choose an explicit copy or immutable representation for the function's ownership contract."],
        "exercise": "Implement `normalise_tags(tags)` so it returns a new list of stripped, non-empty tags without mutating the caller's list. Test empty input, whitespace-only values and repeated references to the original list.",
        "question": "Explain the difference between assignment, equality, identity and copying for a mutable Python object.",
        "short": "Assignment binds another name to an object; `==` compares values, `is` compares identity, and copying creates another object at some level. A shallow copy does not recursively copy nested objects.",
        "detailed": "Python's data model represents program data as objects. Names are bindings, not boxes that own independent values. When two names reference one list, an in-place mutation through either name is visible through both. Equality is delegated to the operands' comparison behavior and can be customized; identity is an object-identity test. Use `is None` for the singleton sentinel, but use `==` for ordinary value comparison. Copying needs an explicit depth decision: a shallow list copy creates a new outer list but preserves references to nested values. Deep copying can be expensive or inappropriate for objects representing files, sockets, caches or other external resources. API design should state mutation and ownership expectations.",
        "follow": ["Why is `is` appropriate for `None` but not string equality?", "What does a shallow copy do to a list of lists?", "How can a function avoid mutating a caller-owned list?", "Why can `bool` pass an `isinstance(value, int)` check?"],
        "intent": "Tests precise reasoning about Python's object model and whether the candidate can identify aliasing bugs and choose an appropriate API ownership contract.",
    },
    {
        "slug": "expressions-operators-and-control-flow",
        "title": "Expressions, operators and control flow",
        "level": "BEGINNER",
        "primary": {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.1 The if statement; §8.2 The while statement; §8.3 The for statement"},
        "sources": [
            {"title": "Python Language Reference — Expressions", "url": "https://docs.python.org/3.15/reference/expressions.html", "section": "Arithmetic conversions; Boolean operations; Comparisons; Operator precedence"},
            {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.1 if; §8.2 while; §8.3 for"},
        ],
        "concept": "An expression produces a value; a statement performs an action such as binding a name or selecting a control-flow path. Python defines operator precedence, associativity and evaluation behavior. Parentheses should be used when they make business rules easier to read, even when precedence is already known. Comparisons can be chained (`low <= value < high`) and are not simply textual rewrites into independent comparisons.\n\nThe Boolean operators `and` and `or` short-circuit: the right operand is evaluated only when needed. They return one of their operands rather than necessarily returning a `bool`, which is useful for fallback expressions but can surprise code that expects a strict Boolean. Conditions use truth-value testing, so empty containers and numeric zero are false-like; a check for presence should be chosen carefully when zero or an empty string is a valid value.\n\n`if`, `for` and `while` compound statements control execution. A `for` loop requests items from an iterator until it is exhausted; it is not limited to numeric ranges. A `while` loop repeats while its condition is truthy and needs a progress condition or explicit exit to avoid an infinite loop. Validate inputs before applying business rules, and test exact boundaries.",
        "example": "def discount_cents(subtotal_cents: int, member: bool) -> int:\n    if subtotal_cents < 0:\n        raise ValueError(\"subtotal cannot be negative\")\n    if member or subtotal_cents >= 10_000:\n        return subtotal_cents * 9 // 10\n    return subtotal_cents\n\n\nfor subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):\n    print(discount_cents(subtotal, member))",
        "explanation": "The rule has an explicit invalid-input path and a threshold boundary. Integer cents avoid introducing binary floating-point rounding into this illustrative money calculation. The `or` expression short-circuits when `member` is already true.",
        "edge": ["A total of exactly 10,000 cents qualifies because the condition is `>=`, not `>`.", "Negative values are rejected before the discount rule is evaluated.", "Truth-value testing treats zero and empty containers as false; use explicit `is None` or length checks when those values are meaningful."],
        "mistakes": ["Forgetting operator precedence or relying on an opaque compound condition.", "Using `or` as if it always returned `True` or `False`.", "Using floating-point values for exact currency arithmetic without a rounding policy.", "Writing loops without a termination condition or progress invariant."],
        "practice": ["Name complex conditions and split rules into small functions.", "Test values immediately below, at and above every threshold.", "Use integer minor units or `decimal.Decimal` for monetary calculations.", "Prefer `for` over manually managed index loops when iterating an iterable."],
        "goal": "Encode a business rule with an explicit validation path and prove its threshold behavior using boundary tests.",
        "prereq": "Integer values, Boolean expressions, function definitions and `for` loops.",
        "steps": ["Read the function contract: the input is a non-negative integer number of cents.", "Trace each input through validation and the short-circuiting membership/threshold condition.", "Run the three included examples and compare their results to the rule.", "Add tests for -1, 9,999, 10,000 and 10,001 cents.", "Refactor the condition into a named predicate only if it improves readability without changing behavior."],
        "exercise": "Add a maximum discount cap and a separate rule for an empty cart. Specify how the new rules interact, then add tests for every boundary and for both Boolean branches.",
        "question": "How do Python's `and` and `or` operators evaluate, and how would you test a threshold-based control-flow rule?",
        "short": "`and` and `or` short-circuit and return one of their operands. A reliable threshold rule validates inputs first, makes boundary operators explicit and tests values below, at and above the boundary.",
        "detailed": "Python conditions use truth-value testing, not just literal `True` or `False`. `and` evaluates its right operand only when the left operand is truthy; `or` evaluates its right operand only when the left operand is false-like. The result is an operand, so an expression such as `value or fallback` may return a non-Boolean object. `if`, `for` and `while` control execution using expressions and suites. Chained comparisons evaluate the shared operand once and express range checks clearly. For business rules, reject invalid inputs before evaluating a decision, make inclusive/exclusive boundaries deliberate, and test values immediately below, exactly at and immediately above thresholds. Avoid floats for exact financial amounts unless a decimal and rounding policy is defined.",
        "follow": ["Why does `value or default` replace a valid zero?", "How does a chained comparison differ from an `and` expression?", "What is the difference between iterating a list and iterating `range(len(list))`?", "How do you detect an off-by-one threshold defect?"],
        "intent": "Assesses operator semantics, readable control-flow design and the candidate's method for finding boundary defects in business logic.",
    },
    {
        "slug": "functions-scope-and-closures",
        "title": "Functions, scope and closures",
        "level": "INTERMEDIATE",
        "primary": {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.7 Function definitions; parameter and return semantics"},
        "sources": [
            {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.7 Function definitions"},
            {"title": "Python Language Reference — Execution model", "url": "https://docs.python.org/3.15/reference/executionmodel.html", "section": "§4.2 Naming and binding; §4.2.2 Resolution of names"},
        ],
        "concept": "A function definition creates a function object and binds it to a name. Calling it creates a new execution frame with local bindings for parameters and local variables. Python resolves names using the nested-scope rules commonly summarized as Local, Enclosing, Global and Builtins (LEGB). A name assigned anywhere in a function body is normally treated as local throughout that function unless declared `global` or `nonlocal`. Reading such a name before its local binding can raise `UnboundLocalError`.\n\nA closure is a function together with references to bindings from an enclosing scope. It does not freeze a copy of each value; it retains access to the captured cell. `nonlocal` lets an inner function rebind a name in the nearest enclosing function scope, while `global` targets the module namespace. Default argument expressions are evaluated when the `def` statement executes, not on every call, so mutable defaults can accidentally share state.\n\nFunctions should have explicit input/output contracts, avoid hidden shared state and raise meaningful exceptions for invalid input. Type annotations document intent and support external tools but do not generally enforce runtime types. Keep callbacks and closures short enough that their captured state and lifetime are obvious.",
        "example": "def make_counter(start: int = 0):\n    count = start\n\n    def increment(step: int = 1) -> int:\n        nonlocal count\n        count += step\n        return count\n\n    return increment\n\n\ncounter = make_counter(2)\nprint(counter())\nprint(counter(3))",
        "explanation": "Each call to `make_counter` creates a new enclosing scope and a new `count` binding. The returned inner function retains that binding. `nonlocal` rebinds the captured variable instead of creating a new local `count`.",
        "edge": ["A closure keeps the captured binding alive after the outer function returns.", "A loop that creates callbacks can capture the same changing loop variable; bind the intended value or use a helper scope.", "A mutable default argument is shared across calls because it is created once when the function is defined."],
        "mistakes": ["Assuming closures take an immutable snapshot of a variable's value.", "Using `global` where `nonlocal` is the correct nested-scope operation.", "Using a list or dictionary as a default argument to accumulate per-call state.", "Assuming annotations reject invalid runtime values."],
        "practice": ["Use `None` as a sentinel when a mutable default is required, then create the new container inside the function.", "Keep closure state minimal and expose a clear interface.", "Prefer explicit parameters and return values over hidden module-level mutation.", "Test repeated calls and independent instances of a closure."],
        "goal": "Build a stateful callable with a closure and verify that separate factory calls do not share state.",
        "prereq": "Function calls, local variables, parameters, return values and nested functions.",
        "steps": ["Read `make_counter` and identify the outer and inner function scopes.", "Call the factory twice and store the returned functions separately.", "Increment each counter and prove that the captured `count` cells are independent.", "Try a negative step and decide whether the API should allow it or validate it.", "Add a test showing the returned function remains usable after the factory frame has returned."],
        "exercise": "Implement `make_rate_limiter(limit)` as a closure that counts accepted calls. Define whether a rejected call changes the count and test that separate limiters have independent state.",
        "question": "What is a closure in Python, and how do `nonlocal` and the default-argument evaluation rule affect it?",
        "short": "A closure retains access to bindings from an enclosing function scope. `nonlocal` rebinds an enclosing local name. Default argument expressions are evaluated once when the function is defined, so mutable defaults can be shared unexpectedly.",
        "detailed": "A nested function can refer to names in an enclosing function's scope. Python retains the relevant closure cells when the inner function outlives the outer call. Reading a captured value is different from rebinding it: `nonlocal` declares that assignments target the nearest enclosing function binding. Without that declaration, an assignment makes the name local in the current function. Default parameter expressions are evaluated when the `def` statement runs, so `def add(item, items=[])` reuses the same list across calls. Use a `None` sentinel and allocate a new list inside the function when per-call state is intended. Closures are useful for encapsulating small stateful callables, but large or long-lived hidden state may be clearer as an object.",
        "follow": ["Why can reading a name before assignment cause `UnboundLocalError`?", "When should a closure be replaced by a class?", "How would you fix a mutable default argument?", "What does a closure retain after its outer function returns?"],
        "intent": "Checks practical knowledge of lexical scope, function object behavior and common state-sharing bugs in callbacks and APIs.",
    },
    {
        "slug": "collections-comprehensions-and-iterators",
        "title": "Collections, comprehensions and iterators",
        "level": "INTERMEDIATE",
        "primary": {"title": "Python Tutorial — Data Structures", "url": "https://docs.python.org/3.15/tutorial/datastructures.html", "section": "§5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques"},
        "sources": [
            {"title": "Python Tutorial — Data Structures", "url": "https://docs.python.org/3.15/tutorial/datastructures.html", "section": "§5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques"},
            {"title": "Python Language Reference — Expressions", "url": "https://docs.python.org/3.15/reference/expressions.html", "section": "List displays; comprehensions; generator expressions"},
            {"title": "Python Library Reference — Built-in Types", "url": "https://docs.python.org/3.15/library/stdtypes.html", "section": "Sequence Types; Set Types; Mapping Types"},
        ],
        "concept": "Choose a collection based on the operations and invariants the program needs. Lists are ordered mutable sequences and allow duplicates. Tuples are immutable sequences. Dictionaries map hashable keys to values and preserve insertion order. Sets represent distinct elements and provide efficient membership operations on average. These are different abstractions, not merely interchangeable containers.\n\nAn iterable can produce an iterator; an iterator maintains iteration state and is normally consumed as values are requested. A `for` loop asks for the next item until `StopIteration` signals exhaustion. List, set and dictionary comprehensions build concrete collections. A generator expression creates a lazy iterator, so it can avoid materializing an intermediate collection but can only be consumed once. Laziness changes when work happens and when errors are raised; it is not automatically faster.\n\nA comprehension should express a clear transformation or filter. For large data streams, consider iterators and generators, but document one-shot consumption and avoid retaining unnecessary references. Dictionary/set membership depends on hashing and equality contracts: objects used as keys must remain hash-stable while stored.",
        "example": "values = [1, 2, 3, 4, 5]\nevens = [value for value in values if value % 2 == 0]\nsquared_total = sum(value * value for value in evens)\niterator = iter(evens)\n\nprint(evens)\nprint(squared_total)\nprint(next(iterator), next(iterator), next(iterator, \"done\"))",
        "explanation": "The list comprehension creates a new list of even values. The generator expression feeds values to `sum` without building a second list. The iterator is consumed one item at a time; the default passed to `next` handles normal exhaustion without raising `StopIteration` to the caller.",
        "edge": ["An iterator is usually exhausted after one complete traversal; requesting another item raises `StopIteration`.", "A generator expression is lazy, so exceptions and side effects in its expression may occur during iteration rather than at construction.", "A dictionary key must obey the hash/equality contract; mutating hash-relevant state while an object is a key can break lookup expectations."],
        "mistakes": ["Assuming a generator can be traversed repeatedly like a list.", "Building a full list when a streaming reduction is sufficient.", "Using a set when order or duplicate values are meaningful.", "Using mutable objects as dictionary keys or assuming list membership is constant-time."],
        "practice": ["Choose the narrowest collection that expresses the domain invariant.", "Use a generator for one-pass pipelines and a list when repeated access or indexing is required.", "Avoid deeply nested comprehensions; extract a named function when the transformation becomes difficult to read.", "Measure memory and runtime on representative data rather than assuming laziness is always faster."],
        "goal": "Transform a sequence, aggregate it lazily and explain which data structures are materialized and which are consumed on demand.",
        "prereq": "Lists, sets, dictionaries, `for` loops and function calls.",
        "steps": ["Create a list of integer values and filter it with a list comprehension.", "Use a generator expression to compute an aggregate without creating a second list.", "Create an iterator with `iter` and request items with `next`.", "Observe exhaustion and use the default parameter of `next` for a deliberate end marker.", "Compare the memory/retention implications of a list and an iterator for a much larger input."],
        "exercise": "Read a large text stream line by line, yield only non-empty normalized records, and count them without retaining the entire file in memory. Add a test for an empty file and a final line without a newline.",
        "question": "How do iterables, iterators, comprehensions and generator expressions differ in Python?",
        "short": "An iterable can provide an iterator; an iterator yields stateful values until exhausted. Comprehensions build collections, while generator expressions defer producing values and are usually one-shot.",
        "detailed": "A `for` loop requests an iterator from its iterable and repeatedly calls `next` until the iterator is exhausted. Lists and dictionaries are reusable collections; a generator object is a stateful iterator. A list comprehension eagerly materializes its result, while a generator expression evaluates incrementally as values are requested. Eager materialization is useful when data must be indexed, reused or inspected; lazy iteration can reduce peak memory for one-pass pipelines. Sets remove duplicates and support membership checks, while dictionaries associate keys with values. Complexity depends on the chosen collection and operation, so state average-case assumptions and measure with realistic data. Do not treat all iterators as restartable or assume lazy evaluation is automatically faster.",
        "follow": ["What happens when `next()` is called on an exhausted iterator?", "When is a list comprehension preferable to a generator expression?", "Why must dictionary keys be hashable?", "How would you process a file that is too large to fit in memory?"],
        "intent": "Evaluates whether the candidate can choose collection abstractions, reason about eager versus lazy execution and avoid memory or repeated-iteration defects.",
    },
    {
        "slug": "modules-packages-and-import-system",
        "title": "Modules, packages and import system",
        "level": "INTERMEDIATE",
        "primary": {"title": "Python Language Reference — The import system", "url": "https://docs.python.org/3.15/reference/import.html", "section": "§5 The import system; searching, loading, packages and relative imports"},
        "sources": [
            {"title": "Python Language Reference — The import system", "url": "https://docs.python.org/3.15/reference/import.html", "section": "§5 The import system; searching; loading; packages; package-relative imports"},
            {"title": "Python Tutorial — Modules", "url": "https://docs.python.org/3.15/tutorial/modules.html", "section": "Modules as scripts; packages; package search path"},
        ],
        "concept": "A module is a namespace created from a source file or another supported module provider. The `import` statement asks Python's import machinery to find and load a module, then binds a name in the importing scope. The machinery uses finders and loaders, and successfully loaded modules are normally cached in `sys.modules`. Importing a package can execute its initialization code, and importing a submodule may also bind names on the parent package.\n\nA regular package commonly contains `__init__.py`; namespace packages can span multiple locations and do not require that file. Absolute imports name a module from the import root. Relative imports are interpreted in package context and are not a general substitute for path manipulation. The current working directory and `sys.path` affect resolution, which is why ambiguous local filenames can shadow standard-library or third-party modules.\n\nThe mental model is a search-and-load pipeline followed by name binding. Do not mutate `sys.path` casually, import modules by untrusted user-controlled strings, or execute code merely to inspect an installed package. Organize package boundaries around stable responsibilities and test the package from the same installation/launch mode used in deployment.",
        "example": "import json\n\nrecord = json.loads('{\"language\": \"Python\", \"topics\": 12}')\nprint(record[\"language\"], record[\"topics\"])\nprint(json.dumps({\"active\": True}, sort_keys=True))",
        "explanation": "The `import` statement loads the standard-library `json` module and binds it to the local name `json`. The example uses its public API; the import search, module cache and name binding are handled by Python's import machinery.",
        "edge": ["A local file named `json.py`, `typing.py` or another imported module can shadow the intended module depending on the import path.", "Relative imports need package context; running an internal package file directly can make that context unavailable.", "Import-time side effects can run in a new process and complicate tests, command-line tools and application startup."],
        "mistakes": ["Treating a directory as a package without understanding regular versus namespace packages.", "Using filesystem path strings as a replacement for Python's import system.", "Assuming `import x.y` always binds the name `y` exactly as `from x import y` would.", "Running a module by file path when its relative imports require package execution context."],
        "practice": ["Use a clear package layout and non-conflicting module names.", "Keep package initialization small and avoid expensive side effects in `__init__.py`.", "Prefer explicit absolute imports for application code unless package-relative imports improve internal cohesion.", "Test from an installed package or with `python -m` rather than only from an IDE working directory."],
        "goal": "Understand a standard-library import and design a small package whose modules can be launched and imported consistently.",
        "prereq": "Functions, files, directories and basic command-line use.",
        "steps": ["Import a standard-library module and call a public function from it.", "Inspect the module name and explain the name bound by the import statement.", "Create a package with `__init__.py`, a reusable module and a separate entry-point module.", "Run the entry point with `python -m package.entry` from the project root.", "Add a test that imports the reusable module without triggering application startup."],
        "exercise": "Create a `gradebook` package with a `calculations` module and a `cli` module. Add a test that imports `calculations` and verify that the package does not print or open files on import.",
        "question": "Describe the main steps Python performs when an import statement loads a package module.",
        "short": "Python's import machinery searches for a module using finders, loads it with a loader, caches it in `sys.modules` and binds a name in the importing scope. Package context affects relative imports and parent-package behavior.",
        "detailed": "An import is not merely a filesystem read. Python consults the import system, including meta-path finders and path-based finders, to locate a module specification. A loader creates or executes the module, and the module object is commonly cached in `sys.modules` so later imports reuse it. Packages establish a namespace for submodules; regular packages usually include `__init__.py`, while namespace packages can aggregate portions from multiple locations. Relative imports are resolved from the current package, so launching a nested file directly can change or remove that context. Import path shadowing and top-level side effects are common causes of hard-to-reproduce defects. Package code should use stable names, small initialization routines and deployment-like tests.",
        "follow": ["What is the role of `sys.modules`?", "How do namespace packages differ from regular packages?", "Why can a relative import fail when a file is executed directly?", "What risks are introduced by modifying `sys.path` at runtime?"],
        "intent": "Tests the candidate's ability to explain Python's search/load/bind model and build packages that behave consistently across tests, command-line execution and deployment.",
    },
    {
        "slug": "classes-data-model-and-object-protocols",
        "title": "Classes, data model and object protocols",
        "level": "INTERMEDIATE",
        "primary": {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.3 Special method names; object customization and attribute access"},
        "sources": [
            {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.3 Special method names; basic customization; attribute access"},
            {"title": "Python Tutorial — Classes", "url": "https://docs.python.org/3.15/tutorial/classes.html", "section": "Class objects; instance objects; inheritance; iterators"},
        ],
        "concept": "A class statement executes a class body in a new namespace and creates a class object. Calling the class normally creates an instance, after which attribute lookup, method binding and special-method protocols define how the object behaves. Python's object model is intentionally extensible: iteration, length, context management, arithmetic, comparison and representation are expressed through documented protocols.\n\nSpecial methods such as `__len__` and `__iter__` are looked up according to type-level rules; assigning an arbitrary instance attribute with the same name is not generally equivalent to implementing the protocol. A method found on a class can become a bound method that carries the instance as its first argument. Inheritance and method resolution order determine which implementation is selected.\n\nUse protocols to make an object work naturally with built-in operations, but implement only the behavior the abstraction can guarantee. Avoid exposing mutable internal collections directly when callers should not mutate them. Define equality and hashing consistently if instances will be used as dictionary keys or set members.",
        "example": "class ReadingQueue:\n    def __init__(self, titles: list[str]) -> None:\n        self._titles = list(titles)\n\n    def __len__(self) -> int:\n        return len(self._titles)\n\n    def __iter__(self):\n        return iter(self._titles)\n\n\nqueue = ReadingQueue([\"Reference\", \"Tutorial\"])\nprint(len(queue))\nprint(list(queue))",
        "explanation": "`__len__` makes `len(queue)` meaningful, and `__iter__` returns an iterator over the queue's contents. The constructor copies the input list so the caller cannot mutate the queue indirectly through the original list.",
        "edge": ["A custom `__len__` should return a non-negative integer; invalid results cause built-in operations to fail.", "If `__iter__` returns the internal mutable list itself, callers can bypass the abstraction's invariants.", "Defining equality without a compatible hash policy can make objects unsuitable as mapping keys."],
        "mistakes": ["Implementing special methods only on an instance and expecting all implicit special-method lookup to use them.", "Returning a mutable internal container when the class promises encapsulation.", "Overriding `__eq__` without considering `__hash__` and mutability.", "Using inheritance when composition would keep the contract simpler."],
        "practice": ["Implement the smallest protocol that communicates the object's behavior.", "Keep invariants inside the class and expose read-only iteration where appropriate.", "Document equality, ordering and hash semantics explicitly.", "Test the object through the built-in operation that the protocol is intended to support."],
        "goal": "Implement a small iterable domain object and validate it through Python's `len` and iteration protocols.",
        "prereq": "Classes, constructors, lists, methods and `for` loops.",
        "steps": ["Create a class that owns a copy of its input data.", "Implement `__len__` and `__iter__` with their documented contracts.", "Use `len`, `list` and a `for` loop against the object without accessing its private attribute.", "Test an empty instance and prove the original input list cannot mutate the queue after construction.", "Decide whether callers need mutation methods or a read-only abstraction."],
        "exercise": "Create a `TemperatureSeries` object that supports iteration and length, validates numeric values, and exposes a mean method. Test empty input, invalid values and whether equality should compare series contents.",
        "question": "How do Python's data model and special-method protocols let a user-defined class work with built-in operations?",
        "short": "Built-in operations consult documented special-method protocols such as `__len__`, `__iter__` and `__enter__`. Implementing the protocol with its required return and error behavior lets an object participate in Python syntax and APIs.",
        "detailed": "Python classes create objects whose behavior is interpreted through protocols. For example, `len(obj)` uses the type's length protocol, and iteration obtains an iterator through the iterator protocol. Special-method lookup for implicit operations follows type-level rules, so dynamically attaching a similarly named attribute to one instance is not a general substitute for defining the method on the class. Method descriptors also explain how functions become bound methods when accessed through instances. A sound class implements only the protocols it can satisfy, protects internal invariants and considers equality/hash consistency. If objects are mutable, hash behavior requires particular care because dictionary and set keys depend on stable hashing and equality.",
        "follow": ["Why does `len(obj)` not simply read `obj.__len__` like an ordinary attribute?", "What is the difference between an iterable and an iterator?", "How does method binding supply `self`?", "What must be considered when implementing `__eq__` and `__hash__`?"],
        "intent": "Checks whether the candidate understands protocol-based design beyond syntax and can build well-behaved interoperable domain objects.",
    },
    {
        "slug": "exceptions-context-managers-and-resource-handling",
        "title": "Exceptions, context managers and resource handling",
        "level": "ADVANCED",
        "primary": {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.4 The try statement; §8.5 The with statement"},
        "sources": [
            {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "§8.4 The try statement; §8.5 The with statement"},
            {"title": "Python Library Reference — Built-in Exceptions", "url": "https://docs.python.org/3.15/library/exceptions.html", "section": "Exception hierarchy and built-in exception classes"},
            {"title": "Python Library Reference — contextlib", "url": "https://docs.python.org/3.15/library/contextlib.html", "section": "Context manager utilities and contextmanager"},
        ],
        "concept": "Exceptions represent abnormal control flow. A raised exception propagates through callers until a compatible handler is found or the program terminates. Catch the narrowest exception that the current layer can handle meaningfully; catching `BaseException` or using a bare `except` can intercept process-control exceptions and hide defects. Use `else` for work that should run only when the `try` suite completed without an exception, and `finally` for cleanup that must run during normal or exceptional exit.\n\nA context manager packages setup and cleanup around a block. On entry, the context manager's `__enter__` method runs and may provide a value to the `as` target. On exit, `__exit__` receives exception information; returning a truthy value suppresses the exception, so suppression should be deliberate. The `with` statement ensures the exit protocol runs after successful entry, including when the body raises.\n\nResource management applies to file handles, locks, temporary directories, transactions and other objects with lifecycles. Use built-in context managers or `contextlib` rather than relying on garbage collection to close resources. Do not log secrets in exception messages, and preserve the original exception chain when translating errors between application layers.",
        "example": "from pathlib import Path\nfrom tempfile import TemporaryDirectory\n\nwith TemporaryDirectory() as folder:\n    path = Path(folder) / \"lesson.txt\"\n    path.write_text(\"Codivara\\n\", encoding=\"utf-8\")\n    print(path.read_text(encoding=\"utf-8\").strip())\n\nprint(path.exists())",
        "explanation": "The temporary directory is created on entry and removed on exit. The `Path` object still exists as a Python object afterward, but the filesystem entry it named no longer exists. Text encoding is explicit so the example does not depend on a platform default.",
        "edge": ["If `__enter__` raises, the manager's `__exit__` is not called because entry did not complete.", "An `__exit__` implementation that returns true suppresses the body exception; accidental suppression can hide data loss.", "Cleanup code can itself raise and may replace or chain an exception from the body."],
        "mistakes": ["Using broad exception handlers that conceal programming errors.", "Assuming `finally` or `__exit__` automatically makes a multi-step operation transactional.", "Relying on object destruction or garbage collection to release files and locks promptly.", "Swallowing an exception without recording or handling the failed operation."],
        "practice": ["Use `with` for resources with a defined context-manager protocol.", "Catch exceptions at the layer that can add context, retry safely or recover.", "Use explicit encodings for text files.", "Preserve exception causes with `raise NewError(...) from exc` when translating errors."],
        "goal": "Use a temporary resource safely and prove that cleanup occurs after leaving the context.",
        "prereq": "Exceptions, `try`/`except`, file paths and function calls.",
        "steps": ["Create a temporary directory through `TemporaryDirectory`.", "Write and read a UTF-8 text file while inside the `with` block.", "Leave the context and check that the path no longer exists.", "Raise a controlled exception inside a second context and confirm cleanup still occurs.", "Add a failure path for a missing file and catch only `FileNotFoundError` where recovery is appropriate."],
        "exercise": "Implement a context manager for a small in-memory transaction that commits on normal exit and rolls back on an exception. Define whether cleanup errors can mask the original failure and test both paths.",
        "question": "What guarantees does a Python context manager provide, and how does exception handling interact with `__exit__`?",
        "short": "After `__enter__` succeeds, `with` guarantees that `__exit__` is invoked when the suite exits. `__exit__` can inspect an exception and suppress it by returning true, so suppression must be intentional.",
        "detailed": "A context manager separates resource acquisition from deterministic cleanup. The `with` statement evaluates the manager, resolves its entry and exit methods, calls `__enter__`, executes the body and then calls `__exit__` with exception details if the body failed. If `__exit__` returns true, the exception is suppressed; otherwise it propagates. Use context managers for files, locks, temporary directories and transaction-like resources. Exception handlers should catch errors the current layer can meaningfully recover from. A handler that catches everything can hide bugs or intercept cancellation and process-control signals. When translating an exception, preserve the cause and avoid leaking secrets through logs or messages. A context manager guarantees protocol invocation, not that every application-level operation is atomic or that cleanup itself cannot fail.",
        "follow": ["What happens if `__enter__` raises?", "When should `__exit__` suppress an exception?", "How do `else` and `finally` differ in a `try` statement?", "Why is a context manager not automatically a database transaction?"],
        "intent": "Evaluates resource-lifecycle reasoning, exception boundaries and whether the candidate understands the guarantees and limitations of context managers.",
    },
    {
        "slug": "generators-coroutines-and-asynchronous-i-o",
        "title": "Generators, coroutines and asynchronous I/O",
        "level": "ADVANCED",
        "primary": {"title": "Python Language Reference — Expressions", "url": "https://docs.python.org/3.15/reference/expressions.html", "section": "§6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generator functions"},
        "sources": [
            {"title": "Python Language Reference — Expressions", "url": "https://docs.python.org/3.15/reference/expressions.html", "section": "§6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators"},
            {"title": "Python Language Reference — Compound statements", "url": "https://docs.python.org/3.15/reference/compound_stmts.html", "section": "Coroutine function definitions; async for; async with"},
            {"title": "Python Library Reference — asyncio", "url": "https://docs.python.org/3.15/library/asyncio.html", "section": "Coroutines and Tasks; event loop; asynchronous iteration"},
        ],
        "concept": "Calling a generator function returns a generator iterator; its body begins when the iterator is advanced and pauses at each `yield`, retaining its local state. A generator is useful for incremental production of values and can keep memory use bounded. A coroutine function declared with `async def` returns a coroutine object. The coroutine runs when scheduled or awaited by an event loop; calling it alone does not execute its body to completion.\n\n`await` suspends the current coroutine while an awaitable is pending and gives the event loop an opportunity to run other ready work. This is cooperative concurrency: a coroutine that performs long CPU-bound work without awaiting can block the loop. Asynchronous generators combine `async def` and `yield`, and are consumed with `async for`. They are useful when each next item requires asynchronous work, such as waiting for an I/O operation.\n\nAsynchronous I/O is not the same as parallel CPU execution. It works best when the libraries involved expose non-blocking awaitable operations. Calling blocking file, network or CPU code directly inside a coroutine can stall all tasks on that event loop. Use timeouts, cancellation-aware cleanup and bounded concurrency in production code.",
        "example": "import asyncio\n\n\ndef batches(values: list[int], size: int):\n    for start in range(0, len(values), size):\n        yield values[start : start + size]\n\n\nasync def async_values(values: list[int]):\n    for value in values:\n        await asyncio.sleep(0)\n        yield value\n\n\nasync def main() -> None:\n    chunks = list(batches([1, 2, 3, 4, 5], 2))\n    total = 0\n    async for value in async_values([1, 2, 3]):\n        total += value\n    print(chunks, total)\n\n\nasyncio.run(main())",
        "explanation": "`batches` is a synchronous generator. `async_values` is an asynchronous generator: each iteration awaits a cooperative scheduling point before yielding. `asyncio.run` creates and manages the event loop for this top-level program.",
        "edge": ["A coroutine object that is never awaited or scheduled does not run as intended and may produce a runtime warning.", "A blocking call inside a coroutine can stall the event loop even though the function uses `async def`.", "Async generators and tasks may need explicit closure/cancellation handling when consumers stop early."],
        "mistakes": ["Assuming `async def` means CPU work runs on another thread.", "Creating a coroutine and forgetting to await or schedule it.", "Calling blocking libraries directly inside an event-loop thread.", "Assuming generator objects are reusable collections."],
        "practice": ["Use native async libraries all the way through an asynchronous call chain.", "Bound concurrent tasks and apply timeouts to external operations.", "Propagate cancellation and use `try/finally` or async context managers for cleanup.", "Use generators for incremental values and coroutines for asynchronous operations; explain which one each function returns."],
        "goal": "Build and consume both synchronous and asynchronous generators, then explain how control is transferred at each yield/await.",
        "prereq": "Functions, iterables, `for` loops and basic exception handling.",
        "steps": ["Write a generator that yields fixed-size chunks from a list.", "Iterate it and confirm that each chunk is produced only when requested.", "Write an asynchronous generator that awaits a scheduling point before yielding each value.", "Consume it with `async for` inside a coroutine.", "Run the top-level coroutine with `asyncio.run` and explain what a blocking operation would do to the event loop."],
        "exercise": "Write an async producer that reads from a bounded queue and a consumer that stops after a defined number of records. Ensure task cancellation and queue shutdown do not leave pending tasks.",
        "question": "What is the difference between a generator, a coroutine and an asynchronous generator in Python?",
        "short": "A generator yields values through an iterator protocol; a coroutine is an awaitable computation scheduled or awaited by an event loop; an asynchronous generator yields values through `async for` and can await between yields.",
        "detailed": "A generator function containing `yield` returns a generator iterator whose execution is suspended and resumed as the caller requests values. An `async def` coroutine function returns a coroutine object that must be awaited or scheduled. `await` yields control at an awaitable suspension point, allowing the event loop to run other ready tasks. An asynchronous generator combines `async def` with `yield` and is consumed asynchronously. These abstractions do not make blocking code non-blocking: CPU-heavy loops or synchronous I/O can stall an event loop. Production systems should use compatible asynchronous libraries, bound task concurrency, define timeouts, and ensure cancellation/cleanup paths are correct.",
        "follow": ["Why does calling an `async def` function not immediately run it to completion?", "What happens if a coroutine performs blocking I/O on the event-loop thread?", "When is a generator preferable to returning a list?", "How do you ensure an async generator is cleaned up when a consumer exits early?"],
        "intent": "Tests the candidate's ability to distinguish lazy iteration from asynchronous scheduling and identify event-loop starvation and lifecycle problems.",
    },
    {
        "slug": "typing-descriptors-and-metaprogramming",
        "title": "Typing, descriptors and metaprogramming",
        "level": "EXPERT",
        "primary": {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.3.2.2 Implementing Descriptors; class creation hooks and attribute access"},
        "sources": [
            {"title": "Python Language Reference — Data model", "url": "https://docs.python.org/3.15/reference/datamodel.html", "section": "§3.3.2.2 Implementing Descriptors; class creation and attribute access"},
            {"title": "Python Library Reference — typing", "url": "https://docs.python.org/3.15/library/typing.html", "section": "Support for type hints; generic types; protocols and runtime distinctions"},
        ],
        "concept": "Python's type annotations describe intended types and relationships for static-analysis tools, IDEs and documentation. The runtime does not generally enforce function or variable annotations. Runtime validation must be implemented explicitly or delegated to a library with a documented validation contract. `Any` intentionally disables many static checks; use it at well-defined boundaries rather than allowing it to spread through a codebase.\n\nA descriptor is an object stored on a class that defines attribute access behavior through methods such as `__get__`, `__set__` or `__delete__`. A descriptor with `__set__` or `__delete__` is a data descriptor and participates in attribute lookup with precedence rules distinct from ordinary instance attributes. `__set_name__` lets a descriptor learn the name assigned to it during class creation. Properties, methods and many framework fields use descriptor behavior.\n\nMetaprogramming includes decorators, class decorators, descriptors, metaclasses and class-creation hooks. These mechanisms are powerful but can make control flow and types harder to inspect. Prefer ordinary functions and classes until a repeated cross-cutting behavior genuinely benefits from a protocol-level abstraction. When runtime validation is required, make its error behavior explicit and test it independently of type checking.",
        "example": "from __future__ import annotations\n\n\nclass NonNegativeInt:\n    def __set_name__(self, owner: type, name: str) -> None:\n        self.storage_name = f\"_{name}\"\n\n    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:\n        if instance is None:\n            return self\n        return getattr(instance, self.storage_name, 0)\n\n    def __set__(self, instance: object, value: int) -> None:\n        if isinstance(value, bool) or not isinstance(value, int) or value < 0:\n            raise ValueError(\"value must be a non-negative integer\")\n        setattr(instance, self.storage_name, value)\n\n\nclass Course:\n    enrolled = NonNegativeInt()\n\n\ncourse = Course()\ncourse.enrolled = 12\nprint(course.enrolled)\ntry:\n    course.enrolled = -1\nexcept ValueError:\n    print(\"rejected\")",
        "explanation": "The descriptor learns its attribute name through `__set_name__`, stores values under a private instance attribute and validates each assignment. It deliberately rejects booleans because `bool` is a subclass of `int`.",
        "edge": ["A descriptor stored on a class is shared by instances; per-instance values belong on each instance, not in mutable descriptor state.", "The `__get__` return type differs when accessed on the class versus an instance.", "Type annotations alone do not reject invalid assignments; the descriptor's runtime check is what enforces the example's rule."],
        "mistakes": ["Assuming a type hint performs runtime validation.", "Storing per-instance state in a descriptor attribute shared by every instance.", "Ignoring data-descriptor versus non-data-descriptor lookup precedence.", "Introducing a metaclass for behavior that a decorator or ordinary helper could express more simply."],
        "practice": ["Keep type-checker assumptions and runtime validation responsibilities separate.", "Use descriptors only when repeated attribute behavior is part of a reusable abstraction.", "Test class-level and instance-level attribute access as separate cases.", "Document how the abstraction behaves with inheritance and invalid assignments."],
        "goal": "Implement a reusable data descriptor and distinguish its runtime enforcement from static type annotations.",
        "prereq": "Classes, attribute access, type annotations and exceptions.",
        "steps": ["Read the descriptor's `__set_name__`, `__get__` and `__set__` methods.", "Assign a valid integer and read it back through an instance.", "Access the descriptor through the class and explain why it returns itself.", "Try a negative value, a string and `True`; confirm each invalid value is rejected.", "Create two instances and prove their values are stored independently."],
        "exercise": "Create a reusable validated-text descriptor with a configurable minimum length. Add static annotations and runtime checks, then explain which guarantees come from each layer.",
        "question": "How does Python's descriptor protocol work, and why are type annotations not sufficient for runtime validation?",
        "short": "Descriptors customize attribute access through `__get__`, `__set__` and `__delete__`. Type annotations are metadata for tools and are not generally enforced by Python; runtime constraints need explicit validation.",
        "detailed": "A descriptor is an object placed on a class that implements one or more attribute-access methods. Data descriptors define `__set__` or `__delete__` and have precedence rules that differ from ordinary instance attributes. `__set_name__` is called during class creation and lets a descriptor identify its owning attribute name. The descriptor object is usually shared across instances, so values should be stored on each instance rather than on the descriptor itself. Type annotations serve static analysis and documentation; Python does not automatically enforce them at function calls or assignments. A robust design separates static contracts from runtime input validation. Descriptors are justified when the same validation, storage or access behavior must be reused consistently; ordinary properties or explicit methods are often easier to debug for simpler cases.",
        "follow": ["What is the difference between a data descriptor and a non-data descriptor?", "Why must descriptor instance data not be stored in the descriptor object itself?", "How does `__set_name__` support reusable descriptors?", "When is a property preferable to a custom descriptor or metaclass?"],
        "intent": "Evaluates expert-level understanding of attribute resolution, reusable runtime protocols and the boundary between static typing and runtime correctness.",
    },
    {
        "slug": "concurrency-threads-processes-and-asyncio",
        "title": "Concurrency: threads, processes and asyncio",
        "level": "ADVANCED",
        "primary": {"title": "Python Library Reference — threading", "url": "https://docs.python.org/3.15/library/threading.html", "section": "Introduction; GIL and performance considerations; ThreadPoolExecutor-related guidance"},
        "sources": [
            {"title": "Python Library Reference — threading", "url": "https://docs.python.org/3.15/library/threading.html", "section": "Introduction; GIL and performance considerations; free-threaded builds"},
            {"title": "Python Library Reference — multiprocessing", "url": "https://docs.python.org/3.15/library/multiprocessing.html", "section": "Process pools; start methods; process communication"},
            {"title": "Python Library Reference — asyncio", "url": "https://docs.python.org/3.15/library/asyncio.html", "section": "Coroutines and Tasks; event loop"},
        ],
        "concept": "Concurrency is the structuring of work so tasks can make progress during overlapping periods; parallelism is simultaneous execution. Python offers several models with different costs and failure modes. Threads share one process address space and are useful for overlapping blocking I/O, but shared mutable state requires synchronization. Processes have separate address spaces and can use multiple CPU cores, at the cost of startup, serialization and inter-process communication. `asyncio` uses cooperative scheduling: one event-loop thread runs ready coroutines and switches at awaitable suspension points.\n\nIn common GIL-enabled CPython builds, only one thread executes Python bytecode at a time, so threads are not generally the default way to parallelize CPU-bound pure-Python code. Since Python 3.13, optional free-threaded builds can disable the GIL; this is not the default build and extension compatibility and thread-safety still matter. Always record the interpreter implementation and build configuration before drawing performance conclusions.\n\nChoose a model based on workload and library compatibility. Use locks/queues or immutable messages for shared thread state, process-safe APIs for process pools, and async-native libraries in an event loop. Bound concurrency, define cancellation and timeout behavior, and avoid blocking an event loop or holding locks across slow external operations.",
        "example": "from concurrent.futures import ThreadPoolExecutor\n\n\ndef square(value: int) -> int:\n    return value * value\n\n\nwith ThreadPoolExecutor(max_workers=3) as pool:\n    results = list(pool.map(square, [1, 2, 3, 4]))\n\nprint(results)",
        "explanation": "The thread pool submits independent calls and collects results in input order. This illustrates executor lifecycle and result handling; the function is too small to demonstrate a performance benefit. Real workload selection requires measurement and consideration of GIL/build mode, I/O behavior and synchronization.",
        "edge": ["In common GIL-enabled CPython builds, Python bytecode threads do not provide general CPU parallelism; optional free-threaded builds alter this but are not the default.", "Process-pool functions and arguments generally need to be serializable under the selected start method; code should be protected from unintended re-execution on import.", "A coroutine that blocks the event-loop thread prevents other tasks on that loop from progressing."],
        "mistakes": ["Using threads, processes and asyncio as if they had identical scheduling and memory semantics.", "Assuming threads automatically make shared data safe.", "Creating unbounded tasks or processes from untrusted input.", "Benchmarking an empty or unrealistic workload and generalizing the result."],
        "practice": ["Choose concurrency primitives after classifying the work as I/O-bound, CPU-bound or coordination-bound.", "Use bounded executors, queues and semaphores to constrain resource use.", "Make shared-state ownership explicit and synchronize compound operations.", "Test cancellation, shutdown, worker failure and partial completion."],
        "goal": "Use a bounded executor and explain when a thread, process or coroutine is the appropriate unit of concurrency.",
        "prereq": "Functions, exceptions, iterables and basic operating-system process concepts.",
        "steps": ["Run the example with a bounded thread pool and inspect the returned values.", "Replace the executor with a process pool for a CPU-oriented workload and protect process entry points in an application module.", "Describe which values must cross a process boundary and why serialization matters.", "Sketch an async alternative using an awaitable I/O API rather than a blocking call.", "Add a shutdown and failure test; record runtime build details before comparing performance."],
        "exercise": "Build a bounded document-processing pipeline and compare a thread pool, process pool and async I/O client using representative workloads. Record Python build, CPU, input size, warm-up, repetitions and memory; do not report a speedup without reproducible measurements.",
        "question": "When would you choose threads, processes or asyncio in Python, and how does the CPython GIL affect that choice?",
        "short": "Threads share memory and suit blocking I/O; processes isolate memory and can parallelize CPU work; asyncio multiplexes cooperative coroutines on an event loop. Common GIL-enabled CPython builds limit Python-bytecode thread parallelism, while optional free-threaded builds change that assumption.",
        "detailed": "The concurrency model should follow the workload and its libraries. Threads can overlap blocking I/O and share objects directly, so synchronization is required for shared mutable state. Processes have independent address spaces and may use multiple cores, but values must cross a process boundary and worker lifecycle/serialization costs matter. `asyncio` schedules coroutines cooperatively; every task must reach an awaitable suspension point for other tasks to run. Blocking work on the event-loop thread stalls the loop. In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time; optional free-threaded builds have existed since Python 3.13 but are not the default and require attention to extension compatibility and thread safety. Benchmarks must record the exact interpreter build and workload. In all models, bound concurrency and test failures, cancellation and shutdown.",
        "follow": ["Why can a thread pool improve I/O throughput without speeding up CPU-bound Python loops?", "What data must be serialized for a process pool?", "What happens if a blocking function runs inside an asyncio event-loop callback?", "Which assumptions change in a free-threaded CPython build?"],
        "intent": "Tests the candidate's ability to select a concurrency model from workload constraints instead of relying on blanket claims about threads, cores or async code.",
    },
    {
        "slug": "packaging-testing-profiling-and-performance",
        "title": "Packaging, testing, profiling and performance",
        "level": "EXPERT",
        "primary": {"title": "Python Packaging User Guide — Overview and Packaging Python Projects", "url": "https://packaging.python.org/en/latest/", "section": "Overview and Flow; Tutorials; Python Packaging Specifications"},
        "sources": [
            {"title": "Python Packaging User Guide", "url": "https://packaging.python.org/en/latest/", "section": "Overview and Flow; Tutorials; Specifications"},
            {"title": "Python Library Reference — unittest", "url": "https://docs.python.org/3.15/library/unittest.html", "section": "Test fixture; test case; test suite; test runner"},
            {"title": "Python Library Reference — profiling.tracing", "url": "https://docs.python.org/3.15/library/profiling.tracing.html", "section": "Deterministic profiling"},
            {"title": "Python Library Reference — profiling.sampling", "url": "https://docs.python.org/3.15/library/profiling.sampling.html", "section": "Statistical profiling"},
        ],
        "concept": "Packaging defines how a project is described, built, installed and distributed. Modern Python projects should declare build-system and project metadata in `pyproject.toml`, specify supported Python versions and runtime dependencies, and keep development/test dependencies distinct from runtime requirements. A source tree, a built distribution and an installed environment are different artifacts; test the wheel or source distribution that users will actually install. Reproducibility also requires controlled dependency resolution and a documented build toolchain.\n\nTesting turns behavioral expectations into repeatable checks. Unit tests should isolate a behavior and cover normal, boundary and failure cases. Fixtures create and clean up resources, and test suites organize cases. A passing unit suite does not replace integration, compatibility, security or deployment tests. Avoid tests coupled to private implementation details when a stable public contract is available.\n\nPerformance work should begin with a representative workload and a measurement hypothesis. Use profiling to identify where time or memory is spent, then change one factor and repeat the measurement. The Python 3.15 documentation introduces `profiling.tracing` for deterministic profiling and `profiling.sampling` for statistical sampling; the legacy `profile` module is documented as deprecated since 3.15 and scheduled for removal in 3.17. This is version-sensitive: do not recommend a profiler based on an older tutorial without checking the target runtime's current documentation. Avoid micro-optimizing without repeatable evidence.",
        "example": "import io\nimport unittest\n\n\ndef active_names(values: list[str]) -> list[str]:\n    return [value.strip() for value in values if value.strip()]\n\n\nclass ActiveNamesTests(unittest.TestCase):\n    def test_trims_and_filters_blank_values(self) -> None:\n        self.assertEqual(active_names([\" Ada \", \"\", \"Grace\"]), [\"Ada\", \"Grace\"])\n\n    def test_empty_input(self) -> None:\n        self.assertEqual(active_names([]), [])\n\n\nsuite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)\nresult = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)\nprint(f\"tests_passed={result.testsRun}; successful={result.wasSuccessful()}\")\nif not result.wasSuccessful():\n    raise SystemExit(1)",
        "explanation": "The sample defines an observable contract and checks both a normal transformation and empty input. The test runner writes to an in-memory stream so the summary is stable; real projects should also preserve full test diagnostics and use CI exit codes.",
        "edge": ["A source checkout can pass tests while the built wheel omits required package data or dependencies.", "Tests that share mutable global state can pass alone and fail in a suite due to order dependence.", "Timing results vary with interpreter build, operating system, CPU load, warm-up and input distribution.", "Python 3.15's profiler module names differ from older versions: `profile` is deprecated there, while `profiling.tracing` and `profiling.sampling` are the new documented modules."],
        "mistakes": ["Treating `pip install -e .` as proof that a built wheel is correct.", "Testing only the happy path and ignoring validation or cleanup failures.", "Using benchmarks with tiny synthetic inputs and no repeatability controls.", "Recommending `profile` as the current profiler for Python 3.15 without noting its deprecation."],
        "practice": ["Declare build and project metadata in `pyproject.toml` and pin toolchain/dependency constraints intentionally.", "Build and test distribution artifacts in a clean environment.", "Keep unit, integration, compatibility and security tests distinct.", "Profile representative workloads, record environment and use the profiler supported by the target Python version."],
        "goal": "Write focused unit tests for a small transformation and explain how to package and measure a real project reproducibly.",
        "prereq": "Functions, lists, exceptions, imports and basic terminal usage.",
        "steps": ["Define a small deterministic function with an explicit input/output contract.", "Write one normal test and one boundary test using `unittest.TestCase`.", "Run the test suite and fail the process when any test fails.", "Inspect the project's `pyproject.toml` build-system and project metadata, then build a wheel in a clean environment.", "Profile a representative workload using a profiler supported by the exact Python version; record the command and runtime details."],
        "exercise": "Package a small reusable library with `pyproject.toml`, add unit and integration tests, build a wheel and install it into a clean virtual environment. Capture dependency versions and compare a baseline/profiled run before and after one justified optimization.",
        "question": "How do you make a Python package reproducible and how do you decide whether a performance optimization is justified?",
        "short": "Declare project/build metadata and dependencies, test the built distribution in a clean environment, cover normal/boundary/failure behavior, and profile representative workloads before optimizing. Pin the toolchain and verify the profiler supported by the target Python version.",
        "detailed": "A reliable package is more than a directory that imports on a developer's machine. `pyproject.toml` describes build-system requirements and project metadata; the source distribution and wheel should be built and installed in a clean environment to catch missing files and dependencies. Unit tests verify focused contracts, while integration and compatibility tests validate interactions and supported environments. Fixtures must clean up resources, and tests should be independent of execution order. For performance, first measure a representative workload and profile the hot path rather than guessing. Record interpreter implementation/version/build, operating system, workload size, warm-up, repetitions and relevant dependencies. The current Python 3.15 docs describe `profiling.tracing` and `profiling.sampling`; the legacy `profile` module is deprecated since 3.15 and scheduled for removal in 3.17. Verify this against the actual deployment runtime before selecting tooling.",
        "follow": ["Why should a wheel be tested separately from a source checkout?", "What is the difference between unit and integration tests?", "How can fixture leakage create order-dependent failures?", "What changed in the Python 3.15 profiling documentation compared with older guidance?"],
        "intent": "Evaluates professional delivery practices: reproducible packaging, layered testing and evidence-driven performance work that respects version changes.",
    },
]


def sql(value: str | None) -> str:
    if value is None:
        return "NULL"
    return "'" + value.replace("\\", "\\\\").replace("'", "''").replace("\x00", "") + "'"


def code_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def output_for(record: dict) -> str:
    evidence = json.loads((ROOT / "content/python-track-execution-evidence-v1.json").read_text(encoding="utf-8"))
    return evidence["results"][record["slug"]]["stdout"]


def make_reference(r: dict) -> str:
    src = "\n".join(f"- [{s['title']}]({s['url']}) — {s['section']}." for s in r["sources"])
    return f'''# {r['title']} in Python

## Core concept
{r['concept']}

## Example
```python
{r['example']}
```

{r['explanation']}

## Observed output
```text
{output_for(r).rstrip()}
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
''' + "\n".join(f"- {x}" for x in r["edge"]) + f'''

## Common misconceptions
''' + "\n".join(f"- {x}" for x in r["mistakes"]) + f'''

## Engineering guidance
''' + "\n".join(f"- {x}" for x in r["practice"]) + f'''

## Sources reviewed
{src}

The cited Python 3.15.2 documentation sections were opened and checked on {ACCESSED}. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: {DOC_VERSION}
Source accessed: {ACCESSED}
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
'''


def make_tutorial(r: dict) -> str:
    steps = "\n".join(f"{i}. {step}" for i, step in enumerate(r["steps"], 1))
    src = "\n".join(f"- [{s['title']}]({s['url']}) — {s['section']}." for s in r["sources"])
    return f'''# Practical lab: {r['title']} in Python

## Measurable learning outcome
{r['goal']}

## Prerequisites
{r['prereq']}

## Build the example
```python
{r['example']}
```

## Walkthrough
{steps}

## Observed output
```text
{output_for(r).rstrip()}
```

Captured locally with CPython 3.13.5 using `-I -S` on {ACCESSED}, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
''' + "\n".join(f"- {x}" for x in r["edge"]) + f'''

## Project exercise
{r['exercise']}

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
{src}

Reviewed on {ACCESSED} against the Python 3.15.2 documentation snapshot. This source review does not change the record's DRAFT status.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: {DOC_VERSION}
Source accessed: {ACCESSED}
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
'''


def make_interview(r: dict) -> str:
    src = "\n".join(f"- [{s['title']}]({s['url']}) — {s['section']}." for s in r["sources"])
    return f'''# Interview preparation: {r['title']} in Python

## Interview question
{r['question']}

## Interview-ready short answer
{r['short']}

## Detailed technical answer
{r['detailed']}

## Misconceptions and probing points
''' + "\n".join(f"- {x}" for x in r["mistakes"]) + f'''

## Follow-up questions
''' + "\n".join(f"{i}. {x}" for i, x in enumerate(r["follow"], 1)) + f'''

## Interviewer intent
{r['intent']}

## Source basis
{src}

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on {ACCESSED}; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: {DOC_VERSION}
Source accessed: {ACCESSED}
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
'''


def build_migration(records: list[dict]) -> None:
    lines = [
        "-- Codivara V37: source-reviewed and deepened Python track content.",
        "-- Additive update only. It preserves IDs and all DRAFT/review/publication states.",
        "-- All updates are restricted to existing Python records that are still DRAFT.",
        "SET NAMES utf8mb4;",
        "",
    ]
    for r in records:
        slug = r["slug"]
        code = r["example"]
        out = output_for(r)
        digest = code_hash(code)
        ref_slug = slug + "-reference"
        tut_slug = slug + "-practical-lab"
        int_slug = slug + "-interview"
        primary = r["primary"]
        ref_md = make_reference(r)
        tut_md = make_tutorial(r)
        interview_md = make_interview(r)
        common = [
            f"UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id",
            f"SET x.summary={sql('A source-reviewed Python reference for ' + r['title'] + ', with detailed semantics, examples, edge cases and engineering guidance.')},",
            f"    x.content_markdown={sql(ref_md)}, x.language_version={sql(CODE_VERSION)}, x.code_example={sql(code)},",
            f"    x.expected_output={sql(out)}, x.explanation={sql(r['explanation'])},",
            f"    x.common_mistakes={sql('\n'.join(r['mistakes']))}, x.best_practices={sql('\n'.join(r['practice']))},",
            f"    x.official_source_url={sql(primary['url'])}, x.code_sha256={sql(digest)}",
            f"WHERE l.slug='python' AND t.slug={sql(slug)} AND x.slug={sql(ref_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';",
            "",
            f"UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id",
            f"SET x.summary={sql('A guided Python lab for ' + r['title'] + ', including a runnable example, walkthrough and targeted exercise.')},",
            f"    x.difficulty={sql(r['level'])}, x.estimated_minutes=35, x.prerequisites={sql(r['prereq'])},",
            f"    x.content_markdown={sql(tut_md)}, x.language_version={sql(CODE_VERSION)}, x.code_example={sql(code)},",
            f"    x.expected_output={sql(out)}, x.walkthrough={sql('\n'.join(r['steps']))}, x.project_exercise={sql(r['exercise'])},",
            f"    x.official_source_url={sql(primary['url'])}, x.code_sha256={sql(digest)}",
            f"WHERE l.slug='python' AND t.slug={sql(slug)} AND x.slug={sql(tut_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';",
            "",
            f"UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id",
            f"SET x.question_text={sql(r['question'])}, x.short_answer={sql(r['short'])}, x.detailed_answer={sql(r['detailed'])},",
            f"    x.difficulty={sql(r['level'])}, x.experience_level='FRESHER', x.language_version={sql(DOC_VERSION)},",
            f"    x.follow_up_questions={sql('\n'.join(r['follow']))}, x.interviewer_intent={sql(r['intent'])},",
            f"    x.official_source_url={sql(primary['url'])}",
            f"WHERE l.slug='python' AND t.slug={sql(slug)} AND x.slug={sql(int_slug)} AND x.status='DRAFT' AND x.review_status='DRAFT';",
            "",
        ]
        lines.extend(common)

        for content_type, content_slug, markdown in (
            ("REFERENCE", ref_slug, ref_md),
            ("TUTORIAL", tut_slug, tut_md),
            ("INTERVIEW", int_slug, interview_md),
        ):
            table = {"REFERENCE": "language_reference_articles", "TUTORIAL": "tutorials", "INTERVIEW": "interview_questions"}[content_type]
            source_rows = r["sources"]
            # Re-point the existing primary row to the first exact source.
            s0 = source_rows[0]
            lines.extend([
                f"UPDATE learning_content_sources s JOIN {table} c ON c.id=s.content_id",
                f"JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id",
                f"SET s.source_title={sql(s0['title'])}, s.source_url={sql(s0['url'])},",
                f"    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint={sql(s0['section'])},",
                f"    s.source_version={sql(DOC_VERSION)}, s.accessed_on='{ACCESSED}',",
                f"    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'",
                f"WHERE s.content_type={sql(content_type)} AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug={sql(slug)} AND c.slug={sql(content_slug)} AND c.status='DRAFT' AND c.review_status='DRAFT';",
                "",
            ])
            # Additional exact supporting source rows are additive and deduplicated.
            for extra in source_rows[1:]:
                content_id_expr = f"(SELECT c.id FROM {table} c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug={sql(slug)} AND c.slug={sql(content_slug)} AND c.status='DRAFT' AND c.review_status='DRAFT')"
                lines.extend([
                    "INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)",
                    f"SELECT {sql(content_type)},{content_id_expr},{sql(extra['title'])},{sql(extra['url'])},'OFFICIAL_DOCUMENTATION','{ACCESSED}',",
                    f"{sql('Supporting source for the Python topic; section checked on ' + ACCESSED + '; independent editorial review remains pending.')},{sql(extra['section'])},{sql(DOC_VERSION)},",
                    "'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'",
                    f"WHERE {content_id_expr} IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type={sql(content_type)} AND z.content_id={content_id_expr} AND z.source_url={sql(extra['url'])});",
                    "",
                ])

    path = MIGRATIONS / "V37__deepen_python_learning_track.sql"
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    # Execution evidence must be generated by the companion verifier before SQL output is built.
    evidence_path = ROOT / "content/python-track-execution-evidence-v1.json"
    if not evidence_path.exists():
        raise SystemExit("Run scripts/verify_python_learning_track_v1.py --capture first")

    for r in TRACK:
        folder = CONTENT / r["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "reference.md").write_text(make_reference(r), encoding="utf-8")
        (folder / "tutorial.md").write_text(make_tutorial(r), encoding="utf-8")
        (folder / "interview.md").write_text(make_interview(r), encoding="utf-8")

    catalogue_path = ROOT / "content/source-catalogue.json"
    catalogue = json.loads(catalogue_path.read_text(encoding="utf-8"))
    python_track = next(x for x in catalogue["languages"] if x["slug"] == "python")
    python_track["sourceVersionPolicy"] = "Python 3.15.2 official documentation snapshot accessed 2026-11-15; executable samples locally checked on CPython 3.13.5; deployment target still requires an explicit runtime pin."
    python_track["toolchain"] = "CPython; local content check on 3.13.5 (pin deployment patch/build before publication)"
    topic_map = {r["slug"]: r for r in TRACK}
    for topic in python_track["topics"]:
        record = topic_map[topic["slug"]]
        topic["sourceReview"] = {
            "status": "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING",
            "sourceEdition": DOC_VERSION,
            "accessedOn": ACCESSED,
            "references": record["sources"],
            "notes": "The exact cited sections were opened and checked for relevance. This is not independent editorial approval and does not change the content status from DRAFT."
        }
    catalogue["generatedOn"] = ACCESSED
    catalogue["status"] = "SOURCE_MAP_PARTIALLY_REVIEWED_PYTHON_TRACK_ONLY"
    catalogue_path.write_text(json.dumps(catalogue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    primary_doc = ROOT / "docs/PRIMARY_LANGUAGE_SOURCES.md"
    text = primary_doc.read_text(encoding="utf-8")
    text = text.replace(
        "[Python documentation](https://docs.python.org/3/) and [Language Reference](https://docs.python.org/3/reference/)",
        "[Python 3.15.2 documentation](https://docs.python.org/3.15/) and [Language Reference](https://docs.python.org/3.15/reference/)"
    )
    text = text.replace(
        "Use the Language Reference for semantics, the Tutorial for guided instruction, and the Library Reference for standard-library APIs. Label CPython implementation details separately from language guarantees. Pin the Python interpreter version for each runnable example.",
        "The Python topic source map now records exact sections for the 12-topic Python track against the Python 3.15.2 documentation snapshot (accessed 2026-11-15). Use the Language Reference for semantics, the Tutorial for guided instruction, and the Library Reference for standard-library APIs. Label CPython implementation details separately from language guarantees. Examples were locally executed on CPython 3.13.5; the deployment runtime still must be pinned and trusted-runner verification remains required. Check version-sensitive changes: Python 3.15 documents `profiling.tracing` and `profiling.sampling`, and marks the legacy `profile` module deprecated."
    )
    primary_doc.write_text(text, encoding="utf-8")

    build_migration(TRACK)
    manifest_path = ROOT / "content/python-track-revision-v1.json"
    manifest = {
        "language": "Python",
        "topicCount": len(TRACK),
        "contentRecordsUpdated": len(TRACK) * 3,
        "sourceEdition": DOC_VERSION,
        "sourceAccessedOn": ACCESSED,
        "localExecutionToolchain": "CPython 3.13.5",
        "contentStatus": "DRAFT",
        "editorialReview": "PENDING_INDEPENDENT_REVIEW",
        "trustedRunnerVerification": "PENDING",
        "migration": "V37__deepen_python_learning_track.sql",
        "topics": [
            {"slug": r["slug"], "title": r["title"], "sourceReferences": len(r["sources"]), "exampleSha256": code_hash(r["example"])}
            for r in TRACK
        ],
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(TRACK) * 3} Python draft records and V37 migration; no content status was promoted.")


if __name__ == "__main__":
    main()
