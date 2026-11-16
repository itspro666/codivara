# Codivara Session 1 — Complete Claim-to-Source Review V75

**Status:** COMPLETE_AUTHOR_SIDE_CLAIM_TO_SOURCE_REVIEW_ALL_180_REFERENCE_TOPICS_WITH_EVIDENCE_LIMITS_RECORDED

- Tracks: 15/15
- Reference topics reviewed: 180/180
- Claim statements mapped: 867
- Topic-specific source entries: 524
- Unique source URLs: 434
- Scope: the 180 reference records only; tutorial/interview records are not misrepresented as reviewed.

## Method and evidence rules

- Every topic below lists factual statements extracted from its actual reference record.
- Each statement maps to exact topic source titles, URLs and section descriptions from the record/catalogue.
- `EXACT_URL_BODY_OPENED` / `PRIOR_BATCH_BODY_OPENED` means page content was retrieved; `MAPPED_NOT_BODY_VERIFIED` means only the source link and section mapping are recorded.
- Low-confidence clause matches are explicitly flagged rather than represented as confirmed support.
- Source mapping is not independent editorial approval or legal clearance.

## Track coverage

| Track | Topics | Claims | Source entries |
|---|---:|---:|---:|
| Python | 12/12 | 60 | 30 |
| JavaScript | 12/12 | 55 | 30 |
| Java | 12/12 | 50 | 30 |
| C | 12/12 | 60 | 20 |
| C++ | 12/12 | 60 | 41 |
| C# | 12/12 | 52 | 31 |
| TypeScript | 12/12 | 60 | 18 |
| PHP | 12/12 | 56 | 48 |
| Go | 12/12 | 60 | 26 |
| Rust | 12/12 | 60 | 27 |
| Kotlin | 12/12 | 60 | 45 |
| Swift | 12/12 | 60 | 51 |
| Ruby | 12/12 | 54 | 52 |
| Dart | 12/12 | 60 | 40 |
| SQL | 12/12 | 60 | 35 |

## Python — Getting started and execution
**Topic:** `getting-started-and-execution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-getting-started-and-execution-C1** — A Python program is executed as code blocks, including module bodies, function bodies and class definitions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-getting-started-and-execution-S1, python-getting-started-and-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-getting-started-and-execution-C2** — A module run as the top-level program is named `__main__`; importing that same module normally executes its top-level statements under its module name instead.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-getting-started-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-getting-started-and-execution-C3** — This distinction is why reusable modules should define functions and classes at import time but put command-line startup behind an `if __name__ == "__main__":` guard.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-getting-started-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-getting-started-and-execution-C4** — Command-line options, the current working directory, environment, import path and the selected Python executable influence how a script is found and run.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-getting-started-and-execution-S2, python-getting-started-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-getting-started-and-execution-C5** — A useful mental model is: the shell selects an interpreter process, the interpreter locates and compiles source as needed, then executes code blocks in frames with namespaces.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-getting-started-and-execution-S2, python-getting-started-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-getting-started-and-execution-S1 — Python Language Reference — Execution model** — §4.1 Structure of a program; §4.4 Runtime components
  - URL: https://docs.python.org/3.15/reference/executionmodel.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **python-getting-started-and-execution-S2 — Python Tutorial — Using the Python Interpreter** — §2.1 Invoking the Interpreter
  - URL: https://docs.python.org/3.15/tutorial/interpreter.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Names, objects and built-in types
**Topic:** `names-objects-and-built-in-types`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-names-objects-and-built-in-types-C1** — Python variables are names bound to objects; assignment does not copy an object.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-names-objects-and-built-in-types-S1, python-names-objects-and-built-in-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-names-objects-and-built-in-types-C2** — Identity remains stable during an object's lifetime, while the value of a mutable object can change.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-names-objects-and-built-in-types-S1, python-names-objects-and-built-in-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-names-objects-and-built-in-types-C3** — A list, for example, can be modified in place; a tuple cannot have its item references replaced, although a tuple may contain a mutable object whose own state changes.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-names-objects-and-built-in-types-S1, python-names-objects-and-built-in-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-names-objects-and-built-in-types-C4** — A type controls supported operations, and built-in types have documented behavior for truth testing, comparison, iteration and mutability.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-names-objects-and-built-in-types-S2, python-names-objects-and-built-in-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-names-objects-and-built-in-types-C5** — The key mental model is a graph of names and references pointing to objects.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-names-objects-and-built-in-types-S1, python-names-objects-and-built-in-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-names-objects-and-built-in-types-S1 — Python Language Reference — Data model** — §3.1 Objects, values and types
  - URL: https://docs.python.org/3.15/reference/datamodel.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **python-names-objects-and-built-in-types-S2 — Python Library Reference — Built-in Types** — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types
  - URL: https://docs.python.org/3.15/library/stdtypes.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Expressions, operators and control flow
**Topic:** `expressions-operators-and-control-flow`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-expressions-operators-and-control-flow-C1** — An expression produces a value; a statement performs an action such as binding a name or selecting a control-flow path.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-expressions-operators-and-control-flow-S2, python-expressions-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-expressions-operators-and-control-flow-C2** — Parentheses should be used when they make business rules easier to read, even when precedence is already known.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-expressions-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-expressions-operators-and-control-flow-C3** — Comparisons can be chained (`low <= value < high`) and are not simply textual rewrites into independent comparisons.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-expressions-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-expressions-operators-and-control-flow-C4** — The Boolean operators `and` and `or` short-circuit: the right operand is evaluated only when needed.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-expressions-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-expressions-operators-and-control-flow-C5** — They return one of their operands rather than necessarily returning a `bool`, which is useful for fallback expressions but can surprise code that expects a strict Boolean.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-expressions-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-expressions-operators-and-control-flow-S1 — Python Language Reference — Expressions** — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence
  - URL: https://docs.python.org/3.15/reference/expressions.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-expressions-operators-and-control-flow-S2 — Python Language Reference — Compound statements** — §8.1 if; §8.2 while; §8.3 for
  - URL: https://docs.python.org/3.15/reference/compound_stmts.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Functions, scope and closures
**Topic:** `functions-scope-and-closures`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-functions-scope-and-closures-C1** — Calling it creates a new execution frame with local bindings for parameters and local variables.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-functions-scope-and-closures-S2, python-functions-scope-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-functions-scope-and-closures-C2** — Python resolves names using the nested-scope rules commonly summarized as Local, Enclosing, Global and Builtins (LEGB).
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-functions-scope-and-closures-S2, python-functions-scope-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-functions-scope-and-closures-C3** — A name assigned anywhere in a function body is normally treated as local throughout that function unless declared `global` or `nonlocal`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-functions-scope-and-closures-S1, python-functions-scope-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-functions-scope-and-closures-C4** — Reading such a name before its local binding can raise `UnboundLocalError`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-functions-scope-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-functions-scope-and-closures-C5** — A closure is a function together with references to bindings from an enclosing scope.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-functions-scope-and-closures-S1, python-functions-scope-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-functions-scope-and-closures-S1 — Python Language Reference — Compound statements** — §8.7 Function definitions
  - URL: https://docs.python.org/3.15/reference/compound_stmts.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-functions-scope-and-closures-S2 — Python Language Reference — Execution model** — §4.2 Naming and binding; §4.2.2 Resolution of names
  - URL: https://docs.python.org/3.15/reference/executionmodel.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Python — Collections, comprehensions and iterators
**Topic:** `collections-comprehensions-and-iterators`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-collections-comprehensions-and-iterators-C1** — Sets represent distinct elements and provide efficient membership operations on average.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-collections-comprehensions-and-iterators-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-collections-comprehensions-and-iterators-C2** — An iterable can produce an iterator; an iterator maintains iteration state and is normally consumed as values are requested.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-collections-comprehensions-and-iterators-S3, python-collections-comprehensions-and-iterators-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-collections-comprehensions-and-iterators-C3** — A `for` loop asks for the next item until `StopIteration` signals exhaustion.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-collections-comprehensions-and-iterators-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-collections-comprehensions-and-iterators-C4** — A generator expression creates a lazy iterator, so it can avoid materializing an intermediate collection but can only be consumed once.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-collections-comprehensions-and-iterators-S2, python-collections-comprehensions-and-iterators-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-collections-comprehensions-and-iterators-C5** — Laziness changes when work happens and when errors are raised; it is not automatically faster.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-collections-comprehensions-and-iterators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-collections-comprehensions-and-iterators-S1 — Python Tutorial — Data Structures** — §5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques
  - URL: https://docs.python.org/3.15/tutorial/datastructures.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-collections-comprehensions-and-iterators-S2 — Python Language Reference — Expressions** — List displays; comprehensions; generator expressions
  - URL: https://docs.python.org/3.15/reference/expressions.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-collections-comprehensions-and-iterators-S3 — Python Library Reference — Built-in Types** — Sequence Types; Set Types; Mapping Types
  - URL: https://docs.python.org/3.15/library/stdtypes.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Modules, packages and import system
**Topic:** `modules-packages-and-import-system`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-modules-packages-and-import-system-C1** — A module is a namespace created from a source file or another supported module provider.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-modules-packages-and-import-system-S2, python-modules-packages-and-import-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-modules-packages-and-import-system-C2** — The `import` statement asks Python's import machinery to find and load a module, then binds a name in the importing scope.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-modules-packages-and-import-system-S2, python-modules-packages-and-import-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-modules-packages-and-import-system-C3** — The machinery uses finders and loaders, and successfully loaded modules are normally cached in `sys.modules`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-modules-packages-and-import-system-S2, python-modules-packages-and-import-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-modules-packages-and-import-system-C4** — Importing a package can execute its initialization code, and importing a submodule may also bind names on the parent package.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-modules-packages-and-import-system-S2, python-modules-packages-and-import-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-modules-packages-and-import-system-C5** — A regular package commonly contains `__init__.py`; namespace packages can span multiple locations and do not require that file.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-modules-packages-and-import-system-S2, python-modules-packages-and-import-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-modules-packages-and-import-system-S1 — Python Language Reference — The import system** — §5 The import system; searching; loading; packages; package-relative imports
  - URL: https://docs.python.org/3.15/reference/import.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-modules-packages-and-import-system-S2 — Python Tutorial — Modules** — Modules as scripts; packages; package search path
  - URL: https://docs.python.org/3.15/tutorial/modules.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Classes, data model and object protocols
**Topic:** `classes-data-model-and-object-protocols`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-classes-data-model-and-object-protocols-C1** — A class statement executes a class body in a new namespace and creates a class object.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-classes-data-model-and-object-protocols-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-classes-data-model-and-object-protocols-C2** — Calling the class normally creates an instance, after which attribute lookup, method binding and special-method protocols define how the object behaves.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-classes-data-model-and-object-protocols-S1, python-classes-data-model-and-object-protocols-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-classes-data-model-and-object-protocols-C3** — Python's object model is intentionally extensible: iteration, length, context management, arithmetic, comparison and representation are expressed through documented protocols.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-classes-data-model-and-object-protocols-S2, python-classes-data-model-and-object-protocols-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-classes-data-model-and-object-protocols-C4** — Special methods such as `__len__` and `__iter__` are looked up according to type-level rules; assigning an arbitrary instance attribute with the same name is not generally equivalent to implementing the protocol.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-classes-data-model-and-object-protocols-S1, python-classes-data-model-and-object-protocols-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-classes-data-model-and-object-protocols-C5** — A method found on a class can become a bound method that carries the instance as its first argument.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-classes-data-model-and-object-protocols-S2, python-classes-data-model-and-object-protocols-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-classes-data-model-and-object-protocols-S1 — Python Language Reference — Data model** — §3.3 Special method names; basic customization; attribute access
  - URL: https://docs.python.org/3.15/reference/datamodel.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **python-classes-data-model-and-object-protocols-S2 — Python Tutorial — Classes** — Class objects; instance objects; inheritance; iterators
  - URL: https://docs.python.org/3.15/tutorial/classes.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Exceptions, context managers and resource handling
**Topic:** `exceptions-context-managers-and-resource-handling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-exceptions-context-managers-and-resource-handling-C1** — A raised exception propagates through callers until a compatible handler is found or the program terminates.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-exceptions-context-managers-and-resource-handling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-exceptions-context-managers-and-resource-handling-C2** — Catch the narrowest exception that the current layer can handle meaningfully; catching `BaseException` or using a bare `except` can intercept process-control exceptions and hide defects.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-exceptions-context-managers-and-resource-handling-S2, python-exceptions-context-managers-and-resource-handling-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-exceptions-context-managers-and-resource-handling-C3** — On entry, the context manager's `__enter__` method runs and may provide a value to the `as` target.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-exceptions-context-managers-and-resource-handling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-exceptions-context-managers-and-resource-handling-C4** — On exit, `__exit__` receives exception information; returning a truthy value suppresses the exception, so suppression should be deliberate.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-exceptions-context-managers-and-resource-handling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-exceptions-context-managers-and-resource-handling-C5** — The `with` statement ensures the exit protocol runs after successful entry, including when the body raises.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-exceptions-context-managers-and-resource-handling-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-exceptions-context-managers-and-resource-handling-S1 — Python Language Reference — Compound statements** — §8.4 The try statement; §8.5 The with statement
  - URL: https://docs.python.org/3.15/reference/compound_stmts.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-exceptions-context-managers-and-resource-handling-S2 — Python Library Reference — Built-in Exceptions** — Exception hierarchy and built-in exception classes
  - URL: https://docs.python.org/3.15/library/exceptions.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-exceptions-context-managers-and-resource-handling-S3 — Python Library Reference — contextlib** — Context manager utilities and contextmanager
  - URL: https://docs.python.org/3.15/library/contextlib.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Generators, coroutines and asynchronous I/O
**Topic:** `generators-coroutines-and-asynchronous-i-o`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-generators-coroutines-and-asynchronous-i-o-C1** — Calling a generator function returns a generator iterator; its body begins when the iterator is advanced and pauses at each `yield`, retaining its local state.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-generators-coroutines-and-asynchronous-i-o-S2, python-generators-coroutines-and-asynchronous-i-o-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-generators-coroutines-and-asynchronous-i-o-C2** — A generator is useful for incremental production of values and can keep memory use bounded.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-generators-coroutines-and-asynchronous-i-o-S1, python-generators-coroutines-and-asynchronous-i-o-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-generators-coroutines-and-asynchronous-i-o-C3** — The coroutine runs when scheduled or awaited by an event loop; calling it alone does not execute its body to completion.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-generators-coroutines-and-asynchronous-i-o-S3, python-generators-coroutines-and-asynchronous-i-o-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-generators-coroutines-and-asynchronous-i-o-C4** — `await` suspends the current coroutine while an awaitable is pending and gives the event loop an opportunity to run other ready work.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-generators-coroutines-and-asynchronous-i-o-S3, python-generators-coroutines-and-asynchronous-i-o-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-generators-coroutines-and-asynchronous-i-o-C5** — This is cooperative concurrency: a coroutine that performs long CPU-bound work without awaiting can block the loop.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-generators-coroutines-and-asynchronous-i-o-S2, python-generators-coroutines-and-asynchronous-i-o-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-generators-coroutines-and-asynchronous-i-o-S1 — Python Language Reference — Expressions** — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators
  - URL: https://docs.python.org/3.15/reference/expressions.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-generators-coroutines-and-asynchronous-i-o-S2 — Python Language Reference — Compound statements** — Coroutine function definitions; async for; async with
  - URL: https://docs.python.org/3.15/reference/compound_stmts.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-generators-coroutines-and-asynchronous-i-o-S3 — Python Library Reference — asyncio** — Coroutines and Tasks; event loop; asynchronous iteration
  - URL: https://docs.python.org/3.15/library/asyncio.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Typing, descriptors and metaprogramming
**Topic:** `typing-descriptors-and-metaprogramming`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-typing-descriptors-and-metaprogramming-C1** — Python's type annotations describe intended types and relationships for static-analysis tools, IDEs and documentation.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-typing-descriptors-and-metaprogramming-S2, python-typing-descriptors-and-metaprogramming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-typing-descriptors-and-metaprogramming-C2** — Runtime validation must be implemented explicitly or delegated to a library with a documented validation contract.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-typing-descriptors-and-metaprogramming-S2, python-typing-descriptors-and-metaprogramming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-typing-descriptors-and-metaprogramming-C3** — `Any` intentionally disables many static checks; use it at well-defined boundaries rather than allowing it to spread through a codebase.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-typing-descriptors-and-metaprogramming-S2, python-typing-descriptors-and-metaprogramming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-typing-descriptors-and-metaprogramming-C4** — A descriptor is an object stored on a class that defines attribute access behavior through methods such as `__get__`, `__set__` or `__delete__`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-typing-descriptors-and-metaprogramming-S1, python-typing-descriptors-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-typing-descriptors-and-metaprogramming-C5** — A descriptor with `__set__` or `__delete__` is a data descriptor and participates in attribute lookup with precedence rules distinct from ordinary instance attributes.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-typing-descriptors-and-metaprogramming-S1, python-typing-descriptors-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-typing-descriptors-and-metaprogramming-S1 — Python Language Reference — Data model** — §3.3.2.2 Implementing Descriptors; class creation and attribute access
  - URL: https://docs.python.org/3.15/reference/datamodel.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **python-typing-descriptors-and-metaprogramming-S2 — Python Library Reference — typing** — Support for type hints; generic types; protocols and runtime distinctions
  - URL: https://docs.python.org/3.15/library/typing.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Concurrency: threads, processes and asyncio
**Topic:** `concurrency-threads-processes-and-asyncio`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-concurrency-threads-processes-and-asyncio-C1** — Concurrency is the structuring of work so tasks can make progress during overlapping periods; parallelism is simultaneous execution.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-concurrency-threads-processes-and-asyncio-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-concurrency-threads-processes-and-asyncio-C2** — Threads share one process address space and are useful for overlapping blocking I/O, but shared mutable state requires synchronization.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-concurrency-threads-processes-and-asyncio-S2, python-concurrency-threads-processes-and-asyncio-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-concurrency-threads-processes-and-asyncio-C3** — Processes have separate address spaces and can use multiple CPU cores, at the cost of startup, serialization and inter-process communication.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-concurrency-threads-processes-and-asyncio-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-concurrency-threads-processes-and-asyncio-C4** — `asyncio` uses cooperative scheduling: one event-loop thread runs ready coroutines and switches at awaitable suspension points.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-concurrency-threads-processes-and-asyncio-S3, python-concurrency-threads-processes-and-asyncio-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-concurrency-threads-processes-and-asyncio-C5** — In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time, so threads are not generally the default way to parallelize CPU-bound pure-Python code.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-concurrency-threads-processes-and-asyncio-S1, python-concurrency-threads-processes-and-asyncio-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-concurrency-threads-processes-and-asyncio-S1 — Python Library Reference — threading** — Introduction; GIL and performance considerations; free-threaded builds
  - URL: https://docs.python.org/3.15/library/threading.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-concurrency-threads-processes-and-asyncio-S2 — Python Library Reference — multiprocessing** — Process pools; start methods; process communication
  - URL: https://docs.python.org/3.15/library/multiprocessing.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-concurrency-threads-processes-and-asyncio-S3 — Python Library Reference — asyncio** — Coroutines and Tasks; event loop
  - URL: https://docs.python.org/3.15/library/asyncio.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Python — Packaging, testing, profiling and performance
**Topic:** `packaging-testing-profiling-and-performance`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.

### Claim-to-source findings
- **python-packaging-testing-profiling-and-performance-C1** — Packaging defines how a project is described, built, installed and distributed.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-packaging-testing-profiling-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-packaging-testing-profiling-and-performance-C2** — Modern Python projects should declare build-system and project metadata in `pyproject.toml`, specify supported Python versions and runtime dependencies, and keep development/test dependencies distinct from runtime requirements.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-packaging-testing-profiling-and-performance-S2, python-packaging-testing-profiling-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-packaging-testing-profiling-and-performance-C3** — A source tree, a built distribution and an installed environment are different artifacts; test the wheel or source distribution that users will actually install.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-packaging-testing-profiling-and-performance-S2, python-packaging-testing-profiling-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **python-packaging-testing-profiling-and-performance-C4** — Reproducibility also requires controlled dependency resolution and a documented build toolchain.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: python-packaging-testing-profiling-and-performance-S1, python-packaging-testing-profiling-and-performance-S2, python-packaging-testing-profiling-and-performance-S3, python-packaging-testing-profiling-and-performance-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **python-packaging-testing-profiling-and-performance-C5** — Unit tests should isolate a behavior and cover normal, boundary and failure cases.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: python-packaging-testing-profiling-and-performance-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **python-packaging-testing-profiling-and-performance-S1 — Python Packaging User Guide** — Overview and Flow; Tutorials; Specifications
  - URL: https://packaging.python.org/en/latest/
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-packaging-testing-profiling-and-performance-S2 — Python Library Reference — unittest** — Test fixture; test case; test suite; test runner
  - URL: https://docs.python.org/3.15/library/unittest.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-packaging-testing-profiling-and-performance-S3 — Python Library Reference — profiling.tracing** — Deterministic profiling
  - URL: https://docs.python.org/3.15/library/profiling.tracing.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **python-packaging-testing-profiling-and-performance-S4 — Python Library Reference — profiling.sampling** — Statistical profiling
  - URL: https://docs.python.org/3.15/library/profiling.sampling.html
  - Record section: Sources reviewed; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — ECMAScript overview and execution contexts
**Topic:** `ecmascript-overview-and-execution-contexts`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-ecmascript-overview-and-execution-contexts-C1** — ECMAScript defines the language semantics; browser DOM APIs and Node.js APIs are host facilities layered around the language.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-ecmascript-overview-and-execution-contexts-S1, javascript-ecmascript-overview-and-execution-contexts-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-ecmascript-overview-and-execution-contexts-C2** — The specification models evaluation with execution contexts and an execution-context stack.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-ecmascript-overview-and-execution-contexts-S1, javascript-ecmascript-overview-and-execution-contexts-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-ecmascript-overview-and-execution-contexts-C3** — A function call creates an execution context with the state needed to evaluate that call; implementations do not expose the specification's internal stack as a general application API.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-ecmascript-overview-and-execution-contexts-S2, javascript-ecmascript-overview-and-execution-contexts-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-ecmascript-overview-and-execution-contexts-C4** — The module-level binding is resolved from the function's outer lexical environment, while `callLocal` belongs to the function call.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-ecmascript-overview-and-execution-contexts-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-ecmascript-overview-and-execution-contexts-C5** — This illustrates lexical lookup across a call boundary; it does not reveal the engine's internal execution-context objects, which remain specification machinery.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-ecmascript-overview-and-execution-contexts-S1, javascript-ecmascript-overview-and-execution-contexts-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-ecmascript-overview-and-execution-contexts-S1 — ECMAScript 2026 Language Specification — Execution Contexts** — Section 9.4 Execution Contexts; running execution context and execution-context stack
  - URL: https://tc39.es/ecma262/2026/#sec-execution-contexts
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **javascript-ecmascript-overview-and-execution-contexts-S2 — JavaScript language overview** — Language overview; execution model and JavaScript's first-class functions
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Values, types, coercion and equality
**Topic:** `values-types-coercion-and-equality`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-values-types-coercion-and-equality-C1** — JavaScript is dynamically typed: values have types, while bindings do not permanently constrain the types later assigned to them.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-values-types-coercion-and-equality-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-values-types-coercion-and-equality-C2** — Operators may trigger implicit coercion, and three comparison families have different semantics: `===`, `==`, and `Object.is`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-values-types-coercion-and-equality-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-values-types-coercion-and-equality-C3** — `NaN` is unequal to itself under `===`, while `Object.is(NaN, NaN)` is true; `Object.is` distinguishes positive and negative zero.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-values-types-coercion-and-equality-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-values-types-coercion-and-equality-C4** — The plus operator concatenates when string conversion applies, whereas subtraction requests numeric conversion.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-values-types-coercion-and-equality-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-values-types-coercion-and-equality-C5** — `Object.is` follows SameValue semantics, which differ from `===` for `NaN` and signed zero.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-values-types-coercion-and-equality-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-values-types-coercion-and-equality-S1 — Grammar and types** — Data structures and types; primitive values, objects and conversion behavior
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-values-types-coercion-and-equality-S2 — Equality comparisons and sameness** — Strict equality, loose equality and Object.is comparison algorithms
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Bindings, scope and control flow
**Topic:** `bindings-scope-and-control-flow`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-bindings-scope-and-control-flow-C1** — `let` and `const` create block-scoped lexical bindings; `var` is function- or globally scoped and has different hoisting behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-bindings-scope-and-control-flow-S2, javascript-bindings-scope-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-bindings-scope-and-control-flow-C2** — A lexical binding exists in its scope before initialization but cannot be accessed in the temporal dead zone.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-bindings-scope-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-bindings-scope-and-control-flow-C3** — `const` prevents rebinding, not mutation of an object stored in the binding.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-bindings-scope-and-control-flow-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-bindings-scope-and-control-flow-C4** — The loop's `let` binding creates the expected per-iteration lexical value captured by each function.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-bindings-scope-and-control-flow-S2, javascript-bindings-scope-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-bindings-scope-and-control-flow-C5** — The `const` binding cannot be reassigned, but its referenced object may still be mutated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-bindings-scope-and-control-flow-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-bindings-scope-and-control-flow-S1 — Grammar and types** — Declarations, variable scope and temporal dead zone
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-bindings-scope-and-control-flow-S2 — Statements and declarations** — Block control flow, `let`, `const`, `var`, loops and declaration placement
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Functions, closures and lexical this
**Topic:** `functions-closures-and-lexical-this`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-functions-closures-and-lexical-this-C1** — A closure retains access to the lexical environment in which its function was created.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-functions-closures-and-lexical-this-S2, javascript-functions-closures-and-lexical-this-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-functions-closures-and-lexical-this-C2** — For ordinary functions, `this` is determined by the call form (or explicit binding); arrow functions do not create their own `this` and capture it lexically from the surrounding context.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-functions-closures-and-lexical-this-S3, javascript-functions-closures-and-lexical-this-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-functions-closures-and-lexical-this-C3** — The arrow property `reader` captures the instance's `this` from the class field initialization context, so passing it as a callback does not lose the counter instance.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-functions-closures-and-lexical-this-S2, javascript-functions-closures-and-lexical-this-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-functions-closures-and-lexical-this-S1 — Functions** — Function declarations, parameters, return values and function scope
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-functions-closures-and-lexical-this-S2 — Closures** — Lexical environments, closure lifetime and loop capture
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-functions-closures-and-lexical-this-S3 — this** — Call-site binding and lexical behavior of arrow functions
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Objects, prototypes and classes
**Topic:** `objects-prototypes-and-classes`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-objects-prototypes-and-classes-C1** — Objects hold own properties and have an internal prototype link used during property lookup.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-objects-prototypes-and-classes-S3, javascript-objects-prototypes-and-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-objects-prototypes-and-classes-C2** — A class declaration provides constructor and inheritance syntax on top of JavaScript's prototype model; it does not create a separate class-based object system.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-objects-prototypes-and-classes-S2, javascript-objects-prototypes-and-classes-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-objects-prototypes-and-classes-C3** — Private fields (prefixed with `#`) are enforced by the language and are not ordinary string-keyed properties.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-objects-prototypes-and-classes-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-objects-prototypes-and-classes-C4** — The getter exposes a controlled view of private state; `balance` is an accessor on the prototype, not an own data property on the instance.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-objects-prototypes-and-classes-S3, javascript-objects-prototypes-and-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-objects-prototypes-and-classes-S1 — Working with objects** — Object properties, object creation and property access
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-objects-prototypes-and-classes-S2 — Using classes** — Class declarations, constructors, fields, methods and inheritance
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-objects-prototypes-and-classes-S3 — Inheritance and the prototype chain** — Prototype lookup and property inheritance
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Arrays, maps, sets and built-in collections
**Topic:** `arrays-maps-sets-and-built-in-collections`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-arrays-maps-sets-and-built-in-collections-C1** — Arrays are ordered indexed collections and may contain sparse slots; `map`, `filter` and `reduce` express transformations but do not automatically validate input.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-arrays-maps-sets-and-built-in-collections-S1, javascript-arrays-maps-sets-and-built-in-collections-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-arrays-maps-sets-and-built-in-collections-C2** — `Map` stores key/value pairs and supports arbitrary key types; `Set` stores unique values.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-arrays-maps-sets-and-built-in-collections-S2, javascript-arrays-maps-sets-and-built-in-collections-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-arrays-maps-sets-and-built-in-collections-C3** — Typed arrays provide fixed element-type views over binary buffers and are not interchangeable with ordinary arrays.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-arrays-maps-sets-and-built-in-collections-S3, javascript-arrays-maps-sets-and-built-in-collections-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-arrays-maps-sets-and-built-in-collections-C4** — The Map provides direct lookup by order ID, the array chain creates a filtered projection, and Set removes duplicate total values while preserving insertion order.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-arrays-maps-sets-and-built-in-collections-S2, javascript-arrays-maps-sets-and-built-in-collections-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-arrays-maps-sets-and-built-in-collections-S1 — Indexed collections** — Arrays, array methods, sparse arrays and typed arrays overview
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **javascript-arrays-maps-sets-and-built-in-collections-S2 — Keyed collections** — Map, Set, insertion order and SameValueZero key semantics
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-arrays-maps-sets-and-built-in-collections-S3 — JavaScript typed arrays** — Typed-array views and ArrayBuffer-backed binary data
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Modules and module resolution
**Topic:** `modules-and-module-resolution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-modules-and-module-resolution-C1** — ECMAScript modules define explicit imports and exports, module-scoped bindings and a dependency graph.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-modules-and-module-resolution-S1, javascript-modules-and-module-resolution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-modules-and-module-resolution-C2** — In Node.js, module interpretation and resolution also depend on file extensions, package metadata and specifier rules.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-modules-and-module-resolution-S2, javascript-modules-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-modules-and-module-resolution-C3** — A relative import is not the same as a bare package specifier, and CommonJS interoperability has defined limits.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-modules-and-module-resolution-S2, javascript-modules-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-modules-and-module-resolution-C4** — The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-modules-and-module-resolution-S2, javascript-modules-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-modules-and-module-resolution-C5** — The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-modules-and-module-resolution-S1, javascript-modules-and-module-resolution-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **javascript-modules-and-module-resolution-S1 — JavaScript modules** — Exporting, importing, module scope and module graph
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-modules-and-module-resolution-S2 — Modules: ECMAScript modules** — Node.js v22 ESM enabling, import specifiers, file URLs and resolution
  - URL: https://nodejs.org/docs/latest-v22.x/api/esm.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Promises, async functions and event loop
**Topic:** `promises-async-functions-and-event-loop`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-promises-async-functions-and-event-loop-C1** — A Promise represents the eventual fulfillment or rejection of an asynchronous operation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-promises-async-functions-and-event-loop-S2, javascript-promises-async-functions-and-event-loop-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-promises-async-functions-and-event-loop-C2** — `.then` callbacks and `await` continuations are scheduled as promise jobs; `await` pauses the surrounding async function, not the entire JavaScript agent.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-promises-async-functions-and-event-loop-S2, javascript-promises-async-functions-and-event-loop-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-promises-async-functions-and-event-loop-C3** — `Promise.all` aggregates completion and rejects when an input promise rejects, but it does not automatically cancel the remaining operations.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-promises-async-functions-and-event-loop-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-promises-async-functions-and-event-loop-C4** — Awaiting `ready` observes the completed reaction and returns its transformed value.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-promises-async-functions-and-event-loop-S1, javascript-promises-async-functions-and-event-loop-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **javascript-promises-async-functions-and-event-loop-C5** — `Promise.all` preserves input order in the fulfillment array even when operations complete at different times.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-promises-async-functions-and-event-loop-S1, javascript-promises-async-functions-and-event-loop-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **javascript-promises-async-functions-and-event-loop-S1 — Using promises** — Promise chaining, composition, error handling and timing
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-promises-async-functions-and-event-loop-S2 — JavaScript language overview** — Asynchronous programming and event-loop overview
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Iterators, generators and metaprogramming
**Topic:** `iterators-generators-and-metaprogramming`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-iterators-generators-and-metaprogramming-C1** — An iterable supplies an iterator through `Symbol.iterator`; an iterator returns objects containing `value` and `done`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-iterators-generators-and-metaprogramming-S1, javascript-iterators-generators-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-iterators-generators-and-metaprogramming-C2** — Generator functions (`function*`) produce iterators and suspend at `yield`, preserving their execution state between requests.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-iterators-generators-and-metaprogramming-S1, javascript-iterators-generators-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-iterators-generators-and-metaprogramming-C3** — This supports lazy processing, but a generator is usually a one-shot iterator rather than a reusable array.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-iterators-generators-and-metaprogramming-S1, javascript-iterators-generators-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-iterators-generators-and-metaprogramming-C4** — Each `next()` advances until the next `yield`; spreading consumes the remaining iterator.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-iterators-generators-and-metaprogramming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-iterators-generators-and-metaprogramming-C5** — Validation occurs when iteration begins, so the error assertion consumes the generator to trigger the check.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-iterators-generators-and-metaprogramming-S1, javascript-iterators-generators-and-metaprogramming-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-iterators-generators-and-metaprogramming-S1 — Iterators and generators** — Iterator protocol, iterables, generator functions and yield
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-iterators-generators-and-metaprogramming-S2 — JavaScript typed arrays** — Typed-array views and iteration support
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Errors, debugging and memory behavior
**Topic:** `errors-debugging-and-memory-behavior`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-errors-debugging-and-memory-behavior-C1** — JavaScript errors should normally be represented by Error objects and handled at a layer that can recover or add useful context.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-errors-debugging-and-memory-behavior-S1, javascript-errors-debugging-and-memory-behavior-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-errors-debugging-and-memory-behavior-C2** — Memory management is reachability-based; garbage collection timing is not deterministic.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-errors-debugging-and-memory-behavior-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-errors-debugging-and-memory-behavior-C3** — WeakMap can associate metadata with object keys without creating a strong reference to those keys, but it is not enumerable and does not prove that a key has been collected.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-errors-debugging-and-memory-behavior-S3, javascript-errors-debugging-and-memory-behavior-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-errors-debugging-and-memory-behavior-C4** — The parsing function adds domain context while retaining the original SyntaxError as `cause`.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-errors-debugging-and-memory-behavior-S1, javascript-errors-debugging-and-memory-behavior-S2, javascript-errors-debugging-and-memory-behavior-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **javascript-errors-debugging-and-memory-behavior-C5** — The WeakMap attaches diagnostic metadata to the connection object without making the map an enumerable owner of every key.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-errors-debugging-and-memory-behavior-S3, javascript-errors-debugging-and-memory-behavior-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-errors-debugging-and-memory-behavior-S1 — Control flow and error handling** — throw, try/catch/finally and Error objects
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-errors-debugging-and-memory-behavior-S2 — Memory management** — Reachability, garbage collection and memory leaks
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-errors-debugging-and-memory-behavior-S3 — WeakMap** — Weakly held object keys and non-enumerable keyed metadata
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Browser APIs and DOM (host environment)
**Topic:** `browser-apis-and-dom-host-environment`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-browser-apis-and-dom-host-environment-C1** — Event listeners should be attached to the intended target and removed when their lifecycle ends; an AbortSignal can own listener cleanup.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-browser-apis-and-dom-host-environment-S3, javascript-browser-apis-and-dom-host-environment-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-browser-apis-and-dom-host-environment-C2** — Browser globals such as `document` must not be assumed in Node.js or worker environments.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-browser-apis-and-dom-host-environment-S1, javascript-browser-apis-and-dom-host-environment-S2, javascript-browser-apis-and-dom-host-environment-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **javascript-browser-apis-and-dom-host-environment-C3** — The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-browser-apis-and-dom-host-environment-S2, javascript-browser-apis-and-dom-host-environment-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-browser-apis-and-dom-host-environment-C4** — The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-browser-apis-and-dom-host-environment-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **javascript-browser-apis-and-dom-host-environment-S1 — Document.querySelector()** — Selecting the first element matching a CSS selector
  - URL: https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-browser-apis-and-dom-host-environment-S2 — EventTarget.addEventListener()** — Event listener registration, options and abortable listeners
  - URL: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-browser-apis-and-dom-host-environment-S3 — AbortController** — AbortController and AbortSignal lifecycle for cancellable operations
  - URL: https://developer.mozilla.org/en-US/docs/Web/API/AbortController
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## JavaScript — Node.js APIs and runtime (host environment)
**Topic:** `node-js-apis-and-runtime-host-environment`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.

### Claim-to-source findings
- **javascript-node-js-apis-and-runtime-host-environment-C1** — Node.js supplies server-side host APIs such as `node:fs/promises`, events and process metadata.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-node-js-apis-and-runtime-host-environment-S1, javascript-node-js-apis-and-runtime-host-environment-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-node-js-apis-and-runtime-host-environment-C2** — File operations are asynchronous when using the promise API; code must still define path boundaries, collision behavior, cleanup and error handling.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-node-js-apis-and-runtime-host-environment-S1, javascript-node-js-apis-and-runtime-host-environment-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-node-js-apis-and-runtime-host-environment-C3** — Runtime version data is operational evidence, not a guarantee that every platform behaves identically.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-node-js-apis-and-runtime-host-environment-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-node-js-apis-and-runtime-host-environment-C4** — The example uses Node's promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: javascript-node-js-apis-and-runtime-host-environment-S2, javascript-node-js-apis-and-runtime-host-environment-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **javascript-node-js-apis-and-runtime-host-environment-C5** — The `finally` block removes the temporary directory regardless of success or failure.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: javascript-node-js-apis-and-runtime-host-environment-S1, javascript-node-js-apis-and-runtime-host-environment-S2, javascript-node-js-apis-and-runtime-host-environment-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **javascript-node-js-apis-and-runtime-host-environment-S1 — File system** — Node.js v22 file-system APIs and promise-based operations
  - URL: https://nodejs.org/docs/latest-v22.x/api/fs.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-node-js-apis-and-runtime-host-environment-S2 — Events** — EventEmitter, event dispatch and once-based promise handling
  - URL: https://nodejs.org/docs/latest-v22.x/api/events.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **javascript-node-js-apis-and-runtime-host-environment-S3 — Process** — Process runtime information and process lifecycle
  - URL: https://nodejs.org/docs/latest-v22.x/api/process.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — JDK, source files and program execution
**Topic:** `jdk-source-files-and-program-execution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-jdk-source-files-and-program-execution-C1** — The JDK supplies the compiler, launcher, diagnostic and packaging tools; the JVM executes class files.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jdk-source-files-and-program-execution-S1, java-jdk-source-files-and-program-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jdk-source-files-and-program-execution-C2** — `javac` translates source into class files, while `java` launches a class or module.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jdk-source-files-and-program-execution-S1, java-jdk-source-files-and-program-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jdk-source-files-and-program-execution-C3** — A reproducible build records the JDK vendor/build, `--release` target, dependencies, encoding and compiler flags.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jdk-source-files-and-program-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jdk-source-files-and-program-execution-C4** — Compile with `javac --release 21 -d out HelloCodivara.java`, then run with `java -cp out HelloCodivara learner`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jdk-source-files-and-program-execution-S2, java-jdk-source-files-and-program-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jdk-source-files-and-program-execution-C5** — The source-file shortcut is `java HelloCodivara.java learner`; it does not replace a reproducible multi-module build.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jdk-source-files-and-program-execution-S1, java-jdk-source-files-and-program-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-jdk-source-files-and-program-execution-S1 — The javac Command — Configuring a Compilation** — Configuring a Compilation; source files; output directory; class path and module path
  - URL: https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **java-jdk-source-files-and-program-execution-S2 — The java Command — Source-File Mode** — Using Source-File Mode to Launch Single-File Source-Code Programs; launcher options and source-version selection
  - URL: https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Java — Primitive types, references and operators
**Topic:** `primitive-types-references-and-operators`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-primitive-types-references-and-operators-C1** — Primitive variables hold primitive values; reference variables hold references to objects or `null`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-primitive-types-references-and-operators-S1, java-primitive-types-references-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-primitive-types-references-and-operators-C2** — Java passes every argument by value: for an object parameter, the copied value is the reference, so a method can mutate the referenced object but cannot reassign the caller’s variable.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-primitive-types-references-and-operators-S1, java-primitive-types-references-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-primitive-types-references-and-operators-C3** — Numeric promotion, narrowing conversion, boxing and unboxing are context-defined.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-primitive-types-references-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-primitive-types-references-and-operators-C4** — Reassigning local parameters does not reassign the caller’s variables; mutating the object reached through the copied reference remains visible to the caller.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-primitive-types-references-and-operators-S1, java-primitive-types-references-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-primitive-types-references-and-operators-S1 — JLS Chapter 4 — Types, Values, and Variables** — §4.1 kinds of types; §4.2 primitive types; §4.3 reference types; §4.12 variables
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-primitive-types-references-and-operators-S2 — JLS Chapter 5 — Conversions and Contexts** — §5.1 primitive/reference conversions; §5.2 assignment context; §5.6 numeric contexts
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Control flow, arrays and strings
**Topic:** `control-flow-arrays-and-strings`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-control-flow-arrays-and-strings-C1** — Branching and loops select control paths; arrays are fixed-length objects whose indices are checked at runtime.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-control-flow-arrays-and-strings-S2, java-control-flow-arrays-and-strings-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-control-flow-arrays-and-strings-C2** — `String` is immutable, so operations that appear to modify text return a new value.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-control-flow-arrays-and-strings-S3, java-control-flow-arrays-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-control-flow-arrays-and-strings-C3** — The call to `toUpperCase` does not mutate `label`; the returned String is captured in `normalized`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-control-flow-arrays-and-strings-S3, java-control-flow-arrays-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-control-flow-arrays-and-strings-C4** — `Locale.ROOT` avoids language-specific casing changes for identifiers/protocol-like text.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: java-control-flow-arrays-and-strings-S1, java-control-flow-arrays-and-strings-S2, java-control-flow-arrays-and-strings-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **java-control-flow-arrays-and-strings-S1 — JLS Chapter 14 — Blocks and Statements** — §14.2 blocks; §14.9 if; §14.12 while; §14.14 for; §14.17 return
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-control-flow-arrays-and-strings-S2 — JLS Chapter 10 — Arrays** — §10.1 array component types; §10.2 array variables; §10.4 array access
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-control-flow-arrays-and-strings-S3 — String (Java SE 21 API)** — String immutability; equality, substring and character sequence methods
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Classes, objects, constructors and records
**Topic:** `classes-objects-constructors-and-records`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-classes-objects-constructors-and-records-C1** — A class declares state and behavior; each object has its own instance state.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-classes-objects-constructors-and-records-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-classes-objects-constructors-and-records-C2** — A record is a restricted class intended as a transparent data aggregate: its component fields are final, accessors and value-oriented `equals`/`hashCode`/`toString` are generated unless explicitly declared.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-classes-objects-constructors-and-records-S1, java-classes-objects-constructors-and-records-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-classes-objects-constructors-and-records-C3** — The compact canonical constructor validates record components before the record is fully constructed.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-classes-objects-constructors-and-records-S1, java-classes-objects-constructors-and-records-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-classes-objects-constructors-and-records-C4** — `BigDecimal` provides decimal arithmetic, and the record exposes a concise value-oriented API.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-classes-objects-constructors-and-records-S2, java-classes-objects-constructors-and-records-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-classes-objects-constructors-and-records-S1 — JLS Chapter 8 — Class Declarations and Constructors** — §8.1 class declarations; §8.3 fields; §8.4 methods; §8.8 constructors; §8.10 record classes
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **java-classes-objects-constructors-and-records-S2 — Record (Java SE 21 API)** — Record superclass contract and generated record members
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Inheritance, interfaces and polymorphism
**Topic:** `inheritance-interfaces-and-polymorphism`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-inheritance-interfaces-and-polymorphism-C1** — Java classes have single class inheritance and may implement multiple interfaces.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-inheritance-interfaces-and-polymorphism-S1, java-inheritance-interfaces-and-polymorphism-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-inheritance-interfaces-and-polymorphism-C2** — Instance method dispatch is dynamically selected according to the runtime class, while field access and static method hiding follow different rules.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-inheritance-interfaces-and-polymorphism-S2, java-inheritance-interfaces-and-polymorphism-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-inheritance-interfaces-and-polymorphism-C3** — Interfaces model capabilities/contracts; composition is often preferable when reuse does not represent a true subtype relationship.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-inheritance-interfaces-and-polymorphism-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-inheritance-interfaces-and-polymorphism-C4** — The variable and method parameter use the interface type, so callers depend on the capability contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-inheritance-interfaces-and-polymorphism-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-inheritance-interfaces-and-polymorphism-C5** — At runtime the implementation of `authorize` is selected from the object’s actual class.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: java-inheritance-interfaces-and-polymorphism-S1, java-inheritance-interfaces-and-polymorphism-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **java-inheritance-interfaces-and-polymorphism-S1 — JLS Chapter 8 — Inheritance and Overriding** — §8.1.4 superclasses; §8.4.8 inheritance, overriding and hiding
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **java-inheritance-interfaces-and-polymorphism-S2 — JLS Chapter 9 — Interfaces** — §9.1 interface declarations; §9.4 method declarations; §9.4.1 inheritance and overriding
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Exceptions, packages and access control
**Topic:** `exceptions-packages-and-access-control`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-exceptions-packages-and-access-control-C1** — Checked exceptions are part of compile-time exception analysis; unchecked exceptions include RuntimeException and Error families.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-exceptions-packages-and-access-control-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-exceptions-packages-and-access-control-C2** — Packages group declarations; access modifiers define visibility, while modules can additionally control which packages are exported to other modules.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-exceptions-packages-and-access-control-S2, java-exceptions-packages-and-access-control-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-exceptions-packages-and-access-control-C3** — The method declares the checked IOException, while malformed numeric input remains an unchecked NumberFormatException and absent input is reported as an argument contract violation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-exceptions-packages-and-access-control-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-exceptions-packages-and-access-control-S1 — JLS Chapter 11 — Exceptions** — §11.1 exception types; §11.2 compile-time checking; §11.3 run-time handling
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-exceptions-packages-and-access-control-S2 — JLS Chapter 7 — Packages and Modules** — §7.1 compilation units; §7.4 package declarations; §7.7 module declarations
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-exceptions-packages-and-access-control-S3 — JLS Chapter 6 — Names and Accessibility** — §6.6 access control; accessible members and types
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Generics and Collections Framework
**Topic:** `generics-and-collections-framework`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-generics-and-collections-framework-C1** — Most Java generic type arguments are erased at runtime, so parameterized types do not provide ordinary reified element-type checks.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-generics-and-collections-framework-S1, java-generics-and-collections-framework-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-generics-and-collections-framework-C2** — `merge` expresses frequency accumulation without a separate contains/get/put sequence.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: java-generics-and-collections-framework-S1, java-generics-and-collections-framework-S2, java-generics-and-collections-framework-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **java-generics-and-collections-framework-C3** — HashMap iteration order is unspecified, so the printed key order is not a contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-generics-and-collections-framework-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-generics-and-collections-framework-S1 — JLS §4.5 — Parameterized Types and Type Erasure** — §4.4 type variables; §4.5 parameterized types; §4.6 type erasure; §4.8 raw types
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-generics-and-collections-framework-S2 — The Collections Framework Overview** — Framework interfaces, implementations, algorithms and design goals
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/doc-files/coll-overview.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-generics-and-collections-framework-S3 — Map (Java SE 21 API)** — Key uniqueness, value mapping, default methods and null behavior by implementation
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Lambdas, functional interfaces and Stream API
**Topic:** `lambdas-functional-interfaces-and-stream-api`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-lambdas-functional-interfaces-and-stream-api-C1** — A stream pipeline is a declarative aggregate computation with a source, zero or more intermediate operations and a terminal operation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-lambdas-functional-interfaces-and-stream-api-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-lambdas-functional-interfaces-and-stream-api-C2** — Streams are not collections; pipelines are generally lazy until a terminal operation is invoked and should avoid interfering with their source or relying on side effects.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-lambdas-functional-interfaces-and-stream-api-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-lambdas-functional-interfaces-and-stream-api-C3** — The predicate is a lambda targeting Predicate<Integer>; the method reference maps an Integer to an int; the terminal sum evaluates the pipeline.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-lambdas-functional-interfaces-and-stream-api-S2, java-lambdas-functional-interfaces-and-stream-api-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-lambdas-functional-interfaces-and-stream-api-C4** — Primitive specialization avoids boxing each mapped result into a Stream<Integer>.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-lambdas-functional-interfaces-and-stream-api-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-lambdas-functional-interfaces-and-stream-api-S1 — JLS Chapter 9 — Functional Interfaces** — §9.8 functional interfaces; function descriptors and inherited abstract methods
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-lambdas-functional-interfaces-and-stream-api-S2 — JLS Chapter 15 — Lambda Expressions and Method References** — §15.13 method references; §15.27 lambda expressions; target typing
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-lambdas-functional-interfaces-and-stream-api-S3 — Stream (Java SE 21 API)** — Stream pipelines; intermediate/terminal operations; behavioral parameters and side-effect constraints
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Concurrency, threads and virtual threads
**Topic:** `concurrency-threads-and-virtual-threads`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-concurrency-threads-and-virtual-threads-C1** — Concurrency concerns overlapping tasks; parallelism concerns simultaneous execution.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-concurrency-threads-and-virtual-threads-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-concurrency-threads-and-virtual-threads-C2** — Shared mutable state requires a correctness mechanism such as confinement, immutability, locks, atomics or concurrent collections.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-concurrency-threads-and-virtual-threads-S1, java-concurrency-threads-and-virtual-threads-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-concurrency-threads-and-virtual-threads-C3** — Java 21 virtual threads are lightweight threads suited to high-concurrency tasks that spend much of their time blocked on I/O; they do not make CPU-bound computation faster.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-concurrency-threads-and-virtual-threads-S1, java-concurrency-threads-and-virtual-threads-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-concurrency-threads-and-virtual-threads-C4** — `Future.get` waits for completion and propagates task failure through an execution exception.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-concurrency-threads-and-virtual-threads-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-concurrency-threads-and-virtual-threads-C5** — Closing the executor waits for submitted work according to the ExecutorService lifecycle contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-concurrency-threads-and-virtual-threads-S3, java-concurrency-threads-and-virtual-threads-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-concurrency-threads-and-virtual-threads-S1 — Java Concurrency Tutorial** — Concurrency utilities: executors, synchronization, locks, atomics and task execution
  - URL: https://docs.oracle.com/en/java/javase/21/core/concurrency.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-concurrency-threads-and-virtual-threads-S2 — Virtual Threads (Java SE 21)** — What is a virtual thread; creation; adoption guidance; pinning; throughput versus latency
  - URL: https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-concurrency-threads-and-virtual-threads-S3 — Thread (Java SE 21 API)** — Platform and virtual thread lifecycle; builders and thread state
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — JVM, class loading and memory areas
**Topic:** `jvm-class-loading-and-memory-areas`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-jvm-class-loading-and-memory-areas-C1** — The JVM specification describes class-file structure and abstract runtime data areas.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jvm-class-loading-and-memory-areas-S1, java-jvm-class-loading-and-memory-areas-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jvm-class-loading-and-memory-areas-C2** — A JVM loads classes through class loaders, links them (including verification and preparation) and initializes them according to specified rules.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jvm-class-loading-and-memory-areas-S2, java-jvm-class-loading-and-memory-areas-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jvm-class-loading-and-memory-areas-C3** — Heap, per-thread stacks and method-area concepts are specification-level abstractions; concrete memory layout is implementation-specific.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jvm-class-loading-and-memory-areas-S1, java-jvm-class-loading-and-memory-areas-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-jvm-class-loading-and-memory-areas-C4** — A null loader for bootstrap-loaded classes is an API convention, not evidence that the class has no loader.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-jvm-class-loading-and-memory-areas-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-jvm-class-loading-and-memory-areas-S1 — JVM Specification Chapter 2 — Runtime Data Areas** — §2.5 runtime data areas: pc register, JVM stacks, heap, method area and runtime constant pool
  - URL: https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-jvm-class-loading-and-memory-areas-S2 — JVM Specification Chapter 5 — Loading, Linking and Initializing** — §5.3 loading; §5.4 linking/verification; §5.5 initialization
  - URL: https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Java — Garbage collection and performance tuning
**Topic:** `garbage-collection-and-performance-tuning`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-garbage-collection-and-performance-tuning-C1** — Garbage collection reclaims heap memory that is no longer reachable under the collector’s reachability model.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-garbage-collection-and-performance-tuning-S1, java-garbage-collection-and-performance-tuning-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-garbage-collection-and-performance-tuning-C2** — It does not close files, sockets or database connections and does not guarantee when memory is reclaimed.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-garbage-collection-and-performance-tuning-S1, java-garbage-collection-and-performance-tuning-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-garbage-collection-and-performance-tuning-C3** — Performance tuning starts with an objective (latency, throughput, footprint), representative workload, logs/profiles and a repeatable baseline—not with random flag changes.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-garbage-collection-and-performance-tuning-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-garbage-collection-and-performance-tuning-C4** — The code samples coarse JVM management counters without forcing collection.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: java-garbage-collection-and-performance-tuning-S1, java-garbage-collection-and-performance-tuning-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **java-garbage-collection-and-performance-tuning-C5** — Values are point-in-time observations and can change immediately; collection counts may be unavailable from a bean and are normalized only for display.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-garbage-collection-and-performance-tuning-S1, java-garbage-collection-and-performance-tuning-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-garbage-collection-and-performance-tuning-S1 — Introduction to Garbage Collection Tuning (Java SE 21)** — What a garbage collector does; collector goals and selection
  - URL: https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-garbage-collection-and-performance-tuning-S2 — The java Command — Garbage Collection Options** — Advanced Garbage Collection Options; unified logging and diagnostic options
  - URL: https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Java — Reflection, annotations, modules and I/O
**Topic:** `reflection-annotations-modules-and-i-o`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.

### Claim-to-source findings
- **java-reflection-annotations-modules-and-i-o-C1** — Reflection inspects runtime classes, constructors, fields, methods and annotations.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-reflection-annotations-modules-and-i-o-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-reflection-annotations-modules-and-i-o-C2** — Annotation visibility depends on retention policy; runtime frameworks commonly require `RetentionPolicy.RUNTIME`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-reflection-annotations-modules-and-i-o-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-reflection-annotations-modules-and-i-o-C3** — I/O resources should be closed deterministically with try-with-resources; paths and serialized metadata remain trust boundaries.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-reflection-annotations-modules-and-i-o-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **java-reflection-annotations-modules-and-i-o-C4** — The method is public and discoverable through `getMethod`; a non-public member or a non-open module can impose additional reflective-access constraints.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: java-reflection-annotations-modules-and-i-o-S1, java-reflection-annotations-modules-and-i-o-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **java-reflection-annotations-modules-and-i-o-S1 — JLS Chapter 7 — Packages and Modules** — §7.7 module declarations; §7.7.2 exports; §7.7.3 opens; module readability and accessibility
  - URL: https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-reflection-annotations-modules-and-i-o-S2 — AnnotatedElement (Java SE 21 API)** — Runtime-visible annotations and annotation lookup methods
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AnnotatedElement.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **java-reflection-annotations-modules-and-i-o-S3 — Files (Java SE 21 API)** — File read/write APIs; resource and path handling
  - URL: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C — Compilation model and translation units
**Topic:** `compilation-model-and-translation-units`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-compilation-model-and-translation-units-C1** — C translation proceeds through preprocessing, translation-unit analysis, translation and linking before program startup.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-compilation-model-and-translation-units-S1, c-compilation-model-and-translation-units-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-compilation-model-and-translation-units-C2** — A header supplies declarations and shared type definitions; it should not accidentally define externally linked objects or non-inline functions in multiple translation units.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-compilation-model-and-translation-units-S1, c-compilation-model-and-translation-units-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-compilation-model-and-translation-units-C3** — File-scope static gives internal linkage; an ordinary external definition must have one program-wide definition.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-compilation-model-and-translation-units-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-compilation-model-and-translation-units-C4** — The linker resolves symbols, not C type safety across independently compiled interfaces.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: c-compilation-model-and-translation-units-S1, c-compilation-model-and-translation-units-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-compilation-model-and-translation-units-C5** — The prototype lets main.c type-check the call without seeing the implementation.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: c-compilation-model-and-translation-units-S1, c-compilation-model-and-translation-units-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-compilation-model-and-translation-units-S1 — WG14 N2176 — 5.1.1.1 Program structure / WG14 N2176 — 6.2.2 Linkages of identifiers / WG14 N2176 — 6.9 External definitions** — Translation phases and source-file processing; External and internal linkage; External object and function definitions; Translation phases and source-file processing; External and internal linkage; External object and function definitions; Translation phases and source-file processing; External and internal linkage; External object and function definitions
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **c-compilation-model-and-translation-units-S2 — GCC — Options controlling the kind of output** — -E, -S, -c and link-stage behavior
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C — Types, declarations and conversions
**Topic:** `types-declarations-and-conversions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-types-declarations-and-conversions-C1** — Integer promotions and the usual arithmetic conversions determine expression types before operations; signed overflow is undefined, while unsigned arithmetic is modulo the type range.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-types-declarations-and-conversions-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-types-declarations-and-conversions-C2** — Narrowing conversions can lose information, and the range of plain char and several integer types is implementation-defined.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-types-declarations-and-conversions-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-types-declarations-and-conversions-C3** — The addition is evaluated after integer promotion, then explicitly converted to uint8_t; where uint8_t exists, the result is reduced to its 8-bit unsigned range.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-types-declarations-and-conversions-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-types-declarations-and-conversions-C4** — The format macro matches the exact-width integer type without assuming its underlying typedef spelling.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-types-declarations-and-conversions-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-types-declarations-and-conversions-C5** — Exact-width typedefs are optional when the implementation cannot provide the required representation.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-types-declarations-and-conversions-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-types-declarations-and-conversions-S1 — WG14 N2176 — 6.2.5 Types / WG14 N2176 — 6.3 Conversions / WG14 N2176 — 6.5 Expressions / WG14 N2176 — 7.20 Integer types** — Integer types, ranges and representations; Integer promotions and usual arithmetic conversions; Expression type and evaluation rules; stdint.h exact-width and limit macros; Integer types, ranges and representations; Integer promotions and usual arithmetic conversions; Expression type and evaluation rules; stdint.h exact-width and limit macros; Integer types, ranges and representations; Integer promotions and usual arithmetic conversions; Expression type and evaluation rules; stdint.h exact-width and limit macros
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Expressions, operators and control flow
**Topic:** `expressions-operators-and-control-flow`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-expressions-operators-and-control-flow-C1** — C expressions have precedence, associativity, value category and sequencing rules.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-expressions-operators-and-control-flow-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-expressions-operators-and-control-flow-C2** — Parentheses clarify grouping but do not create sequencing between unsequenced side effects.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-expressions-operators-and-control-flow-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-expressions-operators-and-control-flow-C3** — The logical operators && and || sequence their left operand before the right and short-circuit; the comma operator sequences its left operand before its right.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-expressions-operators-and-control-flow-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-expressions-operators-and-control-flow-C4** — A condition must be reasoned about using both its type conversions and side effects.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: c-expressions-operators-and-control-flow-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-expressions-operators-and-control-flow-C5** — Since value is zero, the right operand is not evaluated, so the division by zero is avoided.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-expressions-operators-and-control-flow-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-expressions-operators-and-control-flow-S1 — WG14 N2176 — 6.5 Expressions / WG14 N2176 — 6.8 Statements / WG14 N2176 — 6.5.13 Logical AND operator / WG14 N2176 — 6.5.14 Logical OR operator** — Operator precedence, sequencing and expression semantics; Compound, selection and iteration statements; Left-to-right evaluation and short-circuit; Operator precedence, sequencing and expression semantics; Compound, selection and iteration statements; Left-to-right evaluation and short-circuit; Operator precedence, sequencing and expression semantics; Compound, selection and iteration statements; Left-to-right evaluation and short-circuit
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Functions, linkage and storage duration
**Topic:** `functions-linkage-and-storage-duration`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-functions-linkage-and-storage-duration-C1** — Function declarations establish parameter and return types; a prototype with void in its parameter list states that no arguments are accepted.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-functions-linkage-and-storage-duration-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-functions-linkage-and-storage-duration-C2** — Objects have automatic, static, thread or allocated storage duration; identifiers have scope and linkage, which are distinct concepts.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-functions-linkage-and-storage-duration-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-functions-linkage-and-storage-duration-C3** — A pointer returned from a function is valid only if the pointed-to object outlives the use.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-functions-linkage-and-storage-duration-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-functions-linkage-and-storage-duration-C4** — The function has internal linkage because it is declared static at file scope.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-functions-linkage-and-storage-duration-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-functions-linkage-and-storage-duration-C5** — Arguments are copied: the pointer value is passed by value, but dereferencing that copy lets the function update the caller-owned object.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-functions-linkage-and-storage-duration-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-functions-linkage-and-storage-duration-S1 — WG14 N2176 — 6.2.1 Scopes of identifiers / WG14 N2176 — 6.2.2 Linkages of identifiers / WG14 N2176 — 6.2.4 Storage durations of objects / WG14 N2176 — 6.7.6.3 Function declarators** — Block, file and function scope; External, internal and no linkage; Automatic, static, thread and allocated duration; Function parameter type lists and prototypes; Block, file and function scope; External, internal and no linkage; Automatic, static, thread and allocated duration; Function parameter type lists and prototypes; Block, file and function scope; External, internal and no linkage; Automatic, static, thread and allocated duration; Function parameter type lists and prototypes
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Arrays, strings and pointer arithmetic
**Topic:** `arrays-strings-and-pointer-arithmetic`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-arrays-strings-and-pointer-arithmetic-C1** — An array is a contiguous sequence of elements; in most expressions an array expression is converted to a pointer to its first element, but arrays are not pointers.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-arrays-strings-and-pointer-arithmetic-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-arrays-strings-and-pointer-arithmetic-C2** — Pointer arithmetic is defined only within an array object or one past its final element, and the one-past pointer must not be dereferenced.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-arrays-strings-and-pointer-arithmetic-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-arrays-strings-and-pointer-arithmetic-C3** — A C string is a character sequence terminated by a null character; its storage must include that terminator.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-arrays-strings-and-pointer-arithmetic-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-arrays-strings-and-pointer-arithmetic-C4** — The array-size expression works in the scope where values is an actual array, not a pointer parameter.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-arrays-strings-and-pointer-arithmetic-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-arrays-strings-and-pointer-arithmetic-C5** — `values + count` is a valid one-past pointer for comparison and iteration termination; the loop dereferences only pointers before end.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-arrays-strings-and-pointer-arithmetic-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-arrays-strings-and-pointer-arithmetic-S1 — WG14 N2176 — 6.5.2.1 Array subscripting / WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators / WG14 N2176 — 6.5.6 Additive operators / WG14 N2176 — 7.24 String handling** — Array subscripting semantics; Array-to-pointer conversion and parameter adjustment; Pointer arithmetic and one-past rule; String library contracts; Array subscripting semantics; Array-to-pointer conversion and parameter adjustment; Pointer arithmetic and one-past rule; String library contracts; Array subscripting semantics; Array-to-pointer conversion and parameter adjustment; Pointer arithmetic and one-past rule; String library contracts
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Structs, unions, enums and bit-fields
**Topic:** `structs-unions-enums-and-bit-fields`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-structs-unions-enums-and-bit-fields-C1** — Structures group named members, each with its own storage; unions provide overlapping storage where at most one stored member representation is generally active for portable reasoning.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-structs-unions-enums-and-bit-fields-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-structs-unions-enums-and-bit-fields-C2** — Enumerations define integer constants and an implementation-selected compatible integer type.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-structs-unions-enums-and-bit-fields-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-structs-unions-enums-and-bit-fields-C3** — Bit-field allocation order, storage unit and alignment are implementation-defined, so bit-fields are not a portable wire-format specification.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-structs-unions-enums-and-bit-fields-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-structs-unions-enums-and-bit-fields-C4** — The union is initialized through number; reading the character-array member inspects the object representation, which is permitted through a character type, but the byte value and endianness are implementation-dependent and must not be asserted as portable.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-structs-unions-enums-and-bit-fields-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-structs-unions-enums-and-bit-fields-C5** — Padding bytes can exist in structures and object representations are not stable serialization formats.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-structs-unions-enums-and-bit-fields-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-structs-unions-enums-and-bit-fields-S1 — WG14 N2176 — 6.7.2.1 Structure and union specifiers / WG14 N2176 — 6.7.2.2 Enumeration specifiers / WG14 N2176 — 6.7.9 Initialization / WG14 N2176 — 6.5.3.4 sizeof and _Alignof** — Structure, union, padding and bit-field rules; Enumeration constants and compatible integer type; Aggregate and designated initialization; Object size and alignment operators; Structure, union, padding and bit-field rules; Enumeration constants and compatible integer type; Aggregate and designated initialization; Object size and alignment operators; Structure, union, padding and bit-field rules; Enumeration constants and compatible integer type; Aggregate and designated initialization; Object size and alignment operators
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Dynamic allocation and object lifetime
**Topic:** `dynamic-allocation-and-object-lifetime`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-dynamic-allocation-and-object-lifetime-C1** — The allocation functions in stdlib.h return suitably aligned storage or a null pointer on failure.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-dynamic-allocation-and-object-lifetime-S1, c-dynamic-allocation-and-object-lifetime-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-dynamic-allocation-and-object-lifetime-C2** — Allocated storage has a lifetime that ends when it is released with free or reallocated according to realloc rules.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-dynamic-allocation-and-object-lifetime-S1, c-dynamic-allocation-and-object-lifetime-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-dynamic-allocation-and-object-lifetime-C3** — Access after free, double free, invalid free and out-of-bounds access are undefined behavior.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-dynamic-allocation-and-object-lifetime-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-dynamic-allocation-and-object-lifetime-C4** — The allocation size is expressed as count times the pointed-to element size, and failure is checked before dereference.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-dynamic-allocation-and-object-lifetime-S1, c-dynamic-allocation-and-object-lifetime-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-dynamic-allocation-and-object-lifetime-C5** — The loops stay within [0,count). free ends the allocation lifetime; assigning NULL prevents accidental reuse through this particular variable, but does not repair aliases elsewhere.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-dynamic-allocation-and-object-lifetime-S1, c-dynamic-allocation-and-object-lifetime-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-dynamic-allocation-and-object-lifetime-S1 — WG14 N2176 — 6.2.4 Storage durations of objects / WG14 N2176 — 7.22.3 Memory management functions / WG14 N2176 — 7.22.3.5 The realloc function** — Allocated storage duration and lifetime; malloc, calloc, realloc and free contracts; Reallocation success and failure behavior; Allocated storage duration and lifetime; malloc, calloc, realloc and free contracts; Reallocation success and failure behavior; Allocated storage duration and lifetime; malloc, calloc, realloc and free contracts; Reallocation success and failure behavior
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **c-dynamic-allocation-and-object-lifetime-S2 — CERT C — MEM31-C** — Release dynamically allocated memory when no longer needed
  - URL: https://wiki.sei.cmu.edu/confluence/display/c/MEM31-C.+Free+dynamically+allocated+memory+when+no+longer+needed
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C — Preprocessor, headers and macros
**Topic:** `preprocessor-headers-and-macros`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-preprocessor-headers-and-macros-C1** — The preprocessor performs directive processing before the compiler parses C declarations and statements.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-preprocessor-headers-and-macros-S2, c-preprocessor-headers-and-macros-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-preprocessor-headers-and-macros-C2** — Object-like and function-like macros perform token substitution, not typed function calls.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-preprocessor-headers-and-macros-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-preprocessor-headers-and-macros-C3** — Parenthesize macro parameters and the full replacement expression, but prefer inline functions or constants when type checking and single evaluation matter.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-preprocessor-headers-and-macros-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-preprocessor-headers-and-macros-C4** — The macro is safe for this simple argument because n has no side effects and the replacement is fully parenthesized.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-preprocessor-headers-and-macros-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-preprocessor-headers-and-macros-C5** — The inline function evaluates its argument once and has a declared parameter type.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-preprocessor-headers-and-macros-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-preprocessor-headers-and-macros-S1 — WG14 N2176 — 6.10 Preprocessing directives / WG14 N2176 — 6.10.3 Macro replacement / WG14 N2176 — 6.7.4 Function specifiers** — Macro replacement, conditional inclusion and include directives; Function-like macro argument substitution; inline function specifier; Macro replacement, conditional inclusion and include directives; Function-like macro argument substitution; inline function specifier; Macro replacement, conditional inclusion and include directives; Function-like macro argument substitution; inline function specifier
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **c-preprocessor-headers-and-macros-S2 — GCC — Preprocessor Options** — -E and include-path/preprocessor controls
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C — File I/O and standard library
**Topic:** `file-i-o-and-standard-library`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-file-i-o-and-standard-library-C1** — The C standard library exposes streams through FILE pointers. fopen can fail and returns a null pointer; formatted and binary I/O functions return status information that must be checked.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-file-i-o-and-standard-library-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-file-i-o-and-standard-library-C2** — Input parsing should distinguish end-of-file from conversion failure and should validate ranges before converting parsed values to narrower types.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-file-i-o-and-standard-library-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-file-i-o-and-standard-library-C3** — Checking fclose matters because buffered output errors can surface during flush/close.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-file-i-o-and-standard-library-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-file-i-o-and-standard-library-C4** — The file is created in the current working directory, so the lab must use a disposable directory and remove the generated file after evidence capture.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-file-i-o-and-standard-library-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-file-i-o-and-standard-library-C5** — Paths, permissions, encodings, newline translation, file locking and durability are host/environment concerns.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-file-i-o-and-standard-library-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-file-i-o-and-standard-library-S1 — WG14 N2176 — 7.21 Input/output / WG14 N2176 — 7.21.5.3 The fopen function / WG14 N2176 — 7.21.5.1 The fclose function / WG14 N2176 — 7.22.1 Numeric conversion functions** — Streams, buffering, formatted and file I/O; Opening streams and failure result; Flush/close behavior and EOF result; strtol conversion and range handling; Streams, buffering, formatted and file I/O; Opening streams and failure result; Flush/close behavior and EOF result; strtol conversion and range handling; Streams, buffering, formatted and file I/O; Opening streams and failure result; Flush/close behavior and EOF result; strtol conversion and range handling
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Undefined behavior, alignment and portability
**Topic:** `undefined-behavior-alignment-and-portability`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-undefined-behavior-alignment-and-portability-C1** — Undefined behavior means the C standard imposes no requirements on the operation; a compiler may optimize under the assumption that undefined behavior does not occur.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-undefined-behavior-alignment-and-portability-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-undefined-behavior-alignment-and-portability-C2** — Misaligned pointer conversions and dereferences, out-of-bounds access, invalid shifts, signed overflow and use-after-lifetime are common hazards.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-undefined-behavior-alignment-and-portability-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-undefined-behavior-alignment-and-portability-C3** — Portability requires separating ISO C guarantees from implementation-defined choices and environment behavior.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-undefined-behavior-alignment-and-portability-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-undefined-behavior-alignment-and-portability-C4** — The shift count is strictly less than the width of the promoted left operand and the left operand is unsigned.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: c-undefined-behavior-alignment-and-portability-S1, c-undefined-behavior-alignment-and-portability-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-undefined-behavior-alignment-and-portability-C5** — The example reports target properties rather than assuming 8-bit bytes or a fixed int width.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: c-undefined-behavior-alignment-and-portability-S1, c-undefined-behavior-alignment-and-portability-S2
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-undefined-behavior-alignment-and-portability-S1 — WG14 N2176 — 3.4.1, 3.4.3 and 3.4.4 Behavior definitions / WG14 N2176 — 6.2.8 Alignment of objects / WG14 N2176 — 6.5 Expressions / WG14 N2176 — Annex J.2 Undefined behavior** — Implementation-defined, undefined and unspecified behavior; Alignment requirements; Effective type, pointer and arithmetic constraints; Illustrative undefined-behavior cases; Implementation-defined, undefined and unspecified behavior; Alignment requirements; Effective type, pointer and arithmetic constraints; Illustrative undefined-behavior cases; Implementation-defined, undefined and unspecified behavior; Alignment requirements; Effective type, pointer and arithmetic constraints; Illustrative undefined-behavior cases
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **c-undefined-behavior-alignment-and-portability-S2 — GCC — Instrumentation Options** — AddressSanitizer and UndefinedBehaviorSanitizer options
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C — Function pointers and callbacks
**Topic:** `function-pointers-and-callbacks`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-function-pointers-and-callbacks-C1** — A function pointer has a function type and may point to a compatible function.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-function-pointers-and-callbacks-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-function-pointers-and-callbacks-C2** — Calling through an incompatible function pointer type is undefined behavior.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-function-pointers-and-callbacks-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-function-pointers-and-callbacks-C3** — A callback API should define argument meaning, callback lifetime, error/stop behavior and any context pointer.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-function-pointers-and-callbacks-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-function-pointers-and-callbacks-C4** — C has no closure object: state is commonly passed through a separate void pointer whose lifetime and type must be managed by the caller.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-function-pointers-and-callbacks-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-function-pointers-and-callbacks-C5** — The stack variable remains alive for the synchronous call; an asynchronous API would need a longer-lived context and an explicit ownership/lifetime rule.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-function-pointers-and-callbacks-S1
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-function-pointers-and-callbacks-S1 — WG14 N2176 — 6.3.2.1 Lvalues, arrays and function designators / WG14 N2176 — 6.5.2.2 Function calls / WG14 N2176 — 6.7.6.3 Function declarators / WG14 N2176 — 6.2.4 Storage durations of objects** — Function designator conversion; Function call compatibility; Compatible function types and parameter lists; Lifetime of callback context objects; Function designator conversion; Function call compatibility; Compatible function types and parameter lists; Lifetime of callback context objects; Function designator conversion; Function call compatibility; Compatible function types and parameter lists; Lifetime of callback context objects
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C — Build systems, debugging and sanitizers
**Topic:** `build-systems-debugging-and-sanitizers`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.

### Claim-to-source findings
- **c-build-systems-debugging-and-sanitizers-C1** — A reproducible C build records the compiler identity, target, language edition, warning policy, include paths, macros, optimization, linker flags and dependencies.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-build-systems-debugging-and-sanitizers-S2, c-build-systems-debugging-and-sanitizers-S3
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-build-systems-debugging-and-sanitizers-C2** — Debug symbols support source-level debugging; sanitizers instrument selected classes of runtime errors but add constraints and overhead.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-build-systems-debugging-and-sanitizers-S5, c-build-systems-debugging-and-sanitizers-S4
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-build-systems-debugging-and-sanitizers-C3** — The command explicitly selects C17, diagnostics, debug information, no optimization and frame pointers.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-build-systems-debugging-and-sanitizers-S3
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-build-systems-debugging-and-sanitizers-C4** — Those flags describe this GCC build profile, not universal ISO C requirements.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-build-systems-debugging-and-sanitizers-S2, c-build-systems-debugging-and-sanitizers-S4
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.
- **c-build-systems-debugging-and-sanitizers-C5** — Compiler flags differ across GCC, Clang and MSVC; sanitizer availability depends on compiler, runtime and target.
  - Disposition: `PARTIAL_SUPPORT_C17_BALLOT_DRAFT_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: c-build-systems-debugging-and-sanitizers-S2, c-build-systems-debugging-and-sanitizers-S4
  - Note: Keep the standard status explicit; the linked source is a committee ballot/working draft, not the published ISO standard.

### Exact topic source sections
- **c-build-systems-debugging-and-sanitizers-S1 — WG14 N2176 — 5.1.1.1 Program structure** — Translation phases
  - URL: https://teaching.csse.uwa.edu.au/units/CITS2002/resources/n2176.pdf
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **c-build-systems-debugging-and-sanitizers-S2 — GCC — Overall Options** — Compiler driver stages and -c
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **c-build-systems-debugging-and-sanitizers-S3 — GCC — Warning Options** — Diagnostic and warning policy
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **c-build-systems-debugging-and-sanitizers-S4 — GCC — Instrumentation Options** — Sanitizer instrumentation
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **c-build-systems-debugging-and-sanitizers-S5 — GDB — Debugging with GDB** — Source-level debugger workflow
  - URL: https://sourceware.org/gdb/current/onlinedocs/gdb/
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Compilation, translation units and build model
**Topic:** `compilation-translation-units-and-build-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-compilation-translation-units-and-build-model-C1** — A C++ translation unit is the result of processing one source file and the headers it includes after preprocessing.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-compilation-translation-units-and-build-model-S3, cpp-compilation-translation-units-and-build-model-S1
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-compilation-translation-units-and-build-model-C2** — A typical toolchain performs preprocessing, compilation to an object file, then linking.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-compilation-translation-units-and-build-model-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-compilation-translation-units-and-build-model-C3** — The compiler checks a translation unit in isolation; the linker resolves external symbols across object files and libraries.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-compilation-translation-units-and-build-model-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-compilation-translation-units-and-build-model-C4** — A declaration tells a translation unit about an entity, while a definition supplies the entity.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-compilation-translation-units-and-build-model-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-compilation-translation-units-and-build-model-C5** — Header files commonly contain declarations, templates and inline definitions; non-inline function or variable definitions generally belong in one implementation file.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-compilation-translation-units-and-build-model-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-compilation-translation-units-and-build-model-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-compilation-translation-units-and-build-model-S2 — GCC — Overall Options** — Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior; Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior; Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior; Preprocessing, compilation, assembly and linking options; implementation-specific tool behavior.
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-compilation-translation-units-and-build-model-S3 — C++ working draft — [lex.separate] Separate translation** — [lex.separate] Separate translation; translation units and separate translation.
  - URL: https://eel.is/c++draft/lex.separate
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## C++ — Types, initialization and expressions
**Topic:** `types-initialization-and-expressions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-types-initialization-and-expressions-C1** — The type system determines which operations are valid and how expressions are evaluated, but it does not automatically validate external data or prevent every narrowing conversion.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-types-initialization-and-expressions-S2, cpp-types-initialization-and-expressions-S4
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-types-initialization-and-expressions-C2** — Initialization syntax matters: `T x;` default-initializes, `T x{};` value/list-initializes according to the type, and `T x{expr};` uses list-initialization rules that reject many narrowing conversions.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-types-initialization-and-expressions-S3, cpp-types-initialization-and-expressions-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-types-initialization-and-expressions-C3** — Copy-initialization (`T x = expr`) and direct-initialization (`T x(expr)`) can select different constructors and conversion paths.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-types-initialization-and-expressions-S4, cpp-types-initialization-and-expressions-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-types-initialization-and-expressions-C4** — `auto` deduces a type from an initializer; `decltype` follows its own rules.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-types-initialization-and-expressions-S2, cpp-types-initialization-and-expressions-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-types-initialization-and-expressions-C5** — Integer promotions, usual arithmetic conversions, signed/unsigned interactions and floating-point representation can change results.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-types-initialization-and-expressions-S4
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-types-initialization-and-expressions-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-types-initialization-and-expressions-S2 — C++ working draft — [basic.types] Types** — [basic.types] Fundamental and compound types.
  - URL: https://eel.is/c++draft/basic.types
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-types-initialization-and-expressions-S3 — C++ working draft — [dcl.init] Initializers** — [dcl.init] General initialization and list-initialization.
  - URL: https://eel.is/c++draft/dcl.init
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-types-initialization-and-expressions-S4 — C++ working draft — [expr] Expressions** — [expr] Expression rules; edition-specific reconciliation pending.
  - URL: https://eel.is/c++draft/expr
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — References, pointers and object lifetime
**Topic:** `references-pointers-and-object-lifetime`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-references-pointers-and-object-lifetime-C1** — An lvalue reference binds to an object or function and cannot be reseated after initialization.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-references-pointers-and-object-lifetime-S4, cpp-references-pointers-and-object-lifetime-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-references-pointers-and-object-lifetime-C2** — A pointer is an object that stores an address-like value; it can be null, reassigned and used for indirection only when it designates a suitable live object.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-references-pointers-and-object-lifetime-S3, cpp-references-pointers-and-object-lifetime-S4
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-references-pointers-and-object-lifetime-C3** — A reference is not an ownership type: it does not extend the lifetime of an arbitrary object in every context and it does not keep heap storage alive.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-references-pointers-and-object-lifetime-S4, cpp-references-pointers-and-object-lifetime-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-references-pointers-and-object-lifetime-C4** — Lifetime begins and ends according to object creation and destruction rules; using a pointer or reference outside the referred object’s lifetime is invalid.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-references-pointers-and-object-lifetime-S4, cpp-references-pointers-and-object-lifetime-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-references-pointers-and-object-lifetime-C5** — Returning a reference to a local variable is a classic dangling-reference bug.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-references-pointers-and-object-lifetime-S4, cpp-references-pointers-and-object-lifetime-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-references-pointers-and-object-lifetime-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-references-pointers-and-object-lifetime-S2 — C++ working draft — [dcl.ref] References** — [dcl.ref] Lvalue and rvalue reference declarations.
  - URL: https://eel.is/c++draft/dcl.ref
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-references-pointers-and-object-lifetime-S3 — C++ working draft — [dcl.ptr] Pointers** — [dcl.ptr] Pointer declarators and cv-qualification.
  - URL: https://eel.is/c++draft/dcl.ptr
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-references-pointers-and-object-lifetime-S4 — C++ working draft — [basic.life] Lifetime** — [basic.life] Object and reference lifetime.
  - URL: https://eel.is/c++draft/basic.life
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Classes, constructors, destructors and RAII
**Topic:** `classes-constructors-destructors-and-raii`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-classes-constructors-destructors-and-raii-C1** — Constructors initialize bases and members in declaration order, regardless of the textual order in the member-initializer list; use that fact when members depend on earlier members.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-classes-constructors-destructors-and-raii-S4, cpp-classes-constructors-destructors-and-raii-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-classes-constructors-destructors-and-raii-C2** — A constructor that fails does not complete construction of the object, but already-constructed subobjects are destroyed automatically.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-classes-constructors-destructors-and-raii-S2, cpp-classes-constructors-destructors-and-raii-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-classes-constructors-destructors-and-raii-C3** — A destructor runs when an object’s lifetime ends and should release resources without throwing.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-classes-constructors-destructors-and-raii-S4, cpp-classes-constructors-destructors-and-raii-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-classes-constructors-destructors-and-raii-C4** — RAII (resource acquisition is initialization) binds a resource lifetime to an object lifetime: acquire in a constructor or factory, release in a destructor.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-classes-constructors-destructors-and-raii-S2, cpp-classes-constructors-destructors-and-raii-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-classes-constructors-destructors-and-raii-C5** — Rule of Zero is the preferred default: compose RAII members and avoid writing special members.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-classes-constructors-destructors-and-raii-S2, cpp-classes-constructors-destructors-and-raii-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-classes-constructors-destructors-and-raii-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-classes-constructors-destructors-and-raii-S2 — C++ working draft — [class] Classes** — [class] Class definitions and members.
  - URL: https://eel.is/c++draft/class
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-classes-constructors-destructors-and-raii-S3 — C++ working draft — [class.ctor] Constructors** — [class.ctor] Constructors, including default/copy/move constructors.
  - URL: https://eel.is/c++draft/class.ctor
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **cpp-classes-constructors-destructors-and-raii-S4 — C++ working draft — [class.dtor] Destructors** — [class.dtor] Destructor declarations and semantics.
  - URL: https://eel.is/c++draft/class.dtor
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Inheritance, polymorphism and virtual dispatch
**Topic:** `inheritance-polymorphism-and-virtual-dispatch`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-inheritance-polymorphism-and-virtual-dispatch-C1** — Public inheritance models an is-a relationship: code using the base interface should remain correct when given a derived object.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-inheritance-polymorphism-and-virtual-dispatch-S2, cpp-inheritance-polymorphism-and-virtual-dispatch-S1
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-inheritance-polymorphism-and-virtual-dispatch-C2** — A virtual function call through a base reference or pointer dispatches to the final overrider for the dynamic type, subject to construction/destruction rules.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-inheritance-polymorphism-and-virtual-dispatch-S2, cpp-inheritance-polymorphism-and-virtual-dispatch-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-inheritance-polymorphism-and-virtual-dispatch-C3** — A class with a pure virtual function is abstract and cannot be instantiated directly.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-inheritance-polymorphism-and-virtual-dispatch-S2, cpp-inheritance-polymorphism-and-virtual-dispatch-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-inheritance-polymorphism-and-virtual-dispatch-C4** — If objects may be deleted through a base pointer, the base destructor generally must be virtual; otherwise deleting a derived object through a base pointer has undefined behavior.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-inheritance-polymorphism-and-virtual-dispatch-S2, cpp-inheritance-polymorphism-and-virtual-dispatch-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-inheritance-polymorphism-and-virtual-dispatch-C5** — Object slicing occurs when a derived object is copied into a base object by value, discarding the derived portion.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-inheritance-polymorphism-and-virtual-dispatch-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-inheritance-polymorphism-and-virtual-dispatch-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-inheritance-polymorphism-and-virtual-dispatch-S2 — C++ working draft — [class.derived] Derived classes** — [class.derived] Base classes, virtual functions and abstract classes.
  - URL: https://eel.is/c++draft/class.derived
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-inheritance-polymorphism-and-virtual-dispatch-S3 — C++ working draft — [class.virtual] Virtual functions** — [class.virtual] Virtual functions, final overriders and virtual dispatch.
  - URL: https://eel.is/c++draft/class.virtual
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Templates, concepts and generic programming
**Topic:** `templates-concepts-and-generic-programming`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-templates-concepts-and-generic-programming-C1** — Templates parameterize functions, classes and aliases over types and values.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-templates-concepts-and-generic-programming-S2, cpp-templates-concepts-and-generic-programming-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-templates-concepts-and-generic-programming-C2** — A template is instantiated when a specialization is needed; many errors are therefore diagnosed only when a particular specialization is instantiated.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-templates-concepts-and-generic-programming-S3, cpp-templates-concepts-and-generic-programming-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-templates-concepts-and-generic-programming-C3** — Template argument deduction and overload resolution determine which candidate is selected.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-templates-concepts-and-generic-programming-S2, cpp-templates-concepts-and-generic-programming-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-templates-concepts-and-generic-programming-C4** — C++20 concepts name compile-time predicates over template arguments and can constrain declarations with `requires`; they improve the expression of requirements and often produce clearer diagnostics, but they do not prove runtime properties.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-templates-concepts-and-generic-programming-S3, cpp-templates-concepts-and-generic-programming-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-templates-concepts-and-generic-programming-C5** — A constrained template should state the operations and semantic expectations it needs.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-templates-concepts-and-generic-programming-S3, cpp-templates-concepts-and-generic-programming-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-templates-concepts-and-generic-programming-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-templates-concepts-and-generic-programming-S2 — C++ working draft — [temp] Templates** — [temp] Template parameters, arguments and specialization.
  - URL: https://eel.is/c++draft/temp
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-templates-concepts-and-generic-programming-S3 — C++ working draft — [temp.constr] Template constraints** — [temp.constr] Constraints and constrained declarations.
  - URL: https://eel.is/c++draft/temp.constr
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — STL containers, iterators and algorithms
**Topic:** `stl-containers-iterators-and-algorithms`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-stl-containers-iterators-and-algorithms-C1** — The standard library provides sequence containers such as `vector`, `deque` and `list`, associative containers such as `map` and `set`, and unordered associative containers such as `unordered_map` and `unordered_set`.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-stl-containers-iterators-and-algorithms-S2, cpp-stl-containers-iterators-and-algorithms-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-stl-containers-iterators-and-algorithms-C2** — `vector` is contiguous and usually the default sequence container; growth can reallocate and invalidate pointers, references and iterators.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-stl-containers-iterators-and-algorithms-S2, cpp-stl-containers-iterators-and-algorithms-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-stl-containers-iterators-and-algorithms-C3** — Erasing an element invalidates iterators according to the container-specific rules.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-stl-containers-iterators-and-algorithms-S2, cpp-stl-containers-iterators-and-algorithms-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-stl-containers-iterators-and-algorithms-C4** — Iterators abstract traversal; the algorithm’s required iterator category and range preconditions matter.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-stl-containers-iterators-and-algorithms-S3, cpp-stl-containers-iterators-and-algorithms-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-stl-containers-iterators-and-algorithms-C5** — Most classic algorithms operate on half-open `[first,last)` ranges and do not own the container.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-stl-containers-iterators-and-algorithms-S3, cpp-stl-containers-iterators-and-algorithms-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-stl-containers-iterators-and-algorithms-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-stl-containers-iterators-and-algorithms-S2 — C++ working draft — [vector] Class template vector** — [vector] Contiguous sequence container requirements and operations.
  - URL: https://eel.is/c++draft/vector
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-stl-containers-iterators-and-algorithms-S3 — C++ working draft — [algorithms] Algorithms library** — [algorithms] Algorithm requirements, non-modifying and modifying sequence operations.
  - URL: https://eel.is/c++draft/algorithms
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Move semantics and value categories
**Topic:** `move-semantics-and-value-categories`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-move-semantics-and-value-categories-C1** — Every expression has a value category: lvalues identify objects with identity, xvalues denote expiring objects, and prvalues are pure rvalues.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-move-semantics-and-value-categories-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-move-semantics-and-value-categories-C2** — A named variable is an lvalue expression even if its declared type is an rvalue reference.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: cpp-move-semantics-and-value-categories-S1, cpp-move-semantics-and-value-categories-S2, cpp-move-semantics-and-value-categories-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-move-semantics-and-value-categories-C3** — `std::move` is a cast that produces an xvalue; it does not move anything by itself.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-move-semantics-and-value-categories-S2, cpp-move-semantics-and-value-categories-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-move-semantics-and-value-categories-C4** — A move constructor or move assignment operator may then be selected if available.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-move-semantics-and-value-categories-S2, cpp-move-semantics-and-value-categories-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-move-semantics-and-value-categories-C5** — A moved-from standard-library object remains valid but its value is generally unspecified unless a type documents a stronger postcondition; it is not destroyed and still must be safely destructible or assignable.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-move-semantics-and-value-categories-S3, cpp-move-semantics-and-value-categories-S1
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-move-semantics-and-value-categories-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-move-semantics-and-value-categories-S2 — C++ working draft — [class.copy.ctor] Copy/move constructors** — [class.copy.ctor] Copy and move constructor conditions and behavior.
  - URL: https://eel.is/c++draft/class.copy.ctor
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-move-semantics-and-value-categories-S3 — C++ working draft — [basic.life] Lifetime** — [basic.life] Object lifetime and valid use after moves; do not equate moved-from with destroyed.
  - URL: https://eel.is/c++draft/basic.life
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Lambdas, ranges and modern C++ features
**Topic:** `lambdas-ranges-and-modern-c-features`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-lambdas-ranges-and-modern-c-features-C1** — A lambda expression creates a closure object whose type is unique and unnamed.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-lambdas-ranges-and-modern-c-features-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-lambdas-ranges-and-modern-c-features-C2** — Captures determine which local state is available: capture by value stores a copy in the closure, while capture by reference refers to an external object whose lifetime must outlast every invocation.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-lambdas-ranges-and-modern-c-features-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-lambdas-ranges-and-modern-c-features-C3** — Returning or storing a closure that captures local variables by reference can create dangling references.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-lambdas-ranges-and-modern-c-features-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-lambdas-ranges-and-modern-c-features-C4** — C++20 ranges provide composable views and algorithms; many views are lazy and refer to an underlying range rather than owning its elements.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-lambdas-ranges-and-modern-c-features-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-lambdas-ranges-and-modern-c-features-C5** — Range pipelines are useful for expressing transformations, but debugging and repeated traversal require understanding when work is evaluated and whether the range is single-pass or multipass.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-lambdas-ranges-and-modern-c-features-S3, cpp-lambdas-ranges-and-modern-c-features-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-lambdas-ranges-and-modern-c-features-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-lambdas-ranges-and-modern-c-features-S2 — C++ working draft — [expr.prim.lambda] Lambda expressions** — [expr.prim.lambda] Lambda expressions, closure types and captures.
  - URL: https://eel.is/c++draft/expr.prim.lambda
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-lambdas-ranges-and-modern-c-features-S3 — C++ working draft — [ranges] Ranges library** — [ranges] Range access, range requirements and views.
  - URL: https://eel.is/c++draft/ranges
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Exceptions, error handling and resource safety
**Topic:** `exceptions-error-handling-and-resource-safety`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-exceptions-error-handling-and-resource-safety-C1** — An exception transfers control from a throw expression to a matching handler after stack unwinding destroys fully constructed automatic objects whose scopes are exited.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-exceptions-error-handling-and-resource-safety-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-exceptions-error-handling-and-resource-safety-C2** — Catch by reference when handling polymorphic exception types; catching by value can slice.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-exceptions-error-handling-and-resource-safety-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-exceptions-error-handling-and-resource-safety-C3** — Destructors should not allow exceptions to escape, especially while another exception is active.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-exceptions-error-handling-and-resource-safety-S2, cpp-exceptions-error-handling-and-resource-safety-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-exceptions-error-handling-and-resource-safety-C4** — The strong exception guarantee means an operation either succeeds or has no observable effect; the basic guarantee leaves the object valid but possibly changed; the no-throw guarantee promises not to throw.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-exceptions-error-handling-and-resource-safety-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-exceptions-error-handling-and-resource-safety-C5** — `noexcept` is a contract with consequences: if an exception escapes a non-throwing function, the program calls `std::terminate`.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-exceptions-error-handling-and-resource-safety-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-exceptions-error-handling-and-resource-safety-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-exceptions-error-handling-and-resource-safety-S2 — C++ working draft — [except] Exception handling** — [except] Throwing, stack unwinding, handling and exception specifications.
  - URL: https://eel.is/c++draft/except
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-exceptions-error-handling-and-resource-safety-S3 — C++ working draft — [class.dtor] Destructors** — [class.dtor] Destructor-based resource cleanup; RAII is a design idiom, not a separate language clause.
  - URL: https://eel.is/c++draft/class.dtor
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Concurrency and memory model
**Topic:** `concurrency-and-memory-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-concurrency-and-memory-model-C1** — The C++ memory model defines how evaluations in different threads interact.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-concurrency-and-memory-model-S3, cpp-concurrency-and-memory-model-S4
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-concurrency-and-memory-model-C2** — Two potentially concurrent conflicting actions, at least one non-atomic, without a happens-before relationship form a data race; a data race yields undefined behavior.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-concurrency-and-memory-model-S2, cpp-concurrency-and-memory-model-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-concurrency-and-memory-model-C3** — `std::mutex` protects compound invariants by ensuring only one thread executes a critical section at a time.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-concurrency-and-memory-model-S4, cpp-concurrency-and-memory-model-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-concurrency-and-memory-model-C4** — Atomics provide indivisible operations on a single atomic object and support memory-order constraints, but an atomic counter does not automatically make a multi-variable invariant safe.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-concurrency-and-memory-model-S3, cpp-concurrency-and-memory-model-S4
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-concurrency-and-memory-model-C5** — Release/acquire operations can publish data when the acquire observes the release sequence under the specified rules.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-concurrency-and-memory-model-S2, cpp-concurrency-and-memory-model-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-concurrency-and-memory-model-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-concurrency-and-memory-model-S2 — C++ working draft — [intro.multithread] Multi-threaded executions and data races** — [intro.multithread] Data races and forward progress.
  - URL: https://eel.is/c++draft/intro.multithread
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-concurrency-and-memory-model-S3 — C++ working draft — [atomics] Atomic operations** — [atomics] Atomic operations, memory order and lock-free properties.
  - URL: https://eel.is/c++draft/atomics
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-concurrency-and-memory-model-S4 — C++ working draft — [thread] Thread support library** — [thread] Thread and synchronization library requirements.
  - URL: https://eel.is/c++draft/thread
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C++ — Undefined behavior, optimization and tooling
**Topic:** `undefined-behavior-optimization-and-tooling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.

### Claim-to-source findings
- **cpp-undefined-behavior-optimization-and-tooling-C1** — Undefined behavior (UB) means the C++ standard imposes no requirements for that execution.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-undefined-behavior-optimization-and-tooling-S3, cpp-undefined-behavior-optimization-and-tooling-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-undefined-behavior-optimization-and-tooling-C2** — Examples include signed integer overflow, out-of-bounds access, dereferencing invalid pointers, accessing objects outside their lifetime and data races.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-undefined-behavior-optimization-and-tooling-S4, cpp-undefined-behavior-optimization-and-tooling-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-undefined-behavior-optimization-and-tooling-C3** — UB is not the same as an implementation-defined choice, where the implementation documents its choice, or unspecified behavior, where the standard permits one of several outcomes without requiring documentation.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-undefined-behavior-optimization-and-tooling-S2, cpp-undefined-behavior-optimization-and-tooling-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-undefined-behavior-optimization-and-tooling-C4** — Compilers optimize under the assumption that a well-defined program does not execute UB; therefore, a bug may change behavior at different optimization levels or disappear under a debugger.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-undefined-behavior-optimization-and-tooling-S2, cpp-undefined-behavior-optimization-and-tooling-S3
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.
- **cpp-undefined-behavior-optimization-and-tooling-C5** — Sanitizers can detect selected classes of errors in executed paths: AddressSanitizer targets memory errors, UndefinedBehaviorSanitizer instruments selected UB cases, and ThreadSanitizer detects many data races.
  - Disposition: `PARTIAL_SUPPORT_CXX20_EDITION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: cpp-undefined-behavior-optimization-and-tooling-S2
  - Note: Keep C++20 edition distinction explicit; eel.is is a living working draft, and N4860 is a draft text, not the published ISO edition.

### Exact topic source sections
- **cpp-undefined-behavior-optimization-and-tooling-S1 — WG21 N4860 — Draft International Standard, Programming Languages — C++** — public 2020 C++ draft text for clause-level research; it is not a substitute for the published ISO edition
  - URL: https://isocpp.org/files/papers/N4860.pdf
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-undefined-behavior-optimization-and-tooling-S2 — GCC — Instrumentation Options** — GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee; GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee; GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee; GCC sanitizer instrumentation options; tool behavior, not a C++ language guarantee.
  - URL: https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html
  - Record section: Source map (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-undefined-behavior-optimization-and-tooling-S3 — C++ working draft — Annex F [ub] Core undefined behavior** — Annex F [ub] is informative; it indexes core undefined behavior explicitly called out in normative clauses.
  - URL: https://eel.is/c++draft/ub
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **cpp-undefined-behavior-optimization-and-tooling-S4 — C++ working draft — [basic.life] Lifetime** — [basic.life] Lifetime rules; the actual normative rule is in the main clauses, not Annex F.
  - URL: https://eel.is/c++draft/basic.life
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Compilation, project model and .NET runtime
**Topic:** `compilation-project-model-and-net-runtime`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-compilation-project-model-and-net-runtime-C1** — A C# project is more than a source file: the SDK evaluates project properties and items, Roslyn compiles source into assemblies containing IL and metadata, and a compatible .NET runtime executes the program.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-compilation-project-model-and-net-runtime-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-compilation-project-model-and-net-runtime-C2** — The SDK version, target framework (TFM), language version and runtime are related but distinct inputs.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-compilation-project-model-and-net-runtime-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-compilation-project-model-and-net-runtime-C3** — A build that succeeds on one workstation may rely on an implicit SDK selection, package cache or environment variable that is absent in CI.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-compilation-project-model-and-net-runtime-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-compilation-project-model-and-net-runtime-C4** — Those values describe the process that actually started; they do not prove which SDK compiled the assembly.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-compilation-project-model-and-net-runtime-S1, csharp-compilation-project-model-and-net-runtime-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **csharp-compilation-project-model-and-net-runtime-C5** — Capture `dotnet --info`, the TFM, `LangVersion`, restore inputs and publish command separately.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-compilation-project-model-and-net-runtime-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-compilation-project-model-and-net-runtime-S1 — General structure of a C# program** — General structure of a C# program; top-level statements and application entry point
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **csharp-compilation-project-model-and-net-runtime-S2 — C# compiler options for language feature rules** — LangVersion and language-feature compiler options
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Types, variables, conversions and operators
**Topic:** `types-variables-conversions-and-operators`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-types-variables-conversions-and-operators-C1** — Value-type assignment copies the value; reference-type assignment copies a reference, so two variables can refer to the same object.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-types-variables-conversions-and-operators-S1, csharp-types-variables-conversions-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-types-variables-conversions-and-operators-C2** — Numeric conversions may be implicit or explicit, and checked contexts can detect integral overflow where the selected operation is checked.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-types-variables-conversions-and-operators-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-types-variables-conversions-and-operators-C3** — `decimal` is generally appropriate for decimal financial quantities, while `double` is suited to binary floating-point calculations; neither choice removes the need to define rounding rules.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-types-variables-conversions-and-operators-S1, csharp-types-variables-conversions-and-operators-S2, csharp-types-variables-conversions-and-operators-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **csharp-types-variables-conversions-and-operators-C4** — The example keeps the monetary calculation in `decimal`, then makes a narrowing conversion explicit.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-types-variables-conversions-and-operators-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-types-variables-conversions-and-operators-C5** — The checked conversion throws if the value is outside the target integral range or cannot be represented as an integral value under the conversion rules.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-types-variables-conversions-and-operators-S3, csharp-types-variables-conversions-and-operators-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-types-variables-conversions-and-operators-S1 — The C# type system** — Value types and reference types; type categories and assignment semantics
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-types-variables-conversions-and-operators-S2 — Built-in types** — Built-in value types and reference types
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-types-variables-conversions-and-operators-S3 — C# operators and expressions** — Arithmetic, comparison, Boolean, equality and conversion-related operators
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Control flow, methods and parameters
**Topic:** `control-flow-methods-and-parameters`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-control-flow-methods-and-parameters-C1** — Control flow selects and repeats statements; methods create named units with parameter and return contracts.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-control-flow-methods-and-parameters-S2, csharp-control-flow-methods-and-parameters-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-control-flow-methods-and-parameters-C2** — `ref`, `out` and `in` change how a parameter aliases the caller's storage and impose additional call-site and definite-assignment rules.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-control-flow-methods-and-parameters-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-control-flow-methods-and-parameters-C3** — The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-control-flow-methods-and-parameters-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-control-flow-methods-and-parameters-C4** — The method assigns the out parameter on every return path, satisfying definite assignment.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-control-flow-methods-and-parameters-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-control-flow-methods-and-parameters-S1 — Methods (C# Programming Guide)** — Method declarations, invocation, parameters and return values
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-control-flow-methods-and-parameters-S2 — Selection statements** — if, if-else and switch statements
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-control-flow-methods-and-parameters-S3 — Iteration statements** — for, foreach, do and while statements
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Classes, structs, records and interfaces
**Topic:** `classes-structs-records-and-interfaces`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-classes-structs-records-and-interfaces-C1** — A record adds compiler-generated data-oriented behavior such as value equality and `with` support, but `record class` remains a reference type and `record struct` remains a value type.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-classes-structs-records-and-interfaces-S3, csharp-classes-structs-records-and-interfaces-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-classes-structs-records-and-interfaces-C2** — The interface exposes a small capability; the record class models an entity-like reference with value-based generated equality; the readonly record struct models a small value.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-classes-structs-records-and-interfaces-S3, csharp-classes-structs-records-and-interfaces-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-classes-structs-records-and-interfaces-C3** — The example intentionally distinguishes reference/value behavior rather than asserting performance.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-classes-structs-records-and-interfaces-S2, csharp-classes-structs-records-and-interfaces-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-classes-structs-records-and-interfaces-S1 — C# classes** — Class declarations, constructors, members and object initializers
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **csharp-classes-structs-records-and-interfaces-S2 — C# structs** — Structs as value types; copying and readonly structs
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/structs
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-classes-structs-records-and-interfaces-S3 — C# record types** — Record class, record struct, value equality and with expressions
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-classes-structs-records-and-interfaces-S4 — Interfaces** — Interface contracts and implementation
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Inheritance, polymorphism and pattern matching
**Topic:** `inheritance-polymorphism-and-pattern-matching`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-inheritance-polymorphism-and-pattern-matching-C1** — Inheritance expresses an is-a relationship and allows derived types to specialize a base contract.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-inheritance-polymorphism-and-pattern-matching-S1, csharp-inheritance-polymorphism-and-pattern-matching-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-inheritance-polymorphism-and-pattern-matching-C2** — Pattern matching tests a value against type, constant, relational or property shapes and can bind matched values.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-inheritance-polymorphism-and-pattern-matching-S3, csharp-inheritance-polymorphism-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-inheritance-polymorphism-and-pattern-matching-C3** — The switch expression selects a branch from the runtime record type and property shape.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-inheritance-polymorphism-and-pattern-matching-S3, csharp-inheritance-polymorphism-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-inheritance-polymorphism-and-pattern-matching-C4** — The final discard branch makes the failure/unsupported case explicit instead of silently returning a default value.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-inheritance-polymorphism-and-pattern-matching-S1, csharp-inheritance-polymorphism-and-pattern-matching-S2, csharp-inheritance-polymorphism-and-pattern-matching-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **csharp-inheritance-polymorphism-and-pattern-matching-S1 — C# classes** — Base classes, derived classes and virtual members
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **csharp-inheritance-polymorphism-and-pattern-matching-S2 — Interfaces** — Interface implementation and polymorphic contracts
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-inheritance-polymorphism-and-pattern-matching-S3 — Pattern matching** — Type, declaration, property, relational, logical and list patterns
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Generics, collections and LINQ
**Topic:** `generics-collections-and-linq`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-generics-collections-and-linq-C1** — Generics let a type or method operate over a type parameter while preserving compile-time type safety.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-generics-collections-and-linq-S1, csharp-generics-collections-and-linq-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-generics-collections-and-linq-C2** — Collection interfaces describe capabilities such as enumeration, indexing or mutation; the concrete collection determines performance and behavior.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-generics-collections-and-linq-S1, csharp-generics-collections-and-linq-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **csharp-generics-collections-and-linq-C3** — Many `IEnumerable<T>` operators use deferred execution, so source changes and side effects can be observed later when enumeration occurs; materialize deliberately when a stable snapshot is required.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-generics-collections-and-linq-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-generics-collections-and-linq-C4** — `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-generics-collections-and-linq-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-generics-collections-and-linq-S1 — Generic types and methods** — Generic type parameters, constraints, variance and generic methods
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-generics-collections-and-linq-S2 — Language Integrated Query (LINQ)** — Query syntax, method syntax and query execution
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/linq
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Delegates, events and lambda expressions
**Topic:** `delegates-events-and-lambda-expressions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-delegates-events-and-lambda-expressions-C1** — A lambda expression can create an anonymous function that converts to a compatible delegate (or expression tree in supported contexts).
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-delegates-events-and-lambda-expressions-S3, csharp-delegates-events-and-lambda-expressions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-delegates-events-and-lambda-expressions-C2** — Events provide a publisher-controlled subscription mechanism built on delegates: consumers can subscribe and unsubscribe, while only the declaring type can raise a field-like event.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-delegates-events-and-lambda-expressions-S1, csharp-delegates-events-and-lambda-expressions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-delegates-events-and-lambda-expressions-C3** — Subscriptions create references and can keep subscribers alive if they are not removed.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-delegates-events-and-lambda-expressions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-delegates-events-and-lambda-expressions-C4** — The lambda is stored as a compatible event handler, then explicitly removed after use.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-delegates-events-and-lambda-expressions-S2, csharp-delegates-events-and-lambda-expressions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-delegates-events-and-lambda-expressions-C5** — The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-delegates-events-and-lambda-expressions-S2, csharp-delegates-events-and-lambda-expressions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-delegates-events-and-lambda-expressions-S1 — Delegates (C# Programming Guide)** — Delegate types, compatible method signatures and invocation
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-delegates-events-and-lambda-expressions-S2 — Introduction to events** — Event publishers, subscribers and event invocation
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/events-overview
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-delegates-events-and-lambda-expressions-S3 — Lambda expressions and anonymous functions** — Expression lambdas, statement lambdas and conversions
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Exceptions, resource disposal and using
**Topic:** `exceptions-resource-disposal-and-using`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-exceptions-resource-disposal-and-using-C1** — Exceptions represent exceptional control flow; handlers should recover only when the current layer can take a meaningful action.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-exceptions-resource-disposal-and-using-S1, csharp-exceptions-resource-disposal-and-using-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-exceptions-resource-disposal-and-using-C2** — `using` translates resource lifetime into a disposal scope and calls `Dispose` when control leaves it, including when an exception is thrown.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-exceptions-resource-disposal-and-using-S1, csharp-exceptions-resource-disposal-and-using-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-exceptions-resource-disposal-and-using-C3** — Garbage collection reclaims managed memory but does not provide timely release of file handles, sockets or other external resources.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-exceptions-resource-disposal-and-using-S1, csharp-exceptions-resource-disposal-and-using-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **csharp-exceptions-resource-disposal-and-using-C4** — The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-exceptions-resource-disposal-and-using-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-exceptions-resource-disposal-and-using-C5** — `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-exceptions-resource-disposal-and-using-S1, csharp-exceptions-resource-disposal-and-using-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **csharp-exceptions-resource-disposal-and-using-S1 — Exception-handling statements** — throw, try-catch, try-finally and exception filters
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-exceptions-resource-disposal-and-using-S2 — using statement** — using statement and deterministic IDisposable cleanup
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Tasks, async/await and concurrency
**Topic:** `tasks-async-await-and-concurrency`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-tasks-async-await-and-concurrency-C1** — An async method is compiled into a state machine that coordinates an operation represented by Task/Task<T> or another awaitable.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-tasks-async-await-and-concurrency-S1, csharp-tasks-async-await-and-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-tasks-async-await-and-concurrency-C2** — `await` yields control while an incomplete awaitable progresses; it does not imply that the operation runs on a dedicated thread.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-tasks-async-await-and-concurrency-S1, csharp-tasks-async-await-and-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-tasks-async-await-and-concurrency-C3** — I/O-bound work should use asynchronous APIs; CPU-bound work may need explicit scheduling or parallelism.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-tasks-async-await-and-concurrency-S2, csharp-tasks-async-await-and-concurrency-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-tasks-async-await-and-concurrency-C4** — Cancellation is cooperative and only works when the operation observes and propagates the token.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-tasks-async-await-and-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-tasks-async-await-and-concurrency-C5** — The delay is asynchronous; no claim is made that it uses a dedicated worker thread.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-tasks-async-await-and-concurrency-S2, csharp-tasks-async-await-and-concurrency-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-tasks-async-await-and-concurrency-S1 — Asynchronous programming with async and await** — Task-based asynchronous pattern; asynchronous method flow and await
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-tasks-async-await-and-concurrency-S2 — Task asynchronous programming model** — TAP model, responsiveness, task completion and cancellation concepts
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Nullable reference types and type system
**Topic:** `nullable-reference-types-and-type-system`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-nullable-reference-types-and-type-system-C1** — Nullable reference types add compile-time annotations and flow analysis to express whether a reference is expected to be null.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-nullable-reference-types-and-type-system-S1, csharp-nullable-reference-types-and-type-system-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-nullable-reference-types-and-type-system-C2** — `string` and `string?` communicate different contracts when nullable analysis is enabled, but they are not distinct runtime CLR types.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-nullable-reference-types-and-type-system-S1, csharp-nullable-reference-types-and-type-system-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-nullable-reference-types-and-type-system-C3** — The compiler reports possible null dereferences and contract mismatches; external data, reflection, oblivious assemblies and suppressed warnings can still produce null at runtime.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-nullable-reference-types-and-type-system-S1, csharp-nullable-reference-types-and-type-system-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-nullable-reference-types-and-type-system-C4** — The function makes its null policy explicit instead of using the null-forgiving operator to silence analysis.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-nullable-reference-types-and-type-system-S1, csharp-nullable-reference-types-and-type-system-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-nullable-reference-types-and-type-system-S1 — Nullable reference types** — Nullable annotations, null-state analysis and compiler diagnostics
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-nullable-reference-types-and-type-system-S2 — C# compiler options for language feature rules** — Nullable compiler option and warning context
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Garbage collection, spans and memory
**Topic:** `garbage-collection-spans-and-memory`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-garbage-collection-spans-and-memory-C1** — The .NET garbage collector reclaims managed objects that are no longer reachable from roots; collection timing is runtime-controlled and should not be used as a resource-release schedule.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-garbage-collection-spans-and-memory-S1, csharp-garbage-collection-spans-and-memory-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-garbage-collection-spans-and-memory-C2** — `Span<T>` and `ReadOnlySpan<T>` represent contiguous memory regions without copying the underlying data, and span types have ref-safety restrictions so a view cannot outlive the memory it references.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-garbage-collection-spans-and-memory-S2, csharp-garbage-collection-spans-and-memory-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-garbage-collection-spans-and-memory-C3** — `Memory<T>` can represent memory across asynchronous boundaries where a span cannot be stored in a normal heap object.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-garbage-collection-spans-and-memory-S2, csharp-garbage-collection-spans-and-memory-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-garbage-collection-spans-and-memory-C4** — Updating an element changes the underlying storage; no new array is created by the span assignment itself.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-garbage-collection-spans-and-memory-S1, csharp-garbage-collection-spans-and-memory-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **csharp-garbage-collection-spans-and-memory-S1 — Fundamentals of garbage collection** — Managed heap, roots, generations, collection triggers and unmanaged resources
  - URL: https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PARTIAL_BODY_READ_ACCESS_WARNING`
- **csharp-garbage-collection-spans-and-memory-S2 — Memory-related and span types** — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views
  - URL: https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## C# — Reflection, attributes and performance
**Topic:** `reflection-attributes-and-performance`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.

### Claim-to-source findings
- **csharp-reflection-attributes-and-performance-C1** — Reflection reads that metadata and can inspect types or invoke members dynamically, but it introduces runtime coupling and may be constrained by trimming, ahead-of-time compilation or security policy.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-reflection-attributes-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-reflection-attributes-and-performance-C2** — Performance work must begin with a measured workload and a reproducible benchmark; reflection, allocation counts and GC behavior should be measured rather than guessed.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-reflection-attributes-and-performance-S3, csharp-reflection-attributes-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-reflection-attributes-and-performance-C3** — The custom attribute stores declarative metadata on a type; reflection reads the attribute instance at runtime.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: csharp-reflection-attributes-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **csharp-reflection-attributes-and-performance-C4** — The example assumes a console project with the standard LINQ namespace available through implicit usings or an explicit `using System.Linq;`.
  - Disposition: `OFFICIAL_SOURCE_PARTIAL_ACCESS_WARNING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: csharp-reflection-attributes-and-performance-S1, csharp-reflection-attributes-and-performance-S2, csharp-reflection-attributes-and-performance-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **csharp-reflection-attributes-and-performance-S1 — Attributes and reflection** — Custom attributes, metadata and reflection APIs
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PARTIAL_BODY_READ_ACCESS_WARNING`
- **csharp-reflection-attributes-and-performance-S2 — C# compiler options for language feature rules** — Language version and compiler feature configuration
  - URL: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **csharp-reflection-attributes-and-performance-S3 — Fundamentals of garbage collection** — Allocation behavior and GC performance context
  - URL: https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PARTIAL_BODY_READ_ACCESS_WARNING`

## TypeScript — TypeScript setup, compiler and project configuration
**Topic:** `typescript-setup-compiler-and-project-configuration`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-typescript-setup-compiler-and-project-configuration-C1** — The compiler configuration defines the source set, language target, module model, strictness, library declarations and output behavior.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-typescript-setup-compiler-and-project-configuration-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-typescript-setup-compiler-and-project-configuration-C2** — `tsc file.ts` and `tsc -p` do not use project configuration in the same way; verify the exact invocation used by CI.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-typescript-setup-compiler-and-project-configuration-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-typescript-setup-compiler-and-project-configuration-C3** — The target controls emitted syntax, module settings define the module contract, strict enables a family of stronger checks, and noEmitOnError prevents output when diagnostics exist.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-typescript-setup-compiler-and-project-configuration-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-typescript-setup-compiler-and-project-configuration-C4** — Compiler defaults change across versions; pin TypeScript and runtime versions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-typescript-setup-compiler-and-project-configuration-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-typescript-setup-compiler-and-project-configuration-C5** — `skipLibCheck` trades checking dependency declarations for speed and should be a conscious decision.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-typescript-setup-compiler-and-project-configuration-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **typescript-typescript-setup-compiler-and-project-configuration-S1 — TSConfig Reference** — Compiler options; strict; target; module; moduleResolution; lib; include; exclude; project invocation
  - URL: https://www.typescriptlang.org/tsconfig/
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## TypeScript — Everyday types and type inference
**Topic:** `everyday-types-and-type-inference`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-everyday-types-and-type-inference-C1** — Annotate public boundaries where intent is not obvious; otherwise let the compiler infer local values.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-everyday-types-and-type-inference-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **typescript-everyday-types-and-type-inference-C2** — `unknown` is the safe top type for untrusted values; unlike `any`, it requires narrowing before use.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-everyday-types-and-type-inference-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-everyday-types-and-type-inference-C3** — Inference derives `label` as the literal string type, `count` as number, and `maybe` as unknown.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-everyday-types-and-type-inference-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-everyday-types-and-type-inference-C4** — The property access is safe only after object, null, property-existence and boolean checks.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-everyday-types-and-type-inference-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **typescript-everyday-types-and-type-inference-C5** — `@ts-expect-error` makes the intentional compile-time failure part of the example.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-everyday-types-and-type-inference-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **typescript-everyday-types-and-type-inference-S1 — Everyday Types** — The primitives; arrays; any; type annotations; inference; unknown; type assertions
  - URL: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — Functions, object types and arrays
**Topic:** `functions-object-types-and-arrays`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-functions-object-types-and-arrays-C1** — Function types describe parameter and return contracts; optional and default parameters affect call shape, while rest parameters collect variable-length inputs.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-functions-object-types-and-arrays-S1, typescript-functions-object-types-and-arrays-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-functions-object-types-and-arrays-C2** — Readonly properties and readonly arrays restrict writes through a particular reference but do not freeze runtime objects.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-functions-object-types-and-arrays-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-functions-object-types-and-arrays-C3** — The alias gives a reusable object contract; the optional property may be absent, and the callback type makes the return type explicit.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-functions-object-types-and-arrays-S2, typescript-functions-object-types-and-arrays-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-functions-object-types-and-arrays-C4** — The default parameter supplies a value when the argument is omitted or undefined.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-functions-object-types-and-arrays-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-functions-object-types-and-arrays-C5** — Readonly prevents this reference from calling mutating array methods at compile time.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-functions-object-types-and-arrays-S1, typescript-functions-object-types-and-arrays-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-functions-object-types-and-arrays-S1 — More on Functions** — Function type expressions; optional parameters; rest parameters; parameter destructuring; void; callbacks
  - URL: https://www.typescriptlang.org/docs/handbook/2/functions.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-functions-object-types-and-arrays-S2 — Object Types** — Property modifiers; optional properties; readonly properties; excess property checks; index signatures
  - URL: https://www.typescriptlang.org/docs/handbook/2/objects.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — Unions, intersections and narrowing
**Topic:** `unions-intersections-and-narrowing`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-unions-intersections-and-narrowing-C1** — Union types express alternatives; code must narrow before using members that are not common to every alternative.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-unions-intersections-and-narrowing-S2, typescript-unions-intersections-and-narrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-unions-intersections-and-narrowing-C2** — Discriminated unions use a shared literal property to make control flow exhaustive.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-unions-intersections-and-narrowing-S1, typescript-unions-intersections-and-narrowing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-unions-intersections-and-narrowing-C3** — Intersections combine requirements, but conflicting property types can produce unusable types.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-unions-intersections-and-narrowing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-unions-intersections-and-narrowing-C4** — If a new variant is added and not handled, assignment to never fails compilation, providing an exhaustiveness check.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-unions-intersections-and-narrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-unions-intersections-and-narrowing-C5** — Narrowing is control-flow-sensitive and can be invalidated by mutation or aliasing in complex code.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-unions-intersections-and-narrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-unions-intersections-and-narrowing-S1 — Narrowing** — typeof guards; truthiness; equality; in operator; discriminated unions; never and exhaustiveness
  - URL: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-unions-intersections-and-narrowing-S2 — Unions and Intersections** — Union types and intersection types
  - URL: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## TypeScript — Interfaces, type aliases and structural typing
**Topic:** `interfaces-type-aliases-and-structural-typing`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-interfaces-type-aliases-and-structural-typing-C1** — TypeScript generally checks compatibility structurally: a value is assignable when it has the required shape, subject to special rules such as excess-property checks for fresh object literals.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-interfaces-type-aliases-and-structural-typing-S1, typescript-interfaces-type-aliases-and-structural-typing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-interfaces-type-aliases-and-structural-typing-C2** — Interfaces can be reopened through declaration merging; type aliases can name unions, primitives, tuples and mapped types.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-interfaces-type-aliases-and-structural-typing-S1, typescript-interfaces-type-aliases-and-structural-typing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-interfaces-type-aliases-and-structural-typing-C3** — The variable has at least the members required by Audited, so the assignment is structurally compatible despite its additional property.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-interfaces-type-aliases-and-structural-typing-S1, typescript-interfaces-type-aliases-and-structural-typing-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **typescript-interfaces-type-aliases-and-structural-typing-C4** — The generic alias expresses a discriminated success/failure union that can be specialized for a payload type.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-interfaces-type-aliases-and-structural-typing-S2, typescript-interfaces-type-aliases-and-structural-typing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-interfaces-type-aliases-and-structural-typing-C5** — Excess-property checks are contextual checks, not exact-object or security guarantees.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-interfaces-type-aliases-and-structural-typing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-interfaces-type-aliases-and-structural-typing-S1 — Object Types** — Type aliases; interfaces; extending; intersection types; excess property checks
  - URL: https://www.typescriptlang.org/docs/handbook/2/objects.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-interfaces-type-aliases-and-structural-typing-S2 — Type Compatibility** — Structural typing; compatibility; function parameter and return compatibility
  - URL: https://www.typescriptlang.org/docs/handbook/type-compatibility.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — Generics and reusable type-safe APIs
**Topic:** `generics-and-reusable-type-safe-apis`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-generics-and-reusable-type-safe-apis-C1** — Generics preserve relationships between input and output types instead of erasing them to any.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-generics-and-reusable-type-safe-apis-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-generics-and-reusable-type-safe-apis-C2** — Constraints state the minimum capabilities required; defaults and inference improve ergonomics.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-generics-and-reusable-type-safe-apis-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-generics-and-reusable-type-safe-apis-C3** — A generic should model a real relationship, not add parameters that callers cannot meaningfully determine.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-generics-and-reusable-type-safe-apis-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-generics-and-reusable-type-safe-apis-C4** — K is constrained to keys of T, and indexed access T[K] ties the return type to the chosen key.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-generics-and-reusable-type-safe-apis-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-generics-and-reusable-type-safe-apis-C5** — Inference can choose wider types than intended; readonly inputs avoid accidental mutation in the implementation but do not guarantee deep immutability.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-generics-and-reusable-type-safe-apis-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-generics-and-reusable-type-safe-apis-S1 — Generics** — Generic functions; inference; constraints; keyof; generic parameter defaults
  - URL: https://www.typescriptlang.org/docs/handbook/2/generics.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — Classes, access modifiers and abstract classes
**Topic:** `classes-access-modifiers-and-abstract-classes`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-classes-access-modifiers-and-abstract-classes-C1** — Classes provide runtime constructors and prototype-based instance behavior.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-classes-access-modifiers-and-abstract-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-classes-access-modifiers-and-abstract-classes-C2** — TypeScript adds static access modifiers, parameter properties, abstract members and implements checks.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-classes-access-modifiers-and-abstract-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-classes-access-modifiers-and-abstract-classes-C3** — `private` and `protected` are normally compile-time restrictions; ECMAScript `#private` fields enforce runtime privacy.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-classes-access-modifiers-and-abstract-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-classes-access-modifiers-and-abstract-classes-C4** — The abstract class cannot be instantiated directly and requires subclasses to implement keyOf.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-classes-access-modifiers-and-abstract-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-classes-access-modifiers-and-abstract-classes-C5** — The private map is inaccessible through ordinary TypeScript-checked code outside the class.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-classes-access-modifiers-and-abstract-classes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-classes-access-modifiers-and-abstract-classes-S1 — Classes** — Class members; readonly; constructors; visibility; static members; abstract classes; implements; ECMAScript private fields
  - URL: https://www.typescriptlang.org/docs/handbook/2/classes.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## TypeScript — Modules, declaration files and module resolution
**Topic:** `modules-declaration-files-and-module-resolution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-modules-declaration-files-and-module-resolution-C1** — An import/export makes a file a module under TypeScript module detection rules.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-modules-declaration-files-and-module-resolution-S1, typescript-modules-declaration-files-and-module-resolution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-modules-declaration-files-and-module-resolution-C2** — Module resolution maps specifiers to source files or declarations according to settings such as moduleResolution, package exports and file extensions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-modules-declaration-files-and-module-resolution-S1, typescript-modules-declaration-files-and-module-resolution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-modules-declaration-files-and-module-resolution-C3** — Declaration files describe types for JavaScript modules; they do not implement runtime code.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-modules-declaration-files-and-module-resolution-S2, typescript-modules-declaration-files-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-modules-declaration-files-and-module-resolution-C4** — The import specifier is resolved by the configured TypeScript module resolver and must remain valid for the target runtime after emission.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-modules-declaration-files-and-module-resolution-S2, typescript-modules-declaration-files-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-modules-declaration-files-and-module-resolution-C5** — The declaration of multiply is inferred from its implementation and exported to consumers.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-modules-declaration-files-and-module-resolution-S2, typescript-modules-declaration-files-and-module-resolution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-modules-declaration-files-and-module-resolution-S1 — Modules** — Module detection; imports and exports; module resolution; package exports and conditions
  - URL: https://www.typescriptlang.org/docs/handbook/2/modules.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-modules-declaration-files-and-module-resolution-S2 — Declaration Files** — Declaration files; ambient modules; publishing declarations
  - URL: https://www.typescriptlang.org/docs/handbook/2/type-declarations.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## TypeScript — Conditional, mapped and template literal types
**Topic:** `conditional-mapped-and-template-literal-types`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-conditional-mapped-and-template-literal-types-C1** — Conditional types select a type based on assignability; mapped types transform each property in a key union; template literal types construct string-literal patterns.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-conditional-mapped-and-template-literal-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-conditional-mapped-and-template-literal-types-C2** — These features enable expressive APIs but can become expensive or difficult to understand when deeply nested or distributive over large unions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-conditional-mapped-and-template-literal-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-conditional-mapped-and-template-literal-types-C3** — The conditional type infers the array element type; the mapped type iterates over keys and makes each property optional; the template literal combines a prefix with a capitalized string literal.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-conditional-mapped-and-template-literal-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-conditional-mapped-and-template-literal-types-C4** — Conditional types distribute over unions when the checked type parameter is naked on the left of extends.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-conditional-mapped-and-template-literal-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-conditional-mapped-and-template-literal-types-C5** — Recursive and cross-product template types can increase compiler work substantially.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-conditional-mapped-and-template-literal-types-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-conditional-mapped-and-template-literal-types-S1 — Creating Types from Types** — Conditional types; infer; distributive conditional types; mapped types; template literal types; key remapping
  - URL: https://www.typescriptlang.org/docs/handbook/2/types-from-types.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — Utility types and type-level programming
**Topic:** `utility-types-and-type-level-programming`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-utility-types-and-type-level-programming-C1** — Built-in utility types transform existing types: Partial and Required adjust optionality, Pick and Omit select keys, Record builds keyed maps, and ReturnType/Parameters inspect function signatures.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-utility-types-and-type-level-programming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-utility-types-and-type-level-programming-C2** — They are compile-time operators; they do not clone, validate or transform runtime objects.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: typescript-utility-types-and-type-level-programming-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **typescript-utility-types-and-type-level-programming-C3** — Pick selects the editable subset, Partial makes its selected properties optional, Omit removes a key from the public view, and Record requires both named boolean flags.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-utility-types-and-type-level-programming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-utility-types-and-type-level-programming-C4** — Partial is shallow and may be too permissive for patch APIs; distinguish omitted properties from explicit undefined/null.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-utility-types-and-type-level-programming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-utility-types-and-type-level-programming-C5** — Deep utility types can have surprising interactions with unions and index signatures.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-utility-types-and-type-level-programming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-utility-types-and-type-level-programming-S1 — Utility Types** — Partial; Required; Pick; Omit; Record; ReturnType; Parameters; utility type contracts
  - URL: https://www.typescriptlang.org/docs/handbook/utility-types.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## TypeScript — JavaScript interoperability and runtime validation
**Topic:** `javascript-interoperability-and-runtime-validation`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-javascript-interoperability-and-runtime-validation-C1** — TypeScript declarations describe expected values but are erased from emitted JavaScript.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-javascript-interoperability-and-runtime-validation-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-javascript-interoperability-and-runtime-validation-C2** — Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-javascript-interoperability-and-runtime-validation-S3, typescript-javascript-interoperability-and-runtime-validation-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-javascript-interoperability-and-runtime-validation-C3** — Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-javascript-interoperability-and-runtime-validation-S3, typescript-javascript-interoperability-and-runtime-validation-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-javascript-interoperability-and-runtime-validation-C4** — The only assertion is to a dictionary of unknown values after confirming a non-null object.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-javascript-interoperability-and-runtime-validation-S1, typescript-javascript-interoperability-and-runtime-validation-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-javascript-interoperability-and-runtime-validation-C5** — Every required property is then checked at runtime and a fresh Profile object is constructed, preventing unvalidated extra fields from silently becoming trusted domain state.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-javascript-interoperability-and-runtime-validation-S3, typescript-javascript-interoperability-and-runtime-validation-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-javascript-interoperability-and-runtime-validation-S1 — Everyday Types** — unknown; any; type assertions; type guards and static-only type semantics
  - URL: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-javascript-interoperability-and-runtime-validation-S2 — Narrowing** — Runtime typeof, in, equality and user-defined type guards
  - URL: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **typescript-javascript-interoperability-and-runtime-validation-S3 — JSON.parse** — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation
  - URL: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## TypeScript — Compiler options, build and project references
**Topic:** `compiler-options-build-and-project-references`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.

### Claim-to-source findings
- **typescript-compiler-options-build-and-project-references-C1** — Project references split a codebase into dependency-aware TypeScript projects.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-compiler-options-build-and-project-references-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-compiler-options-build-and-project-references-C2** — Referenced projects generally expose declaration outputs to dependents; composite projects enable build-system constraints and incremental metadata.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-compiler-options-build-and-project-references-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-compiler-options-build-and-project-references-C3** — `tsc --build` orchestrates referenced projects and can reuse up-to-date outputs.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-compiler-options-build-and-project-references-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-compiler-options-build-and-project-references-C4** — The root config describes a project graph rather than compiling every source file itself.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-compiler-options-build-and-project-references-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **typescript-compiler-options-build-and-project-references-C5** — The build mode follows references in dependency order and reports which projects need rebuilding.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: typescript-compiler-options-build-and-project-references-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **typescript-compiler-options-build-and-project-references-S1 — Project References** — References; composite; declaration outputs; build mode; incremental build; clean builds
  - URL: https://www.typescriptlang.org/docs/handbook/project-references.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## PHP — PHP runtime, CLI and web execution model
**Topic:** `php-runtime-cli-and-web-execution-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-php-runtime-cli-and-web-execution-model-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-php-runtime-cli-and-web-execution-model-S1, php-php-runtime-cli-and-web-execution-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-php-runtime-cli-and-web-execution-model-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-php-runtime-cli-and-web-execution-model-S2, php-php-runtime-cli-and-web-execution-model-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-php-runtime-cli-and-web-execution-model-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-php-runtime-cli-and-web-execution-model-S1, php-php-runtime-cli-and-web-execution-model-S2, php-php-runtime-cli-and-web-execution-model-S3, php-php-runtime-cli-and-web-execution-model-S4, php-php-runtime-cli-and-web-execution-model-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-php-runtime-cli-and-web-execution-model-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-php-runtime-cli-and-web-execution-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-php-runtime-cli-and-web-execution-model-S1 — PHP Manual — Installation and configuration** — Installation, SAPIs and configuration; Installation, SAPIs and configuration; Installation, SAPIs and configuration; Installation, SAPIs and configuration.
  - URL: https://www.php.net/manual/en/install.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-php-runtime-cli-and-web-execution-model-S2 — PHP Manual — Basic syntax** — PHP source-file syntax and execution entry points; PHP source-file syntax and execution entry points; PHP source-file syntax and execution entry points; PHP source-file syntax and execution entry points.
  - URL: https://www.php.net/manual/en/language.basic-syntax.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-php-runtime-cli-and-web-execution-model-S3 — PHP CLI usage / PHP CLI usage / PHP CLI usage / PHP Manual — Command line usage** — CLI invocation, options and execution context; CLI invocation, options and execution context; CLI invocation, options and execution context; CLI invocation and command-line options.
  - URL: https://www.php.net/manual/en/features.commandline.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **php-php-runtime-cli-and-web-execution-model-S4 — PHP-FPM** — FastCGI Process Manager and pool configuration
  - URL: https://www.php.net/manual/en/install.fpm.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-php-runtime-cli-and-web-execution-model-S5 — Configuration file** — php.ini loading and configuration directives
  - URL: https://www.php.net/manual/en/configuration.file.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Variables, types, operators and expressions
**Topic:** `variables-types-operators-and-expressions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-variables-types-operators-and-expressions-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-variables-types-operators-and-expressions-S3, php-variables-types-operators-and-expressions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-variables-types-operators-and-expressions-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-variables-types-operators-and-expressions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-variables-types-operators-and-expressions-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-variables-types-operators-and-expressions-S3, php-variables-types-operators-and-expressions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-variables-types-operators-and-expressions-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-variables-types-operators-and-expressions-S1, php-variables-types-operators-and-expressions-S2, php-variables-types-operators-and-expressions-S3, php-variables-types-operators-and-expressions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **php-variables-types-operators-and-expressions-S1 — PHP Manual — Variables** — Variable semantics and scope; Variable semantics and scope; Variable semantics and scope; Variable semantics and scope.
  - URL: https://www.php.net/manual/en/language.variables.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-variables-types-operators-and-expressions-S2 — PHP types / PHP types / PHP types / PHP Manual — Types** — PHP type system and runtime values; PHP type system and runtime values; PHP type system and runtime values; PHP type system and type juggling.
  - URL: https://www.php.net/manual/en/language.types.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-variables-types-operators-and-expressions-S3 — Type declarations** — Parameter, return and property type declarations
  - URL: https://www.php.net/manual/en/language.types.declarations.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-variables-types-operators-and-expressions-S4 — Operators / Operators / Operators / PHP Manual — Operators** — Operator semantics and precedence; Operator semantics and precedence; Operator semantics and precedence; Operators, precedence and evaluation.
  - URL: https://www.php.net/manual/en/language.operators.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Control structures and functions
**Topic:** `control-structures-and-functions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-control-structures-and-functions-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-control-structures-and-functions-S1, php-control-structures-and-functions-S2, php-control-structures-and-functions-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-control-structures-and-functions-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-control-structures-and-functions-S1, php-control-structures-and-functions-S2, php-control-structures-and-functions-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-control-structures-and-functions-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-control-structures-and-functions-S1, php-control-structures-and-functions-S2, php-control-structures-and-functions-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-control-structures-and-functions-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-control-structures-and-functions-S1, php-control-structures-and-functions-S2, php-control-structures-and-functions-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **php-control-structures-and-functions-S1 — Control structures / Control structures / Control structures / PHP Manual — Control structures** — Conditionals, loops, match and control transfer; Conditionals, loops, match and control transfer; Conditionals, loops, match and control transfer; Conditionals, loops, include and require.
  - URL: https://www.php.net/manual/en/language.control-structures.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-control-structures-and-functions-S2 — Functions / Functions / Functions / PHP Manual — Functions** — Function declarations, arguments, scope and return values; Function declarations, arguments, scope and return values; Function declarations, arguments, scope and return values; Function declarations, arguments, scope and return values.
  - URL: https://www.php.net/manual/en/language.functions.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-control-structures-and-functions-S3 — Match expression** — Strict matching and expression results
  - URL: https://www.php.net/manual/en/control-structures.match.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Arrays, strings and common library functions
**Topic:** `arrays-strings-and-common-library-functions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-arrays-strings-and-common-library-functions-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-arrays-strings-and-common-library-functions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-arrays-strings-and-common-library-functions-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-arrays-strings-and-common-library-functions-S1, php-arrays-strings-and-common-library-functions-S2, php-arrays-strings-and-common-library-functions-S3, php-arrays-strings-and-common-library-functions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-arrays-strings-and-common-library-functions-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-arrays-strings-and-common-library-functions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-arrays-strings-and-common-library-functions-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-arrays-strings-and-common-library-functions-S1, php-arrays-strings-and-common-library-functions-S2, php-arrays-strings-and-common-library-functions-S3, php-arrays-strings-and-common-library-functions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-arrays-strings-and-common-library-functions-C5** — Using strlen or substr as character-count operations for arbitrary UTF-8 text.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-arrays-strings-and-common-library-functions-S1, php-arrays-strings-and-common-library-functions-S2, php-arrays-strings-and-common-library-functions-S3, php-arrays-strings-and-common-library-functions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **php-arrays-strings-and-common-library-functions-S1 — Arrays / Arrays / Arrays / PHP Manual — Arrays** — Ordered maps, keys and array semantics; Ordered maps, keys and array semantics; Ordered maps, keys and array semantics; Array type, keys, iteration and operations.
  - URL: https://www.php.net/manual/en/language.types.array.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **php-arrays-strings-and-common-library-functions-S2 — Array functions** — Transformation, filtering and reduction APIs
  - URL: https://www.php.net/manual/en/ref.array.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-arrays-strings-and-common-library-functions-S3 — Strings / Strings / Strings / PHP Manual — Strings** — String representation and byte semantics; String representation and byte semantics; String representation and byte semantics; String representation, interpolation and operations.
  - URL: https://www.php.net/manual/en/language.types.string.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-arrays-strings-and-common-library-functions-S4 — Multibyte strings** — Multibyte-aware string processing
  - URL: https://www.php.net/manual/en/book.mbstring.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Classes, objects, traits and interfaces
**Topic:** `classes-objects-traits-and-interfaces`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-classes-objects-traits-and-interfaces-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-classes-objects-traits-and-interfaces-S1, php-classes-objects-traits-and-interfaces-S2, php-classes-objects-traits-and-interfaces-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-classes-objects-traits-and-interfaces-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-classes-objects-traits-and-interfaces-S1, php-classes-objects-traits-and-interfaces-S2, php-classes-objects-traits-and-interfaces-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-classes-objects-traits-and-interfaces-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-classes-objects-traits-and-interfaces-S1, php-classes-objects-traits-and-interfaces-S2, php-classes-objects-traits-and-interfaces-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-classes-objects-traits-and-interfaces-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-classes-objects-traits-and-interfaces-S1, php-classes-objects-traits-and-interfaces-S2, php-classes-objects-traits-and-interfaces-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **php-classes-objects-traits-and-interfaces-S1 — Classes and objects / Classes and objects / Classes and objects / PHP Manual — Classes and Objects** — Class declarations, properties, methods and inheritance; Class declarations, properties, methods and inheritance; Class declarations, properties, methods and inheritance; Classes, properties, methods, inheritance and object behavior.
  - URL: https://www.php.net/manual/en/language.oop5.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-classes-objects-traits-and-interfaces-S2 — Interfaces** — Public contracts and implementation
  - URL: https://www.php.net/manual/en/language.oop5.interfaces.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-classes-objects-traits-and-interfaces-S3 — Traits / Traits / Traits / PHP Manual — Traits** — Horizontal code reuse and conflict resolution; Horizontal code reuse and conflict resolution; Horizontal code reuse and conflict resolution; Horizontal code reuse with traits.
  - URL: https://www.php.net/manual/en/language.oop5.traits.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Namespaces, autoloading and Composer
**Topic:** `namespaces-autoloading-and-composer`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-namespaces-autoloading-and-composer-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-namespaces-autoloading-and-composer-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-namespaces-autoloading-and-composer-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-namespaces-autoloading-and-composer-S1, php-namespaces-autoloading-and-composer-S2, php-namespaces-autoloading-and-composer-S3, php-namespaces-autoloading-and-composer-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-namespaces-autoloading-and-composer-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-namespaces-autoloading-and-composer-S1, php-namespaces-autoloading-and-composer-S2, php-namespaces-autoloading-and-composer-S3, php-namespaces-autoloading-and-composer-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-namespaces-autoloading-and-composer-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-namespaces-autoloading-and-composer-S1, php-namespaces-autoloading-and-composer-S2, php-namespaces-autoloading-and-composer-S3, php-namespaces-autoloading-and-composer-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-namespaces-autoloading-and-composer-C5** — Assuming autoloading makes arbitrary files or global functions discoverable.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-namespaces-autoloading-and-composer-S4, php-namespaces-autoloading-and-composer-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-namespaces-autoloading-and-composer-S1 — PHP Manual — Autoloading** — Autoloading classes and SPL autoload registration; Autoloading classes and SPL autoload registration; Autoloading classes and SPL autoload registration; Autoloading classes and SPL autoload registration.
  - URL: https://www.php.net/manual/en/language.oop5.autoload.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-namespaces-autoloading-and-composer-S2 — Namespaces / Namespaces / Namespaces / PHP Manual — Namespaces** — Namespace declaration and name resolution; Namespace declaration and name resolution; Namespace declaration and name resolution; Namespaces, imports and aliasing.
  - URL: https://www.php.net/manual/en/language.namespaces.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-namespaces-autoloading-and-composer-S3 — Composer basics / Composer basics / Composer basics / Composer — Basic usage** — Dependency declarations and lockfile workflow; Dependency declarations and lockfile workflow; Dependency declarations and lockfile workflow; Composer dependency management and autoload configuration.
  - URL: https://getcomposer.org/doc/01-basic-usage.md
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-namespaces-autoloading-and-composer-S4 — Autoloading** — Composer autoload schema and PSR-4
  - URL: https://getcomposer.org/doc/04-schema.md#autoload
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Exceptions, errors and error handling
**Topic:** `exceptions-errors-and-error-handling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-exceptions-errors-and-error-handling-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-exceptions-errors-and-error-handling-S1, php-exceptions-errors-and-error-handling-S2, php-exceptions-errors-and-error-handling-S3, php-exceptions-errors-and-error-handling-S4, php-exceptions-errors-and-error-handling-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-exceptions-errors-and-error-handling-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-exceptions-errors-and-error-handling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-exceptions-errors-and-error-handling-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-exceptions-errors-and-error-handling-S1, php-exceptions-errors-and-error-handling-S2, php-exceptions-errors-and-error-handling-S3, php-exceptions-errors-and-error-handling-S4, php-exceptions-errors-and-error-handling-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-exceptions-errors-and-error-handling-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-exceptions-errors-and-error-handling-S1, php-exceptions-errors-and-error-handling-S2, php-exceptions-errors-and-error-handling-S3, php-exceptions-errors-and-error-handling-S4, php-exceptions-errors-and-error-handling-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-exceptions-errors-and-error-handling-C5** — Returning false for some failures and throwing for others without a documented contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-exceptions-errors-and-error-handling-S5, php-exceptions-errors-and-error-handling-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-exceptions-errors-and-error-handling-S1 — PHP Manual — Error handling** — Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs; Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs; Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs; Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs.
  - URL: https://www.php.net/manual/en/language.errors.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-exceptions-errors-and-error-handling-S2 — PHP Manual — Throwable interface / PHP Throwable interface manual** — Throwable base interface for thrown Error and Exception objects; Throwable base interface for Error and Exception; Throwable base interface for thrown Error and Exception objects; Throwable base interface for Error and Exception; Throwable base interface for thrown Error and Exception objects; Throwable base interface for Error and Exception; Throwable base interface for thrown Error and Exception objects.
  - URL: https://www.php.net/manual/en/class.throwable.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; V75 PHP error-source corrections; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-exceptions-errors-and-error-handling-S3 — Exceptions / PHP Exceptions manual** — Throw, catch, finally and exception chaining; Throw, try/catch/finally, exception propagation and PHP 8 behavior; Throw, catch, finally and exception chaining; Throw, try/catch/finally, exception propagation and PHP 8 behavior; Throw, catch, finally and exception chaining; Throw, try/catch/finally, exception propagation and PHP 8 behavior
  - URL: https://www.php.net/manual/en/language.exceptions.php
  - Record section: Official source research map; V75 PHP error-source corrections; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **php-exceptions-errors-and-error-handling-S4 — Errors** — Engine errors and Throwable hierarchy
  - URL: https://www.php.net/manual/en/class.error.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-exceptions-errors-and-error-handling-S5 — Error handling** — Error reporting and handlers
  - URL: https://www.php.net/manual/en/book.errorfunc.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Generators, iterators and attributes
**Topic:** `generators-iterators-and-attributes`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-generators-iterators-and-attributes-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-generators-iterators-and-attributes-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-generators-iterators-and-attributes-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-generators-iterators-and-attributes-S1, php-generators-iterators-and-attributes-S2, php-generators-iterators-and-attributes-S3, php-generators-iterators-and-attributes-S4, php-generators-iterators-and-attributes-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-generators-iterators-and-attributes-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-generators-iterators-and-attributes-S1, php-generators-iterators-and-attributes-S2, php-generators-iterators-and-attributes-S3, php-generators-iterators-and-attributes-S4, php-generators-iterators-and-attributes-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-generators-iterators-and-attributes-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-generators-iterators-and-attributes-S1, php-generators-iterators-and-attributes-S2, php-generators-iterators-and-attributes-S3, php-generators-iterators-and-attributes-S4, php-generators-iterators-and-attributes-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-generators-iterators-and-attributes-C5** — Treating attributes as executable behavior; application code must interpret them.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-generators-iterators-and-attributes-S5, php-generators-iterators-and-attributes-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-generators-iterators-and-attributes-S1 — PHP Manual — Iterators** — Iterator and Traversable interfaces; Iterator and Traversable interfaces; Iterator and Traversable interfaces; Iterator and Traversable interfaces.
  - URL: https://www.php.net/manual/en/language.oop5.iterations.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-generators-iterators-and-attributes-S2 — PHP Manual — Attributes** — Attribute syntax and reflection access; Attribute syntax and reflection access; Attribute syntax and reflection access; Attribute syntax and reflection access.
  - URL: https://www.php.net/manual/en/language.attributes.overview.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-generators-iterators-and-attributes-S3 — Generators / Generators / Generators / PHP Manual — Generators** — yield, generator lifecycle and delegation; yield, generator lifecycle and delegation; yield, generator lifecycle and delegation; Generator functions and yield.
  - URL: https://www.php.net/manual/en/language.generators.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-generators-iterators-and-attributes-S4 — Iterators** — SPL iterator interfaces and implementations
  - URL: https://www.php.net/manual/en/spl.iterators.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-generators-iterators-and-attributes-S5 — Attributes** — Structured metadata and reflection
  - URL: https://www.php.net/manual/en/language.attributes.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — Types, union types and static analysis
**Topic:** `types-union-types-and-static-analysis`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-types-union-types-and-static-analysis-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-types-union-types-and-static-analysis-S3, php-types-union-types-and-static-analysis-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-types-union-types-and-static-analysis-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-types-union-types-and-static-analysis-S1, php-types-union-types-and-static-analysis-S2, php-types-union-types-and-static-analysis-S3, php-types-union-types-and-static-analysis-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-types-union-types-and-static-analysis-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-types-union-types-and-static-analysis-S3, php-types-union-types-and-static-analysis-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-types-union-types-and-static-analysis-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-types-union-types-and-static-analysis-S1, php-types-union-types-and-static-analysis-S2, php-types-union-types-and-static-analysis-S3, php-types-union-types-and-static-analysis-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-types-union-types-and-static-analysis-C5** — Assuming native type declarations validate business rules such as non-empty strings or positive amounts.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-types-union-types-and-static-analysis-S2, php-types-union-types-and-static-analysis-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-types-union-types-and-static-analysis-S1 — PHP Manual — Type comparisons** — Type comparison and identity operations; Type comparison and identity operations; Type comparison and identity operations; Type comparison and identity operations.
  - URL: https://www.php.net/manual/en/language.operators.type.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-types-union-types-and-static-analysis-S2 — Type declarations / Type declarations / Type declarations / PHP Manual — Type declarations** — Native parameter, return and property declarations; Native parameter, return and property declarations; Native parameter, return and property declarations; Type declarations, union/intersection types and variance-related constraints.
  - URL: https://www.php.net/manual/en/language.types.declarations.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-types-union-types-and-static-analysis-S3 — Union types** — Type system overview and compound types
  - URL: https://www.php.net/manual/en/language.types.type-system.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-types-union-types-and-static-analysis-S4 — PHPStan PHPDoc types** — Static-analysis refinements and PHPDoc contracts
  - URL: https://phpstan.org/writing-php-code/phpdoc-types
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — HTTP input, sessions and security boundaries
**Topic:** `http-input-sessions-and-security-boundaries`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-http-input-sessions-and-security-boundaries-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-http-input-sessions-and-security-boundaries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-http-input-sessions-and-security-boundaries-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-http-input-sessions-and-security-boundaries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-http-input-sessions-and-security-boundaries-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-http-input-sessions-and-security-boundaries-S2, php-http-input-sessions-and-security-boundaries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-http-input-sessions-and-security-boundaries-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-http-input-sessions-and-security-boundaries-S1, php-http-input-sessions-and-security-boundaries-S2, php-http-input-sessions-and-security-boundaries-S3, php-http-input-sessions-and-security-boundaries-S4, php-http-input-sessions-and-security-boundaries-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-http-input-sessions-and-security-boundaries-C5** — Escaping output for the wrong context or assuming one encoding function solves every injection class.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-http-input-sessions-and-security-boundaries-S1, php-http-input-sessions-and-security-boundaries-S2, php-http-input-sessions-and-security-boundaries-S3, php-http-input-sessions-and-security-boundaries-S4, php-http-input-sessions-and-security-boundaries-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **php-http-input-sessions-and-security-boundaries-S1 — PHP Manual — Sessions** — Session lifecycle, cookies and server-side session data; Session lifecycle, cookies and server-side session data; Session lifecycle, cookies and server-side session data; Session lifecycle, cookies and server-side session data.
  - URL: https://www.php.net/manual/en/features.sessions.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-http-input-sessions-and-security-boundaries-S2 — PHP Manual — Security** — General security model and user-supplied data boundaries; General security model and user-supplied data boundaries; General security model and user-supplied data boundaries; General security model and user-supplied data boundaries.
  - URL: https://www.php.net/manual/en/security.php
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-http-input-sessions-and-security-boundaries-S3 — Filtering input** — Input validation and sanitization APIs
  - URL: https://www.php.net/manual/en/book.filter.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-http-input-sessions-and-security-boundaries-S4 — Sessions** — Session lifecycle and cookie configuration
  - URL: https://www.php.net/manual/en/book.session.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-http-input-sessions-and-security-boundaries-S5 — Password hashing** — Password hashing and verification
  - URL: https://www.php.net/manual/en/book.password.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — PDO, database access and transactions
**Topic:** `pdo-database-access-and-transactions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-pdo-database-access-and-transactions-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-pdo-database-access-and-transactions-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-pdo-database-access-and-transactions-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-pdo-database-access-and-transactions-S2, php-pdo-database-access-and-transactions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-pdo-database-access-and-transactions-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-pdo-database-access-and-transactions-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-pdo-database-access-and-transactions-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-pdo-database-access-and-transactions-S1, php-pdo-database-access-and-transactions-S2, php-pdo-database-access-and-transactions-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-pdo-database-access-and-transactions-C5** — Assuming SQLite tests prove MySQL or PostgreSQL locking and isolation behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-pdo-database-access-and-transactions-S3, php-pdo-database-access-and-transactions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-pdo-database-access-and-transactions-S1 — PDO / PDO / PDO / PHP Manual — PDO** — PDO connections, statements and transactions; PDO connections, statements and transactions; PDO connections, statements and transactions; PDO database abstraction and connection APIs.
  - URL: https://www.php.net/manual/en/book.pdo.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-pdo-database-access-and-transactions-S2 — Prepared statements** — Parameter binding and statement execution
  - URL: https://www.php.net/manual/en/pdo.prepared-statements.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-pdo-database-access-and-transactions-S3 — Transactions / Transactions / Transactions / PHP Manual — PDO transactions** — Transaction boundaries and driver caveats; Transaction boundaries and driver caveats; Transaction boundaries and driver caveats; Transaction begin, commit, rollback and driver behavior.
  - URL: https://www.php.net/manual/en/pdo.transactions.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## PHP — OPcache, performance and deployment concerns
**Topic:** `opcache-performance-and-deployment-concerns`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.

### Claim-to-source findings
- **php-opcache-performance-and-deployment-concerns-C1** — Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-opcache-performance-and-deployment-concerns-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-opcache-performance-and-deployment-concerns-C2** — Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-opcache-performance-and-deployment-concerns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **php-opcache-performance-and-deployment-concerns-C3** — Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-opcache-performance-and-deployment-concerns-S1, php-opcache-performance-and-deployment-concerns-S2, php-opcache-performance-and-deployment-concerns-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-opcache-performance-and-deployment-concerns-C4** — It is a focused executable starting point, not proof that every production concern in this topic has been solved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: php-opcache-performance-and-deployment-concerns-S1, php-opcache-performance-and-deployment-concerns-S2, php-opcache-performance-and-deployment-concerns-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **php-opcache-performance-and-deployment-concerns-C5** — Disabling timestamp validation without a reliable cache invalidation/restart strategy.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: php-opcache-performance-and-deployment-concerns-S2, php-opcache-performance-and-deployment-concerns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **php-opcache-performance-and-deployment-concerns-S1 — OPcache / OPcache / OPcache / PHP Manual — OPcache** — Bytecode caching and runtime controls; Bytecode caching and runtime controls; Bytecode caching and runtime controls; Opcode cache configuration and runtime behavior.
  - URL: https://www.php.net/manual/en/book.opcache.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-opcache-performance-and-deployment-concerns-S2 — OPcache configuration / OPcache configuration / OPcache configuration / PHP Manual — OPcache configuration** — Memory, validation and cache settings; Memory, validation and cache settings; Memory, validation and cache settings; OPcache directives and deployment tuning.
  - URL: https://www.php.net/manual/en/opcache.configuration.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **php-opcache-performance-and-deployment-concerns-S3 — PHP-FPM configuration** — Pool and process manager settings
  - URL: https://www.php.net/manual/en/install.fpm.configuration.php
  - Record section: Official source research map; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Go — Go toolchain, workspace and package structure
**Topic:** `go-toolchain-workspace-and-package-structure`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-go-toolchain-workspace-and-package-structure-C1** — Go organizes source into packages and modules; go.mod records module identity and dependency requirements.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-go-toolchain-workspace-and-package-structure-S2, go-go-toolchain-workspace-and-package-structure-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-go-toolchain-workspace-and-package-structure-C2** — The module path identifies the module to the Go toolchain; the `main` package and `main` function define an executable.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-go-toolchain-workspace-and-package-structure-S2, go-go-toolchain-workspace-and-package-structure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-go-toolchain-workspace-and-package-structure-C3** — `runtime.Version` reports the compiler toolchain used to build the program, while GOOS/GOARCH describe the target.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-go-toolchain-workspace-and-package-structure-S1, go-go-toolchain-workspace-and-package-structure-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-go-toolchain-workspace-and-package-structure-C4** — The `go` directive declares the minimum language/module compatibility line; it is not a command to install that toolchain.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-go-toolchain-workspace-and-package-structure-S2, go-go-toolchain-workspace-and-package-structure-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-go-toolchain-workspace-and-package-structure-C5** — The module file is in the companion directory `content/examples/go/go-toolchain-workspace-and-package-structure` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-go-toolchain-workspace-and-package-structure-S2, go-go-toolchain-workspace-and-package-structure-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-go-toolchain-workspace-and-package-structure-S1 — Download and install Go** — Go installation; verify the selected toolchain with go version
  - URL: https://go.dev/doc/install
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-go-toolchain-workspace-and-package-structure-S2 — Tutorial: Create a Go module** — Create a module; module path; go.mod and dependency version tracking
  - URL: https://go.dev/doc/tutorial/create-module
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **go-go-toolchain-workspace-and-package-structure-S3 — Tutorial: Getting started with multi-module workspaces** — Create a module for your code; multi-module workspace and go.work
  - URL: https://go.dev/doc/tutorial/workspaces
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-go-toolchain-workspace-and-package-structure-S4 — Go 1.27 release notes** — Version-specific language, toolchain and standard-library changes for Go 1.27
  - URL: https://go.dev/blog/go1.27
  - Record section: V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `SEARCH_RESULT_CONTENT_VERIFIED`
- **go-go-toolchain-workspace-and-package-structure-S5 — Go release history** — Official stable-release and patch history; the V75 reader cache returned older Go 1.26.5 content, so verify the live page before publication; Official stable-release and patch history; the V75 reader cache returned older Go 1.26.5 content, so verify the live page before publication; Official stable-release and patch history; the V75 reader cache returned older Go 1.26.5 content, so verify the live page before publication; Official stable-release and patch history; V75 reader cache returned older 1.26.5 content, so use search evidence and verify live page before publication
  - URL: https://go.dev/doc/devel/release
  - Record section: V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PAGE_BODY_CACHED_VERSION_MISMATCH`

## Go — Declarations, types and zero values
**Topic:** `declarations-types-and-zero-values`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-declarations-types-and-zero-values-C1** — Go is statically typed; declarations, inferred types and zero values determine the initial state of variables.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-declarations-types-and-zero-values-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-declarations-types-and-zero-values-C2** — Trace each expression’s type, evaluation order, branch condition and resulting state.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-declarations-types-and-zero-values-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-declarations-types-and-zero-values-C3** — Pay attention to short-circuit behavior, conversions, scope and whether the construct returns a value.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-declarations-types-and-zero-values-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-declarations-types-and-zero-values-C4** — The `var` declarations show each type’s zero value: numeric zero, empty string, false, nil slice, nil map and a struct whose fields are zero-valued.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-declarations-types-and-zero-values-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-declarations-types-and-zero-values-C5** — Short declaration (`:=`) infers a type from the right-hand expression and is valid inside functions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-declarations-types-and-zero-values-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-declarations-types-and-zero-values-S1 — The Go Programming Language Specification** — Declarations and scope; Types; Properties of types and values; zero values
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Control flow, functions and multiple returns
**Topic:** `control-flow-functions-and-multiple-returns`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-control-flow-functions-and-multiple-returns-C1** — Go has explicit control flow and functions can return multiple values, commonly pairing a result with an error.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-control-flow-functions-and-multiple-returns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-control-flow-functions-and-multiple-returns-C2** — Treat a function as a contract: identify inputs, output, effects, captured state, error path and lifetime of any returned reference or closure.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-control-flow-functions-and-multiple-returns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-control-flow-functions-and-multiple-returns-C3** — The `for range` loop iterates over the slice; the expressionless `switch` selects the first matching case.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-control-flow-functions-and-multiple-returns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-control-flow-functions-and-multiple-returns-C4** — The nil-slice and negative-value checks are explicit domain policies, not automatic Go runtime validation.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: go-control-flow-functions-and-multiple-returns-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **go-control-flow-functions-and-multiple-returns-C5** — The module file is in the companion directory `content/examples/go/control-flow-functions-and-multiple-returns` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-control-flow-functions-and-multiple-returns-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-control-flow-functions-and-multiple-returns-S1 — The Go Programming Language Specification** — Statements; Function declarations; Method declarations; Calls; Function literals; return statements
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Arrays, slices, maps and strings
**Topic:** `arrays-slices-maps-and-strings`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-arrays-slices-maps-and-strings-C1** — Arrays have fixed length and are values; slices describe a segment of an underlying array and may share backing storage.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-arrays-slices-maps-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-arrays-slices-maps-and-strings-C2** — Distinguish a view/iterator from a materialized copy, and document whether mutations can affect shared backing storage.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-arrays-slices-maps-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-arrays-slices-maps-and-strings-C3** — A slice is a descriptor over an underlying array, so changing an element through a subslice can change the original slice.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-arrays-slices-maps-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-arrays-slices-maps-and-strings-C4** — Map lookup’s second result distinguishes a missing key from a stored zero value.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-arrays-slices-maps-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-arrays-slices-maps-and-strings-C5** — String length counts bytes; rune count counts UTF-8 code points, not user-perceived grapheme clusters.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-arrays-slices-maps-and-strings-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-arrays-slices-maps-and-strings-S1 — The Go Programming Language Specification** — String types; Array types; Slice types; Map types; indexing and slice expressions
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Structs, methods and embedding
**Topic:** `structs-methods-and-embedding`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-structs-methods-and-embedding-C1** — Structs compose fields and methods; embedding promotes selectors but is not inheritance in the class-based sense.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-structs-methods-and-embedding-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-structs-methods-and-embedding-C2** — Embedding `Audit` promotes its exported method into the selector set of `Order`, so `order.OwnerLabel()` is available.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-structs-methods-and-embedding-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-structs-methods-and-embedding-C3** — `ApplyDiscount` has a pointer receiver because it mutates the order; the method guards the domain boundary rather than allowing a negative total.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-structs-methods-and-embedding-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-structs-methods-and-embedding-C4** — The module file is in the companion directory `content/examples/go/structs-methods-and-embedding` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-structs-methods-and-embedding-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-structs-methods-and-embedding-C5** — The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-structs-methods-and-embedding-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-structs-methods-and-embedding-S1 — The Go Programming Language Specification** — Struct types; embedded fields; Method declarations; method sets
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Interfaces and type assertions
**Topic:** `interfaces-and-type-assertions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-interfaces-and-type-assertions-C1** — Interfaces are satisfied implicitly by implementing their method set; a nil interface and an interface holding a typed nil are not identical.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-interfaces-and-type-assertions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-interfaces-and-type-assertions-C2** — The comma-ok assertion avoids a panic when the dynamic value is not the requested concrete type.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-interfaces-and-type-assertions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-interfaces-and-type-assertions-C3** — A type switch branches on the dynamic type; a nil interface and an interface containing a typed nil pointer are distinct states and should be tested explicitly in production APIs.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-interfaces-and-type-assertions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-interfaces-and-type-assertions-C4** — The module file is in the companion directory `content/examples/go/interfaces-and-type-assertions` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-interfaces-and-type-assertions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-interfaces-and-type-assertions-C5** — The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-interfaces-and-type-assertions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-interfaces-and-type-assertions-S1 — The Go Programming Language Specification** — Interface types; type sets; implementations; Type assertions; type switch statements
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Errors, panic and recover
**Topic:** `errors-panic-and-recover`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-errors-panic-and-recover-C1** — Errors are ordinary values; panic and recover are intended for exceptional control flow rather than routine error handling.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-errors-panic-and-recover-S2, go-errors-panic-and-recover-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-errors-panic-and-recover-C2** — Map the failure mechanism to the language: exception, tagged result, error value, optional value, status code or database condition.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-errors-panic-and-recover-S1, go-errors-panic-and-recover-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-errors-panic-and-recover-C3** — Show which failures are recoverable and ensure cleanup and context are preserved.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: go-errors-panic-and-recover-S1, go-errors-panic-and-recover-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **go-errors-panic-and-recover-C4** — Expected failures are returned as `error` values and wrapped with `%w` so callers can inspect causes using `errors.Is` or `errors.As`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-errors-panic-and-recover-S2, go-errors-panic-and-recover-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-errors-panic-and-recover-C5** — `panic`/`recover` are shown only at an explicit boundary; ordinary validation and operational failures should remain returned errors.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-errors-panic-and-recover-S2, go-errors-panic-and-recover-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-errors-panic-and-recover-S1 — The Go Programming Language Specification** — Errors; Run-time panics
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **go-errors-panic-and-recover-S2 — Defer, Panic, and Recover — The Go Blog** — Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors
  - URL: https://go.dev/blog/defer-panic-and-recover
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Go — Packages, modules and dependency management
**Topic:** `packages-modules-and-dependency-management`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-packages-modules-and-dependency-management-C1** — Modules manage versioned dependencies; package import paths and module paths are related but not interchangeable in every context.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-packages-modules-and-dependency-management-S2, go-packages-modules-and-dependency-management-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-packages-modules-and-dependency-management-C2** — A module is the dependency/versioning unit declared by `go.mod`; packages are directories of Go source files with one package name.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-packages-modules-and-dependency-management-S2, go-packages-modules-and-dependency-management-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-packages-modules-and-dependency-management-C3** — The example uses a local package so the module layout is reproducible without fetching third-party dependencies.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-packages-modules-and-dependency-management-S3, go-packages-modules-and-dependency-management-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-packages-modules-and-dependency-management-C4** — The module file is in the companion directory `content/examples/go/packages-modules-and-dependency-management` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-packages-modules-and-dependency-management-S1, go-packages-modules-and-dependency-management-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-packages-modules-and-dependency-management-C5** — `main.go`** `money/money.go`** Run from the example directory with `go run .`.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: go-packages-modules-and-dependency-management-S1, go-packages-modules-and-dependency-management-S2, go-packages-modules-and-dependency-management-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **go-packages-modules-and-dependency-management-S1 — The Go Programming Language Specification** — Packages; source file organization; package initialization and program execution
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **go-packages-modules-and-dependency-management-S2 — Go Modules Reference** — go.mod files; module paths; versions; module graph and module requirements
  - URL: https://go.dev/ref/mod
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-packages-modules-and-dependency-management-S3 — Tutorial: Create a Go module** — Create a module; importing and calling code from another module
  - URL: https://go.dev/doc/tutorial/create-module
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Goroutines, channels and select
**Topic:** `goroutines-channels-and-select`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-goroutines-channels-and-select-C1** — Goroutines are lightweight concurrent executions; channels communicate values and select coordinates channel operations.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-goroutines-channels-and-select-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-goroutines-channels-and-select-C2** — The goroutine computes independently and communicates its result through a channel.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: go-goroutines-channels-and-select-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **go-goroutines-channels-and-select-C3** — The buffered channel allows the worker to send even if the receiver has not yet been scheduled.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-goroutines-channels-and-select-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-goroutines-channels-and-select-C4** — The timeout is a defensive bound; it is not a guarantee of scheduling fairness or a substitute for cancellation in a long-lived service.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: go-goroutines-channels-and-select-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **go-goroutines-channels-and-select-C5** — The module file is in the companion directory `content/examples/go/goroutines-channels-and-select` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-goroutines-channels-and-select-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-goroutines-channels-and-select-S1 — The Go Programming Language Specification** — Channel types; Go statements; Select statements; send and receive operations
  - URL: https://go.dev/ref/spec
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Go — Synchronization and memory model
**Topic:** `synchronization-and-memory-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-synchronization-and-memory-model-C1** — The Go memory model specifies synchronization and visibility; data races remain bugs even if the program appears to work.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-synchronization-and-memory-model-S1, go-synchronization-and-memory-model-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-synchronization-and-memory-model-C2** — The mutex serializes concurrent writes to `total`; WaitGroup coordinates completion before the final read.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-synchronization-and-memory-model-S2, go-synchronization-and-memory-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-synchronization-and-memory-model-C3** — The Go memory model requires synchronization for shared mutable state; use channels or synchronization primitives and verify race-sensitive code with the race detector.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-synchronization-and-memory-model-S1, go-synchronization-and-memory-model-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-synchronization-and-memory-model-C4** — The module file is in the companion directory `content/examples/go/synchronization-and-memory-model` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-synchronization-and-memory-model-S4, go-synchronization-and-memory-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-synchronization-and-memory-model-C5** — The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-synchronization-and-memory-model-S3, go-synchronization-and-memory-model-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-synchronization-and-memory-model-S1 — The Go Memory Model** — Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization
  - URL: https://go.dev/ref/mem
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-synchronization-and-memory-model-S2 — Go standard library: sync / Go sync.Mutex source** — Package sync types and synchronization primitives; Mutex semantics, zero value, copying restrictions and synchronization-before relation; Package sync types and synchronization primitives; Mutex semantics, zero value, copying restrictions and synchronization-before relation; Package sync types and synchronization primitives; Mutex semantics, zero value, copying restrictions and synchronization-before relation
  - URL: https://go.dev/src/sync/mutex.go
  - Record section: Source sections checked; V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **go-synchronization-and-memory-model-S3 — Go standard library: sync/atomic** — Package sync/atomic atomic operations
  - URL: https://go.dev/src/sync/mutex.go/atomic
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-synchronization-and-memory-model-S4 — Go sync/atomic package source / Go sync/atomic package source / Go sync/atomic package source / Go standard library: sync/atomic** — Atomic memory primitives and sequential consistency; Atomic memory primitives and sequential consistency; Atomic memory primitives and sequential consistency; Package sync/atomic atomic operations
  - URL: https://go.dev/src/sync/atomic/doc.go
  - Record section: V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## Go — Context, networking and standard library
**Topic:** `context-networking-and-standard-library`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-context-networking-and-standard-library-C1** — Context carries cancellation, deadlines and request-scoped values; networking APIs should propagate cancellation through work.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-context-networking-and-standard-library-S1, go-context-networking-and-standard-library-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-context-networking-and-standard-library-C2** — `context` carries cancellation/deadline signals across API boundaries; callers should pass it explicitly rather than storing it in long-lived structs.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-context-networking-and-standard-library-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-context-networking-and-standard-library-C3** — `net.Pipe` creates a synchronous in-memory full-duplex connection, so this example demonstrates connection I/O without external network access.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-context-networking-and-standard-library-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-context-networking-and-standard-library-C4** — `SplitHostPort` parses a host:port endpoint; it does not establish a network connection.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-context-networking-and-standard-library-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-context-networking-and-standard-library-C5** — The module file is in the companion directory `content/examples/go/context-networking-and-standard-library` with `go 1.23`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-context-networking-and-standard-library-S1, go-context-networking-and-standard-library-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-context-networking-and-standard-library-S1 — Go standard library: context / Go context package source** — Context type; cancellation; deadlines; request-scoped values; Context propagation, cancellation, deadlines and request-scoped values; Context type; cancellation; deadlines; request-scoped values; Context propagation, cancellation, deadlines and request-scoped values; Context type; cancellation; deadlines; request-scoped values; Context propagation, cancellation, deadlines and request-scoped values
  - URL: https://go.dev/src/context/context.go
  - Record section: Source sections checked; V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **go-context-networking-and-standard-library-S2 — Go standard library: net / Go net package source** — Dial, Listen, Conn, Listener, IP and host/network operations; Network I/O, TCP/UDP, DNS and listener APIs; Dial, Listen, Conn, Listener, IP and host/network operations; Network I/O, TCP/UDP, DNS and listener APIs; Dial, Listen, Conn, Listener, IP and host/network operations; Network I/O, TCP/UDP, DNS and listener APIs
  - URL: https://go.dev/src/net/net.go
  - Record section: Source sections checked; V75 Go 1.27 source additions; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## Go — Testing, profiling and tooling
**Topic:** `testing-profiling-and-tooling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.

### Claim-to-source findings
- **go-testing-profiling-and-tooling-C1** — The testing package, race detector, pprof and go vet address different quality concerns and should be used together.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-testing-profiling-and-tooling-S1, go-testing-profiling-and-tooling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-testing-profiling-and-tooling-C2** — The `_test.go` file uses Go’s built-in testing package and table-driven subtests.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-testing-profiling-and-tooling-S1, go-testing-profiling-and-tooling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-testing-profiling-and-tooling-C3** — `go test -race -cover ./...` executes tests with race detection and reports statement coverage.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-testing-profiling-and-tooling-S3, go-testing-profiling-and-tooling-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-testing-profiling-and-tooling-C4** — `go test -bench . -benchmem` runs the benchmark and reports allocation metrics; benchmark numbers are machine- and toolchain-specific and must not be generalized without controlled measurements.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-testing-profiling-and-tooling-S3, go-testing-profiling-and-tooling-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **go-testing-profiling-and-tooling-C5** — The module file is in the companion directory `content/examples/go/testing-profiling-and-tooling` with `go 1.23`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: go-testing-profiling-and-tooling-S1, go-testing-profiling-and-tooling-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **go-testing-profiling-and-tooling-S1 — Add a test — Go tutorial** — Testing package; _test.go naming; go test; valid and invalid test cases
  - URL: https://go.dev/doc/tutorial/add-a-test
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-testing-profiling-and-tooling-S2 — Diagnostics — Go documentation** — Profiling; tracing; debugging; runtime statistics and events
  - URL: https://go.dev/doc/diagnostics
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-testing-profiling-and-tooling-S3 — Go Fuzzing — Go documentation** — Fuzz tests and generated inputs
  - URL: https://go.dev/doc/security/fuzz/
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **go-testing-profiling-and-tooling-S4 — Coverage profiling support for integration tests** — Coverage instrumentation and integration-test coverage
  - URL: https://go.dev/doc/build-cover
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Toolchain, Cargo and crate structure
**Topic:** `toolchain-cargo-and-crate-structure`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-toolchain-cargo-and-crate-structure-C1** — Cargo.toml: [package] name/version/edition; [dependencies]; optional [workspace].
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-toolchain-cargo-and-crate-structure-S2, rust-toolchain-cargo-and-crate-structure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-toolchain-cargo-and-crate-structure-C2** — `src/main.rs` defines a binary crate; `src/lib.rs` defines a library crate.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-toolchain-cargo-and-crate-structure-S1, rust-toolchain-cargo-and-crate-structure-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-toolchain-cargo-and-crate-structure-C3** — Cargo metadata and target discovery are inspectable with `cargo metadata --no-deps --format-version 1`.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-toolchain-cargo-and-crate-structure-S2, rust-toolchain-cargo-and-crate-structure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-toolchain-cargo-and-crate-structure-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-toolchain-cargo-and-crate-structure-S1, rust-toolchain-cargo-and-crate-structure-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-toolchain-cargo-and-crate-structure-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-toolchain-cargo-and-crate-structure-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-toolchain-cargo-and-crate-structure-S1 — The Rust Programming Language — 1.3 Hello, Cargo!** — Cargo project layout, build/run/check commands, dependencies and edition field; Cargo project layout, build/run/check commands, dependencies and edition field; Cargo project layout, build/run/check commands, dependencies and edition field; Cargo project layout, build/run/check commands, dependencies and edition field.
  - URL: https://doc.rust-lang.org/stable/book/ch01-03-hello-cargo.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **rust-toolchain-cargo-and-crate-structure-S2 — The Cargo Book** — Cargo package manager and workspace reference; Cargo package manager and workspace reference; Cargo package manager and workspace reference; Cargo package manager and workspace reference.
  - URL: https://doc.rust-lang.org/cargo/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Variables, mutability and scalar types
**Topic:** `variables-mutability-and-scalar-types`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-variables-mutability-and-scalar-types-C1** — `parse::<T>()` returns `Result<T, _>`; it does not make untrusted input valid by itself.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-variables-mutability-and-scalar-types-S1, rust-variables-mutability-and-scalar-types-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-variables-mutability-and-scalar-types-C2** — `usize` is appropriate for indexing and collection lengths, not a portable serialized integer width.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-variables-mutability-and-scalar-types-S1, rust-variables-mutability-and-scalar-types-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-variables-mutability-and-scalar-types-C3** — `char` stores one Unicode scalar; user-perceived text operations generally need grapheme-aware libraries.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-variables-mutability-and-scalar-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-variables-mutability-and-scalar-types-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-variables-mutability-and-scalar-types-S1, rust-variables-mutability-and-scalar-types-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-variables-mutability-and-scalar-types-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-variables-mutability-and-scalar-types-S1, rust-variables-mutability-and-scalar-types-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **rust-variables-mutability-and-scalar-types-S1 — The Rust Programming Language — 3.1 Variables and Mutability** — Bindings, mutability, shadowing and compiler checks; Bindings, mutability, shadowing and compiler checks; Bindings, mutability, shadowing and compiler checks; Bindings, mutability, shadowing and compiler checks.
  - URL: https://doc.rust-lang.org/stable/book/ch03-01-variables-and-mutability.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-variables-mutability-and-scalar-types-S2 — The Rust Programming Language — 3.2 Data Types** — Scalar and compound data types; Scalar and compound data types; Scalar and compound data types; Scalar and compound data types.
  - URL: https://doc.rust-lang.org/stable/book/ch03-02-data-types.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Ownership, moves and borrowing
**Topic:** `ownership-moves-and-borrowing`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-ownership-moves-and-borrowing-C1** — The example borrows the String immutably for inspection and mutably for mutation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-ownership-moves-and-borrowing-S2, rust-ownership-moves-and-borrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-ownership-moves-and-borrowing-C2** — A move transfers ownership and invalidates the old binding for further use.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-ownership-moves-and-borrowing-S1, rust-ownership-moves-and-borrowing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-ownership-moves-and-borrowing-C3** — `Drop` runs when an owned value is dropped; borrowing does not transfer that responsibility.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-ownership-moves-and-borrowing-S1, rust-ownership-moves-and-borrowing-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-ownership-moves-and-borrowing-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-ownership-moves-and-borrowing-S2, rust-ownership-moves-and-borrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-ownership-moves-and-borrowing-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-ownership-moves-and-borrowing-S2, rust-ownership-moves-and-borrowing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-ownership-moves-and-borrowing-S1 — The Rust Programming Language — 4.1 What Is Ownership?** — Ownership, moves, copying and drop scope; Ownership, moves, copying and drop scope; Ownership, moves, copying and drop scope; Ownership, moves, copying and drop scope.
  - URL: https://doc.rust-lang.org/stable/book/ch04-01-what-is-ownership.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-ownership-moves-and-borrowing-S2 — The Rust Programming Language — 4.2 References and Borrowing** — Borrow rules and mutable/immutable references; Borrow rules and mutable/immutable references; Borrow rules and mutable/immutable references; Borrow rules and mutable/immutable references.
  - URL: https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — References, slices and lifetimes
**Topic:** `references-slices-and-lifetimes`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-references-slices-and-lifetimes-C1** — The shared lifetime 'a means the returned reference is valid for no longer than the shorter of the two input borrows.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-references-slices-and-lifetimes-S3, rust-references-slices-and-lifetimes-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-references-slices-and-lifetimes-C2** — It does not promise that both inputs have identical physical storage or that the result is static.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-references-slices-and-lifetimes-S1, rust-references-slices-and-lifetimes-S2, rust-references-slices-and-lifetimes-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-references-slices-and-lifetimes-C3** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-references-slices-and-lifetimes-S1, rust-references-slices-and-lifetimes-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-references-slices-and-lifetimes-C4** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-references-slices-and-lifetimes-S1, rust-references-slices-and-lifetimes-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-references-slices-and-lifetimes-C5** — Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-references-slices-and-lifetimes-S1, rust-references-slices-and-lifetimes-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-references-slices-and-lifetimes-S1 — The Rust Programming Language — 4.2 References and Borrowing** — References and borrow checker constraints; References and borrow checker constraints; References and borrow checker constraints; References and borrow checker constraints.
  - URL: https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-references-slices-and-lifetimes-S2 — The Rust Programming Language — 4.3 The Slice Type** — String and collection slices; String and collection slices; String and collection slices; String and collection slices.
  - URL: https://doc.rust-lang.org/stable/book/ch04-03-slices.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-references-slices-and-lifetimes-S3 — The Rust Programming Language — 10.3 Validating References with Lifetimes** — Lifetime annotations and reference validity; Lifetime annotations and reference validity; Lifetime annotations and reference validity; Lifetime annotations and reference validity.
  - URL: https://doc.rust-lang.org/stable/book/ch10-03-lifetime-syntax.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Structs, enums and pattern matching
**Topic:** `structs-enums-and-pattern-matching`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-structs-enums-and-pattern-matching-C1** — The enum makes impossible combinations harder to represent: a tracking identifier exists only for the InTransit variant, and a failure reason exists only for Failed.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-structs-enums-and-pattern-matching-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-structs-enums-and-pattern-matching-C2** — Matching on `&DeliveryState` borrows the value; matching by value may move fields depending on the pattern.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-structs-enums-and-pattern-matching-S2, rust-structs-enums-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-structs-enums-and-pattern-matching-C3** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-structs-enums-and-pattern-matching-S2, rust-structs-enums-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-structs-enums-and-pattern-matching-C4** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-structs-enums-and-pattern-matching-S1, rust-structs-enums-and-pattern-matching-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-structs-enums-and-pattern-matching-C5** — Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-structs-enums-and-pattern-matching-S2, rust-structs-enums-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-structs-enums-and-pattern-matching-S1 — The Rust Programming Language — 5.1 Defining and Instantiating Structs** — Struct data types and fields; Struct data types and fields; Struct data types and fields; Struct data types and fields.
  - URL: https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-structs-enums-and-pattern-matching-S2 — The Rust Programming Language — 6.2 The match Control Flow Construct** — Enum matching and exhaustive control flow; Enum matching and exhaustive control flow; Enum matching and exhaustive control flow; Enum matching and exhaustive control flow.
  - URL: https://doc.rust-lang.org/stable/book/ch06-02-match.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Traits, generics and trait bounds
**Topic:** `traits-generics-and-trait-bounds`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-traits-generics-and-trait-bounds-C1** — The generic `report` function is statically dispatched for each concrete `T` and requires only the Score capability.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-traits-generics-and-trait-bounds-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-traits-generics-and-trait-bounds-C2** — The implementation guards the zero-total boundary and uses saturating multiplication to avoid integer wraparound.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-traits-generics-and-trait-bounds-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-traits-generics-and-trait-bounds-C3** — That policy is illustrative; production scoring should also define whether correct may exceed total and whether integer rounding is acceptable.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-traits-generics-and-trait-bounds-S1, rust-traits-generics-and-trait-bounds-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-traits-generics-and-trait-bounds-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-traits-generics-and-trait-bounds-S2, rust-traits-generics-and-trait-bounds-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-traits-generics-and-trait-bounds-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-traits-generics-and-trait-bounds-S1, rust-traits-generics-and-trait-bounds-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **rust-traits-generics-and-trait-bounds-S1 — The Rust Programming Language — 10.1 Generic Data Types** — Generic types, functions and methods; Generic types, functions and methods; Generic types, functions and methods; Generic types, functions and methods.
  - URL: https://doc.rust-lang.org/stable/book/ch10-01-syntax.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-traits-generics-and-trait-bounds-S2 — The Rust Programming Language — 10.2 Traits** — Trait definitions, implementations and trait bounds; Trait definitions, implementations and trait bounds; Trait definitions, implementations and trait bounds; Trait definitions, implementations and trait bounds.
  - URL: https://doc.rust-lang.org/stable/book/ch10-02-traits.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Error handling: Result, Option and ?
**Topic:** `error-handling-result-option-and`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-error-handling-result-option-and-C1** — `parse` can fail because input is malformed or out of range; the explicit zero check enforces a domain rule not represented by the u16 type.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-error-handling-result-option-and-S1, rust-error-handling-result-option-and-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-error-handling-result-option-and-C2** — The function returns a descriptive error and the caller chooses the presentation channel.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-error-handling-result-option-and-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-error-handling-result-option-and-C3** — A richer application may define an error enum and implement `Display`/`Error`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-error-handling-result-option-and-S1, rust-error-handling-result-option-and-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-error-handling-result-option-and-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-error-handling-result-option-and-S2, rust-error-handling-result-option-and-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-error-handling-result-option-and-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-error-handling-result-option-and-S1, rust-error-handling-result-option-and-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **rust-error-handling-result-option-and-S1 — The Rust Programming Language — 9.2 Recoverable Errors with Result** — Result, propagation and recovery; Result, propagation and recovery; Result, propagation and recovery; Result, propagation and recovery.
  - URL: https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-error-handling-result-option-and-S2 — The Rust Programming Language — 6.1 Defining an Enum** — Option enum and enum-based modeling; Option enum and enum-based modeling; Option enum and enum-based modeling; Option enum and enum-based modeling.
  - URL: https://doc.rust-lang.org/stable/book/ch06-01-defining-an-enum.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Collections, iterators and closures
**Topic:** `collections-iterators-and-closures`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-collections-iterators-and-closures-C1** — This uses BTreeMap because ordered keys are useful for deterministic output.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-collections-iterators-and-closures-S1, rust-collections-iterators-and-closures-S2, rust-collections-iterators-and-closures-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-collections-iterators-and-closures-C2** — The iterator borrows map entries; collecting owned names creates a separate result.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-collections-iterators-and-closures-S2, rust-collections-iterators-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-collections-iterators-and-closures-C3** — Mutation while references into a collection are live is constrained by borrowing rules; restructure the operation or collect keys/values first when appropriate.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-collections-iterators-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-collections-iterators-and-closures-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-collections-iterators-and-closures-S3, rust-collections-iterators-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-collections-iterators-and-closures-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-collections-iterators-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-collections-iterators-and-closures-S1 — The Rust Programming Language — 8.1 Vectors** — Vector collection and ownership behavior; Vector collection and ownership behavior; Vector collection and ownership behavior; Vector collection and ownership behavior.
  - URL: https://doc.rust-lang.org/stable/book/ch08-01-vectors.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **rust-collections-iterators-and-closures-S2 — The Rust Programming Language — 13.2 Iterators** — Iterator adapters and consumption; Iterator adapters and consumption; Iterator adapters and consumption; Iterator adapters and consumption.
  - URL: https://doc.rust-lang.org/stable/book/ch13-02-iterators.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-collections-iterators-and-closures-S3 — The Rust Programming Language — 13.1 Closures** — Closures and capture behavior; Closures and capture behavior; Closures and capture behavior; Closures and capture behavior.
  - URL: https://doc.rust-lang.org/stable/book/ch13-01-closures.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Modules, crates and visibility
**Topic:** `modules-crates-and-visibility`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-modules-crates-and-visibility-C1** — Callers must use the constructor and accessor, allowing the module to add validation later without exposing representation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-modules-crates-and-visibility-S2, rust-modules-crates-and-visibility-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-modules-crates-and-visibility-C2** — In a multi-file crate, `mod billing;` declares a module whose source is placed in the corresponding file or directory.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-modules-crates-and-visibility-S1, rust-modules-crates-and-visibility-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-modules-crates-and-visibility-C3** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-modules-crates-and-visibility-S1, rust-modules-crates-and-visibility-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-modules-crates-and-visibility-C4** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-modules-crates-and-visibility-S1, rust-modules-crates-and-visibility-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-modules-crates-and-visibility-C5** — Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-modules-crates-and-visibility-S1, rust-modules-crates-and-visibility-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-modules-crates-and-visibility-S1 — The Rust Programming Language — 7.1 Packages and Crates** — Packages, crates and Cargo conventions; Packages, crates and Cargo conventions; Packages, crates and Cargo conventions; Packages, crates and Cargo conventions.
  - URL: https://doc.rust-lang.org/stable/book/ch07-01-packages-and-crates.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-modules-crates-and-visibility-S2 — The Rust Programming Language — 7.2 Modules** — Module tree, scope and privacy; Module tree, scope and privacy; Module tree, scope and privacy; Module tree, scope and privacy.
  - URL: https://doc.rust-lang.org/stable/book/ch07-02-defining-modules-to-control-scope-and-privacy.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Concurrency, Send and Sync
**Topic:** `concurrency-send-and-sync`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-concurrency-send-and-sync-C1** — Arc shares ownership across threads; Mutex serializes access to the counter.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-concurrency-send-and-sync-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-concurrency-send-and-sync-C2** — The example uses a single lock and therefore avoids lock-order cycles, but production code must define poison recovery, timeout/cancellation behavior, contention and shutdown policy.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-concurrency-send-and-sync-S1, rust-concurrency-send-and-sync-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-concurrency-send-and-sync-C3** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-concurrency-send-and-sync-S2, rust-concurrency-send-and-sync-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-concurrency-send-and-sync-C4** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-concurrency-send-and-sync-S1, rust-concurrency-send-and-sync-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-concurrency-send-and-sync-C5** — Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-concurrency-send-and-sync-S1, rust-concurrency-send-and-sync-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-concurrency-send-and-sync-S1 — The Rust Programming Language — 16 Fearless Concurrency** — Threads, message passing and shared-state concurrency; Threads, message passing and shared-state concurrency; Threads, message passing and shared-state concurrency; Threads, message passing and shared-state concurrency.
  - URL: https://doc.rust-lang.org/stable/book/ch16-00-concurrency.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-concurrency-send-and-sync-S2 — The Rust Programming Language — 16.4 Send and Sync** — Send and Sync marker traits; exact subsection listed in the official Book TOC; Send and Sync marker traits; exact subsection listed in the official Book TOC; Send and Sync marker traits; exact subsection listed in the official Book TOC; Send and Sync marker traits; exact subsection listed in the official Book TOC.
  - URL: https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-sync-and-send.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Unsafe Rust and FFI boundaries
**Topic:** `unsafe-rust-and-ffi-boundaries`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-unsafe-rust-and-ffi-boundaries-C1** — This deliberately narrow example demonstrates a raw write, not a complete FFI boundary.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-unsafe-rust-and-ffi-boundaries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-unsafe-rust-and-ffi-boundaries-C2** — The unsafe function contract still requires the caller to guarantee that the pointer is valid for writing for the duration of the operation and that aliasing rules are respected.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-unsafe-rust-and-ffi-boundaries-S1, rust-unsafe-rust-and-ffi-boundaries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-unsafe-rust-and-ffi-boundaries-C3** — `NonNull` only encodes non-nullness; it does not prove allocation validity.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-unsafe-rust-and-ffi-boundaries-S1, rust-unsafe-rust-and-ffi-boundaries-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **rust-unsafe-rust-and-ffi-boundaries-C4** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-unsafe-rust-and-ffi-boundaries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-unsafe-rust-and-ffi-boundaries-C5** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: rust-unsafe-rust-and-ffi-boundaries-S1, rust-unsafe-rust-and-ffi-boundaries-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **rust-unsafe-rust-and-ffi-boundaries-S1 — The Rust Programming Language — 20.1 Unsafe Rust** — Unsafe superpowers and unsafe blocks/functions; Unsafe superpowers and unsafe blocks/functions; Unsafe superpowers and unsafe blocks/functions; Unsafe superpowers and unsafe blocks/functions.
  - URL: https://doc.rust-lang.org/stable/book/ch20-01-unsafe-rust.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-unsafe-rust-and-ffi-boundaries-S2 — The Rustonomicon — FFI** — Foreign-function interface and safety boundary obligations; Foreign-function interface and safety boundary obligations; Foreign-function interface and safety boundary obligations; Foreign-function interface and safety boundary obligations.
  - URL: https://doc.rust-lang.org/nomicon/ffi.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Rust — Macros, async Rust and performance
**Topic:** `macros-async-rust-and-performance`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.

### Claim-to-source findings
- **rust-macros-async-rust-and-performance-C1** — The async function creates a future; this binary intentionally does not poll it, so it does not demonstrate completed asynchronous execution.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-macros-async-rust-and-performance-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-macros-async-rust-and-performance-C2** — To run async work, add a selected executor and pin its version, then test cancellation, errors and shutdown.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-macros-async-rust-and-performance-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-macros-async-rust-and-performance-C3** — The official stable Rust Book snapshot available on 2026-11-15 identifies Rust 1.98.0+ as its assumed toolchain; the Rust release team announced Rust 1.100.0 on 2026-11-12.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-macros-async-rust-and-performance-S3, rust-macros-async-rust-and-performance-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-macros-async-rust-and-performance-C4** — These are documentation/release reference points, not evidence that this environment has either compiler.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-macros-async-rust-and-performance-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **rust-macros-async-rust-and-performance-C5** — Stable language guarantees, standard-library API behavior, compiler implementation details and executor/platform behavior must not be conflated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: rust-macros-async-rust-and-performance-S3, rust-macros-async-rust-and-performance-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **rust-macros-async-rust-and-performance-S1 — The Rust Programming Language — 20.5 Macros** — Declarative and procedural macro concepts as covered in the Book; Declarative and procedural macro concepts as covered in the Book; Declarative and procedural macro concepts as covered in the Book; Declarative and procedural macro concepts as covered in the Book.
  - URL: https://doc.rust-lang.org/stable/book/ch20-05-macros.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-macros-async-rust-and-performance-S2 — The Rust Programming Language — 17.1 Futures and Async Syntax** — Futures, async/await and executor distinction; exact subsection appears in the current Book TOC; Futures, async/await and executor distinction; exact subsection appears in the current Book TOC; Futures, async/await and executor distinction; exact subsection appears in the current Book TOC; Futures, async/await and executor distinction; exact subsection appears in the current Book TOC.
  - URL: https://doc.rust-lang.org/stable/book/ch17-01-futures-and-syntax.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **rust-macros-async-rust-and-performance-S3 — The Rust Programming Language — 14.1 Release Profiles** — Cargo build profiles and optimization settings; Cargo build profiles and optimization settings; Cargo build profiles and optimization settings; Cargo build profiles and optimization settings.
  - URL: https://doc.rust-lang.org/stable/book/ch14-01-release-profiles.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Toolchain, syntax and Kotlin project model
**Topic:** `toolchain-syntax-and-kotlin-project-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-toolchain-syntax-and-kotlin-project-model-C1** — Kotlin code is compiled for a target platform through a compiler and build tool.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-toolchain-syntax-and-kotlin-project-model-S4, kotlin-toolchain-syntax-and-kotlin-project-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-toolchain-syntax-and-kotlin-project-model-C2** — The language version, API version, compiler plugin, JDK, JVM target and Gradle version are separate compatibility dimensions.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-toolchain-syntax-and-kotlin-project-model-S4, kotlin-toolchain-syntax-and-kotlin-project-model-S5
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-toolchain-syntax-and-kotlin-project-model-C3** — Reproducible builds require pinned toolchains and dependency versions rather than relying on whatever is installed globally.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-toolchain-syntax-and-kotlin-project-model-S4, kotlin-toolchain-syntax-and-kotlin-project-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-toolchain-syntax-and-kotlin-project-model-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-toolchain-syntax-and-kotlin-project-model-S1, kotlin-toolchain-syntax-and-kotlin-project-model-S2, kotlin-toolchain-syntax-and-kotlin-project-model-S3, kotlin-toolchain-syntax-and-kotlin-project-model-S4, kotlin-toolchain-syntax-and-kotlin-project-model-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-toolchain-syntax-and-kotlin-project-model-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-toolchain-syntax-and-kotlin-project-model-S4, kotlin-toolchain-syntax-and-kotlin-project-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-toolchain-syntax-and-kotlin-project-model-S1 — Kotlin — Getting started** — Installation and project entry points; Installation and project entry points; Installation and project entry points; Installation and project entry points.
  - URL: https://kotlinlang.org/docs/getting-started.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-toolchain-syntax-and-kotlin-project-model-S2 — Kotlin — Basic syntax** — Program structure, packages, main function and basic declarations; Program structure, packages, main function and basic declarations; Program structure, packages, main function and basic declarations; Program structure, packages, main function and basic declarations.
  - URL: https://kotlinlang.org/docs/basic-syntax.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **kotlin-toolchain-syntax-and-kotlin-project-model-S3 — Kotlin Gradle configuration** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/gradle-configure-project.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-toolchain-syntax-and-kotlin-project-model-S4 — Kotlin compiler options** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/compiler-reference.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-toolchain-syntax-and-kotlin-project-model-S5 — Gradle wrapper** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://docs.gradle.org/current/userguide/gradle_wrapper.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Variables, types, operators and control flow
**Topic:** `variables-types-operators-and-control-flow`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-variables-types-operators-and-control-flow-C1** — Kotlin declarations distinguish reassignment from rebinding: `val` exposes a read-only reference while `var` permits assignment.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-variables-types-operators-and-control-flow-S4, kotlin-variables-types-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-variables-types-operators-and-control-flow-C2** — Numeric conversions are explicit, Boolean conditions are not implicitly truthy, and `if`/`when`/loops are expressions or structured statements with defined result behavior.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-variables-types-operators-and-control-flow-S3, kotlin-variables-types-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-variables-types-operators-and-control-flow-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-variables-types-operators-and-control-flow-S1, kotlin-variables-types-operators-and-control-flow-S2, kotlin-variables-types-operators-and-control-flow-S3, kotlin-variables-types-operators-and-control-flow-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-variables-types-operators-and-control-flow-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-variables-types-operators-and-control-flow-S4, kotlin-variables-types-operators-and-control-flow-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-variables-types-operators-and-control-flow-C5** — declaration semantics, numeric types and conversions, ranges, equality, precedence, `if`, `when`, `for`, `while`, labels and loop control.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-variables-types-operators-and-control-flow-S1, kotlin-variables-types-operators-and-control-flow-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-variables-types-operators-and-control-flow-S1 — Kotlin — Types overview** — Basic types, numbers, booleans, characters, strings and arrays; Basic types, numbers, booleans, characters, strings and arrays; Basic types, numbers, booleans, characters, strings and arrays; Basic types, numbers, booleans, characters, strings and arrays.
  - URL: https://kotlinlang.org/docs/types-overview.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-variables-types-operators-and-control-flow-S2 — Kotlin basic types** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/basic-types.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-variables-types-operators-and-control-flow-S3 — Kotlin control flow / Kotlin control flow / Kotlin control flow / Kotlin — Control flow** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Conditions, loops and ranges.
  - URL: https://kotlinlang.org/docs/control-flow.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-variables-types-operators-and-control-flow-S4 — Kotlin coding conventions** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/coding-conventions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Functions, default arguments and lambdas
**Topic:** `functions-default-arguments-and-lambdas`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-functions-default-arguments-and-lambdas-C1** — Kotlin functions have explicit parameter and return types where needed, support named and default arguments, and can be passed as values through function types.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-functions-default-arguments-and-lambdas-S1, kotlin-functions-default-arguments-and-lambdas-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-functions-default-arguments-and-lambdas-C2** — Inline functions can affect allocation and non-local control flow, so their contracts deserve separate attention from ordinary function calls.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-functions-default-arguments-and-lambdas-S3, kotlin-functions-default-arguments-and-lambdas-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-functions-default-arguments-and-lambdas-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-functions-default-arguments-and-lambdas-S1, kotlin-functions-default-arguments-and-lambdas-S2, kotlin-functions-default-arguments-and-lambdas-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-functions-default-arguments-and-lambdas-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-functions-default-arguments-and-lambdas-S3, kotlin-functions-default-arguments-and-lambdas-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-functions-default-arguments-and-lambdas-C5** — function declarations, expression bodies, named/default/vararg arguments, function types, higher-order functions, lambda syntax, receiver lambdas, closures and inline/noinline/crossinline.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-functions-default-arguments-and-lambdas-S2, kotlin-functions-default-arguments-and-lambdas-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-functions-default-arguments-and-lambdas-S1 — Kotlin functions / Kotlin functions / Kotlin functions / Kotlin — Functions** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Function declarations, parameters, default/named arguments and return types.
  - URL: https://kotlinlang.org/docs/functions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-functions-default-arguments-and-lambdas-S2 — Kotlin lambdas and higher-order functions / Kotlin lambdas and higher-order functions / Kotlin lambdas and higher-order functions / Kotlin — Lambdas** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Lambda expressions and higher-order functions.
  - URL: https://kotlinlang.org/docs/lambdas.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-functions-default-arguments-and-lambdas-S3 — Kotlin inline functions** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/inline-functions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Null safety and type checks
**Topic:** `null-safety-and-type-checks`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-null-safety-and-type-checks-C1** — Safe calls, Elvis expressions, explicit checks and smart casts make absence visible in the type flow.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-null-safety-and-type-checks-S1, kotlin-null-safety-and-type-checks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-null-safety-and-type-checks-C2** — The compiler can prove safety only within the facts it can track; mutable properties, custom getters, concurrency and Java platform types can invalidate assumptions at interop boundaries.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-null-safety-and-type-checks-S1, kotlin-null-safety-and-type-checks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-null-safety-and-type-checks-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-null-safety-and-type-checks-S1, kotlin-null-safety-and-type-checks-S2, kotlin-null-safety-and-type-checks-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-null-safety-and-type-checks-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-null-safety-and-type-checks-S3, kotlin-null-safety-and-type-checks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-null-safety-and-type-checks-C5** — nullable types, safe calls, Elvis operator, `!!`, smart casts, `is`/`!is`, safe casts `as?`, platform types and Java interop nullability.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-null-safety-and-type-checks-S1, kotlin-null-safety-and-type-checks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-null-safety-and-type-checks-S1 — Kotlin null safety / Kotlin null safety / Kotlin null safety / Kotlin — Null safety** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Nullable types, safe calls, Elvis operator and smart casts.
  - URL: https://kotlinlang.org/docs/null-safety.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-null-safety-and-type-checks-S2 — Kotlin type checks and casts / Kotlin type checks and casts / Kotlin type checks and casts / Kotlin — Type checks and casts** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; is checks, smart casts and explicit casts.
  - URL: https://kotlinlang.org/docs/typecasts.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-null-safety-and-type-checks-S3 — Kotlin Java interoperability** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/java-interop.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## Kotlin — Classes, objects, data classes and inheritance
**Topic:** `classes-objects-data-classes-and-inheritance`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-classes-objects-data-classes-and-inheritance-C1** — Kotlin classes define state and behavior through primary/secondary constructors, properties and member functions.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-classes-objects-data-classes-and-inheritance-S1, kotlin-classes-objects-data-classes-and-inheritance-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-classes-objects-data-classes-and-inheritance-C2** — Inheritance is opt-in (`open`), while interfaces support contracts and default implementations.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-classes-objects-data-classes-and-inheritance-S4, kotlin-classes-objects-data-classes-and-inheritance-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-classes-objects-data-classes-and-inheritance-C3** — Data classes generate value-oriented methods from primary-constructor properties; `copy` is shallow and does not make referenced mutable objects immutable.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-classes-objects-data-classes-and-inheritance-S1, kotlin-classes-objects-data-classes-and-inheritance-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-classes-objects-data-classes-and-inheritance-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-classes-objects-data-classes-and-inheritance-S1, kotlin-classes-objects-data-classes-and-inheritance-S2, kotlin-classes-objects-data-classes-and-inheritance-S3, kotlin-classes-objects-data-classes-and-inheritance-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-classes-objects-data-classes-and-inheritance-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-classes-objects-data-classes-and-inheritance-S4, kotlin-classes-objects-data-classes-and-inheritance-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-classes-objects-data-classes-and-inheritance-S1 — Kotlin classes / Kotlin classes / Kotlin classes / Kotlin — Classes** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Classes, constructors, properties, inheritance and data classes.
  - URL: https://kotlinlang.org/docs/classes.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **kotlin-classes-objects-data-classes-and-inheritance-S2 — Kotlin inheritance / Kotlin inheritance / Kotlin inheritance / Kotlin — Inheritance** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Base classes, overriding and inheritance constraints.
  - URL: https://kotlinlang.org/docs/inheritance.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-classes-objects-data-classes-and-inheritance-S3 — Kotlin data classes** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/data-classes.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-classes-objects-data-classes-and-inheritance-S4 — Kotlin interfaces** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/interfaces.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`

## Kotlin — Interfaces, delegation and sealed hierarchies
**Topic:** `interfaces-delegation-and-sealed-hierarchies`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-interfaces-delegation-and-sealed-hierarchies-C1** — Interfaces describe capabilities without requiring a shared class hierarchy.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-interfaces-delegation-and-sealed-hierarchies-S3, kotlin-interfaces-delegation-and-sealed-hierarchies-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-interfaces-delegation-and-sealed-hierarchies-C2** — Kotlin delegation forwards an interface implementation to another object and can reduce boilerplate, but it does not automatically define lifecycle or thread-safety policy.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-interfaces-delegation-and-sealed-hierarchies-S3, kotlin-interfaces-delegation-and-sealed-hierarchies-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-interfaces-delegation-and-sealed-hierarchies-C3** — Sealed classes and interfaces constrain direct subtype declarations and enable exhaustive `when` handling for closed result models.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-interfaces-delegation-and-sealed-hierarchies-S2, kotlin-interfaces-delegation-and-sealed-hierarchies-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-interfaces-delegation-and-sealed-hierarchies-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-interfaces-delegation-and-sealed-hierarchies-S1, kotlin-interfaces-delegation-and-sealed-hierarchies-S2, kotlin-interfaces-delegation-and-sealed-hierarchies-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-interfaces-delegation-and-sealed-hierarchies-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-interfaces-delegation-and-sealed-hierarchies-S1, kotlin-interfaces-delegation-and-sealed-hierarchies-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-interfaces-delegation-and-sealed-hierarchies-S1 — Kotlin interfaces / Kotlin interfaces / Kotlin interfaces / Kotlin — Interfaces** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Interface contracts and implementations.
  - URL: https://kotlinlang.org/docs/interfaces.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-interfaces-delegation-and-sealed-hierarchies-S2 — Kotlin sealed classes and interfaces / Kotlin sealed classes and interfaces / Kotlin sealed classes and interfaces / Kotlin — Sealed classes and interfaces** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Closed hierarchies and exhaustive when expressions.
  - URL: https://kotlinlang.org/docs/sealed-classes.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-interfaces-delegation-and-sealed-hierarchies-S3 — Kotlin delegation / Kotlin delegation / Kotlin delegation / Kotlin — Delegation** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Delegation by interface and class delegation.
  - URL: https://kotlinlang.org/docs/delegation.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Collections, sequences and higher-order functions
**Topic:** `collections-sequences-and-higher-order-functions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-collections-sequences-and-higher-order-functions-C1** — Kotlin collection interfaces distinguish read-only access from mutable operations, but read-only does not imply deep immutability or thread safety.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-collections-sequences-and-higher-order-functions-S2, kotlin-collections-sequences-and-higher-order-functions-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-collections-sequences-and-higher-order-functions-C2** — Eager collection operators generally materialize intermediate results; sequences can defer work and reduce intermediate allocations but may add iterator/lambda overhead.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-collections-sequences-and-higher-order-functions-S4, kotlin-collections-sequences-and-higher-order-functions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-collections-sequences-and-higher-order-functions-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-collections-sequences-and-higher-order-functions-S1, kotlin-collections-sequences-and-higher-order-functions-S2, kotlin-collections-sequences-and-higher-order-functions-S3, kotlin-collections-sequences-and-higher-order-functions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-collections-sequences-and-higher-order-functions-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-collections-sequences-and-higher-order-functions-S1, kotlin-collections-sequences-and-higher-order-functions-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-collections-sequences-and-higher-order-functions-C5** — List/Set/Map interfaces, mutable variants, equality and ordering, transformations, filtering, grouping, aggregation, iterators, sequences, lazy pipelines and collection complexity.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-collections-sequences-and-higher-order-functions-S4, kotlin-collections-sequences-and-higher-order-functions-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-collections-sequences-and-higher-order-functions-S1 — Kotlin — Scope functions** — let, run, with, apply and also; let, run, with, apply and also; let, run, with, apply and also; let, run, with, apply and also.
  - URL: https://kotlinlang.org/docs/scope-functions.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-collections-sequences-and-higher-order-functions-S2 — Kotlin collections overview / Kotlin collections overview / Kotlin collections overview / Kotlin — Collections overview** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Collection interfaces and read-only/mutable behavior.
  - URL: https://kotlinlang.org/docs/collections-overview.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-collections-sequences-and-higher-order-functions-S3 — Kotlin collection operations** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/collection-operations.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-collections-sequences-and-higher-order-functions-S4 — Kotlin sequences / Kotlin sequences / Kotlin sequences / Kotlin — Sequences** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Lazy sequence operations and evaluation.
  - URL: https://kotlinlang.org/docs/sequences.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Generics, variance and type erasure
**Topic:** `generics-variance-and-type-erasure`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-generics-variance-and-type-erasure-C1** — Declaration-site variance (`out`/`in`) and use-site projections control safe substitutability, while bounds constrain admissible type arguments.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-generics-variance-and-type-erasure-S2, kotlin-generics-variance-and-type-erasure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-generics-variance-and-type-erasure-C2** — On the JVM, generic arguments are generally erased at runtime; reified type parameters are available only in inline functions and do not restore arbitrary nested generic type information.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-generics-variance-and-type-erasure-S1, kotlin-generics-variance-and-type-erasure-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-generics-variance-and-type-erasure-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-generics-variance-and-type-erasure-S1, kotlin-generics-variance-and-type-erasure-S2, kotlin-generics-variance-and-type-erasure-S3, kotlin-generics-variance-and-type-erasure-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-generics-variance-and-type-erasure-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-generics-variance-and-type-erasure-S4, kotlin-generics-variance-and-type-erasure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-generics-variance-and-type-erasure-C5** — generic functions/classes, upper bounds, variance positions, declaration-site and use-site variance, star projections, type erasure, unchecked casts and reified inline parameters.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-generics-variance-and-type-erasure-S2, kotlin-generics-variance-and-type-erasure-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-generics-variance-and-type-erasure-S1 — Kotlin — Java interoperability** — JVM interoperability context for generic declarations and runtime type behavior; JVM interoperability context for generic declarations and runtime type behavior; JVM interoperability context for generic declarations and runtime type behavior; JVM interoperability context for generic declarations and runtime type behavior.
  - URL: https://kotlinlang.org/docs/java-interop.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-generics-variance-and-type-erasure-S2 — Kotlin generics / Kotlin generics / Kotlin generics / Kotlin — Generics** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Type parameters, variance, declaration-site/use-site projections and type erasure.
  - URL: https://kotlinlang.org/docs/generics.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-generics-variance-and-type-erasure-S3 — Kotlin type checks and casts** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/typecasts.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-generics-variance-and-type-erasure-S4 — Kotlin inline functions** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/inline-functions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Exceptions, scope functions and DSLs
**Topic:** `exceptions-scope-functions-and-dsls`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-exceptions-scope-functions-and-dsls-C1** — Kotlin exceptions are unchecked at the language level: callers are not forced to catch or declare them.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-exceptions-scope-functions-and-dsls-S1, kotlin-exceptions-scope-functions-and-dsls-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-exceptions-scope-functions-and-dsls-C2** — Scope functions (`let`, `run`, `with`, `apply`, `also`) differ by receiver/argument and return value; DSLs use lambdas with receivers and should make receiver scope and evaluation order understandable.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-exceptions-scope-functions-and-dsls-S2, kotlin-exceptions-scope-functions-and-dsls-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-exceptions-scope-functions-and-dsls-C3** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-exceptions-scope-functions-and-dsls-S1, kotlin-exceptions-scope-functions-and-dsls-S2, kotlin-exceptions-scope-functions-and-dsls-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-exceptions-scope-functions-and-dsls-C4** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-exceptions-scope-functions-and-dsls-S2, kotlin-exceptions-scope-functions-and-dsls-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-exceptions-scope-functions-and-dsls-C5** — throw/try/catch/finally, exception taxonomy, `Result`, scope-function receiver and return semantics, contracts, lambdas with receivers, builders and DSL readability.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-exceptions-scope-functions-and-dsls-S2, kotlin-exceptions-scope-functions-and-dsls-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-exceptions-scope-functions-and-dsls-S1 — Kotlin exceptions / Kotlin exceptions / Kotlin exceptions / Kotlin — Exceptions** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Exception hierarchy, throw and try expressions.
  - URL: https://kotlinlang.org/docs/exceptions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-exceptions-scope-functions-and-dsls-S2 — Kotlin scope functions** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/scope-functions.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-exceptions-scope-functions-and-dsls-S3 — Kotlin type-safe builders / Kotlin type-safe builders / Kotlin type-safe builders / Kotlin — Type-safe builders** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Receivers and DSL-style builders.
  - URL: https://kotlinlang.org/docs/type-safe-builders.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Coroutines, cancellation and structured concurrency
**Topic:** `coroutines-cancellation-and-structured-concurrency`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-coroutines-cancellation-and-structured-concurrency-C1** — A coroutine is a suspendable computation, not a dedicated operating-system thread.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-coroutines-cancellation-and-structured-concurrency-S3, kotlin-coroutines-cancellation-and-structured-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-coroutines-cancellation-and-structured-concurrency-C2** — Suspending can free a thread while work waits; CPU-bound code still consumes execution capacity.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-coroutines-cancellation-and-structured-concurrency-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-coroutines-cancellation-and-structured-concurrency-C3** — Cancellation is cooperative, propagates through job hierarchies, and must not be swallowed accidentally.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-coroutines-cancellation-and-structured-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-coroutines-cancellation-and-structured-concurrency-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-coroutines-cancellation-and-structured-concurrency-S1, kotlin-coroutines-cancellation-and-structured-concurrency-S2, kotlin-coroutines-cancellation-and-structured-concurrency-S3, kotlin-coroutines-cancellation-and-structured-concurrency-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-coroutines-cancellation-and-structured-concurrency-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-coroutines-cancellation-and-structured-concurrency-S3, kotlin-coroutines-cancellation-and-structured-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-coroutines-cancellation-and-structured-concurrency-S1 — Kotlin coroutines basics / Kotlin coroutines basics / Kotlin coroutines basics / Kotlin — Coroutines basics** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Suspending functions, coroutine builders and structured concurrency.
  - URL: https://kotlinlang.org/docs/coroutines-basics.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-coroutines-cancellation-and-structured-concurrency-S2 — Kotlin coroutine cancellation and timeouts / Kotlin coroutine cancellation and timeouts / Kotlin coroutine cancellation and timeouts / Kotlin — Cancellation and timeouts** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Cooperative cancellation and timeout behavior.
  - URL: https://kotlinlang.org/docs/cancellation-and-timeouts.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-coroutines-cancellation-and-structured-concurrency-S3 — Kotlin coroutine exception handling** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/exception-handling.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-coroutines-cancellation-and-structured-concurrency-S4 — kotlinx.coroutines guide** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/coroutines-guide.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Java interoperability and JVM behavior
**Topic:** `java-interoperability-and-jvm-behavior`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-java-interoperability-and-jvm-behavior-C1** — Kotlin/JVM and Java can call each other, but their type and API models are not identical.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-java-interoperability-and-jvm-behavior-S1, kotlin-java-interoperability-and-jvm-behavior-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-java-interoperability-and-jvm-behavior-C2** — Java nullability often appears as flexible platform types; Kotlin properties and top-level declarations compile to JVM members with naming/annotation rules.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-java-interoperability-and-jvm-behavior-S1, kotlin-java-interoperability-and-jvm-behavior-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-java-interoperability-and-jvm-behavior-C3** — Binary compatibility, overload generation, checked exceptions and collection mutability must be considered at public boundaries.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-java-interoperability-and-jvm-behavior-S1, kotlin-java-interoperability-and-jvm-behavior-S2, kotlin-java-interoperability-and-jvm-behavior-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-java-interoperability-and-jvm-behavior-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-java-interoperability-and-jvm-behavior-S1, kotlin-java-interoperability-and-jvm-behavior-S2, kotlin-java-interoperability-and-jvm-behavior-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-java-interoperability-and-jvm-behavior-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-java-interoperability-and-jvm-behavior-S2, kotlin-java-interoperability-and-jvm-behavior-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-java-interoperability-and-jvm-behavior-S1 — Kotlin Java interoperability / Kotlin Java interoperability / Kotlin Java interoperability / Kotlin — Java interoperability** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Calling Java from Kotlin and JVM interop considerations.
  - URL: https://kotlinlang.org/docs/java-interop.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **kotlin-java-interoperability-and-jvm-behavior-S2 — Kotlin calling Java** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/java-interop.html#calling-java-from-kotlin
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-java-interoperability-and-jvm-behavior-S3 — Kotlin calling Kotlin from Java / Kotlin calling Kotlin from Java / Kotlin calling Kotlin from Java / Kotlin — Calling Kotlin from Java** — official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; official documentation selected for this topic; verify each claim against the exact relevant section; Java source interoperability with Kotlin declarations.
  - URL: https://kotlinlang.org/docs/java-to-kotlin-interop.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Kotlin — Multiplatform source sets and tooling
**Topic:** `multiplatform-source-sets-and-tooling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_CAVEAT_REQUIRED`  
**Source-family finding:** Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.

### Claim-to-source findings
- **kotlin-multiplatform-source-sets-and-tooling-C1** — Kotlin Multiplatform shares code through source sets that participate in one or more target compilations.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-multiplatform-source-sets-and-tooling-S1, kotlin-multiplatform-source-sets-and-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-multiplatform-source-sets-and-tooling-C2** — `commonMain` must use APIs available to every configured target; platform-specific APIs belong in target source sets.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-multiplatform-source-sets-and-tooling-S1, kotlin-multiplatform-source-sets-and-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **kotlin-multiplatform-source-sets-and-tooling-C3** — `expect`/`actual` declarations can bridge platform differences, but they add compilation and API consistency constraints.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-multiplatform-source-sets-and-tooling-S1, kotlin-multiplatform-source-sets-and-tooling-S2, kotlin-multiplatform-source-sets-and-tooling-S3, kotlin-multiplatform-source-sets-and-tooling-S4, kotlin-multiplatform-source-sets-and-tooling-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-multiplatform-source-sets-and-tooling-C4** — This reference is an engineering map, not a substitute for the language specification or platform documentation.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: kotlin-multiplatform-source-sets-and-tooling-S1, kotlin-multiplatform-source-sets-and-tooling-S2, kotlin-multiplatform-source-sets-and-tooling-S3, kotlin-multiplatform-source-sets-and-tooling-S4, kotlin-multiplatform-source-sets-and-tooling-S5
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **kotlin-multiplatform-source-sets-and-tooling-C5** — The project baseline is Kotlin 2.x; every verification report must pin the actual compiler and target rather than relying on this broad family label.
  - Disposition: `SUPPORT_WITH_SPEC_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: kotlin-multiplatform-source-sets-and-tooling-S1, kotlin-multiplatform-source-sets-and-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **kotlin-multiplatform-source-sets-and-tooling-S1 — Kotlin — Multiplatform overview** — Targets, source sets and multiplatform project structure; Targets, source sets and multiplatform project structure; Targets, source sets and multiplatform project structure; Targets, source sets and multiplatform project structure.
  - URL: https://kotlinlang.org/docs/multiplatform.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-multiplatform-source-sets-and-tooling-S2 — Kotlin — Multiplatform project structure** — Kotlin Multiplatform project and source-set structure; Kotlin Multiplatform project and source-set structure; Kotlin Multiplatform project and source-set structure; Kotlin Multiplatform project and source-set structure.
  - URL: https://kotlinlang.org/docs/multiplatform-discover-project.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-multiplatform-source-sets-and-tooling-S3 — Kotlin Multiplatform project structure** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-multiplatform-source-sets-and-tooling-S4 — Kotlin Multiplatform DSL** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **kotlin-multiplatform-source-sets-and-tooling-S5 — Kotlin Multiplatform setup** — official documentation selected for this topic; verify each claim against the exact relevant section
  - URL: https://kotlinlang.org/docs/multiplatform/multiplatform-setup.html
  - Record section: Source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Toolchain, packages and program structure
**Topic:** `toolchain-packages-and-program-structure`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-toolchain-packages-and-program-structure-C1** — The compiler, standard library, runtime, SDK and package manager are related but distinct parts of a Swift development environment.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-toolchain-packages-and-program-structure-S3, swift-toolchain-packages-and-program-structure-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-toolchain-packages-and-program-structure-C2** — `swift --version` reports the selected toolchain; the manifest tools-version sets the minimum SwiftPM manifest compatibility understood by the package.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-toolchain-packages-and-program-structure-S2, swift-toolchain-packages-and-program-structure-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-toolchain-packages-and-program-structure-C3** — A target platform and SDK affect which APIs and conditional branches are available.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-toolchain-packages-and-program-structure-S3, swift-toolchain-packages-and-program-structure-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-toolchain-packages-and-program-structure-C4** — Reproducible builds require these inputs to be recorded rather than inferred from a developer’s editor.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-toolchain-packages-and-program-structure-S3, swift-toolchain-packages-and-program-structure-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-toolchain-packages-and-program-structure-C5** — A Swift package normally has a Package.swift manifest and source under target-specific directories.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-toolchain-packages-and-program-structure-S3, swift-toolchain-packages-and-program-structure-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-toolchain-packages-and-program-structure-S1 — Swift.org — The Swift Programming Language** — Authoritative book overview: A Swift Tour, language guide and language reference; Authoritative book overview: A Swift Tour, language guide and language reference; Authoritative book overview: A Swift Tour, language guide and language reference; Authoritative book overview: A Swift Tour, language guide and language reference.
  - URL: https://www.swift.org/documentation/tspl/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **swift-toolchain-packages-and-program-structure-S2 — Swift Package Manager — Getting started** — Package manifest, targets and dependency workflow; confirm the tool version in the project; Package manifest, targets and dependency workflow; confirm the tool version in the project; Package manifest, targets and dependency workflow; confirm the tool version in the project; Package manifest, targets and dependency workflow; confirm the tool version in the project.
  - URL: https://docs.swift.org/swiftpm/documentation/packagemanager/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-toolchain-packages-and-program-structure-S3 — Swift Package Manager source repository** — Package manifest, package graph, targets and products
  - URL: https://github.com/swiftlang/swift-package-manager
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-toolchain-packages-and-program-structure-S4 — Swift Book source repository** — Official source repository for The Swift Programming Language book
  - URL: https://github.com/swiftlang/swift-book
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Constants, variables and basic types
**Topic:** `constants-variables-and-basic-types`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-constants-variables-and-basic-types-C1** — Type inference derives a concrete type from the initializer, but inference does not make a value dynamically typed.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-constants-variables-and-basic-types-S3, swift-constants-variables-and-basic-types-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-constants-variables-and-basic-types-C2** — Integer arithmetic is exact within the representable range and ordinary overflowing arithmetic traps in checked Swift operations; use reporting or wrapping operations only when their semantics are explicitly intended.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-constants-variables-and-basic-types-S2, swift-constants-variables-and-basic-types-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-constants-variables-and-basic-types-C3** — `Double` is binary floating point and cannot represent every decimal fraction exactly.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: swift-constants-variables-and-basic-types-S1, swift-constants-variables-and-basic-types-S2, swift-constants-variables-and-basic-types-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-constants-variables-and-basic-types-C4** — String interpolation creates a textual representation, not a validated wire format.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: swift-constants-variables-and-basic-types-S1, swift-constants-variables-and-basic-types-S2, swift-constants-variables-and-basic-types-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-constants-variables-and-basic-types-C5** — A cast such as `as?` is a runtime type check, while parsing text such as `Int(raw)` can fail and therefore returns an optional.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-constants-variables-and-basic-types-S3, swift-constants-variables-and-basic-types-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-constants-variables-and-basic-types-S1 — The Swift Programming Language — The Basics** — Constants, variables, type inference, basic types and optionals; Constants, variables, type inference, basic types and optionals; Constants, variables, type inference, basic types and optionals; Constants, variables, type inference, basic types and optionals.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-constants-variables-and-basic-types-S2 — The Swift Programming Language — Basic Operators** — Arithmetic, comparison, logical and overflow operators; Arithmetic, comparison, logical and overflow operators; Arithmetic, comparison, logical and overflow operators; Arithmetic, comparison, logical and overflow operators.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/basicoperators/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-constants-variables-and-basic-types-S3 — The Basics — official Swift book source** — Constants, variables, built-in types, type safety and inference
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED`

## Swift — Control flow, functions and closures
**Topic:** `control-flow-functions-and-closures`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-control-flow-functions-and-closures-C1** — A function packages behavior behind a typed input/output contract; external labels form part of the call-site API.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-control-flow-functions-and-closures-S5, swift-control-flow-functions-and-closures-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-control-flow-functions-and-closures-C2** — A closure is a value containing executable behavior and, when necessary, captured context.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-control-flow-functions-and-closures-S5, swift-control-flow-functions-and-closures-S6
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-control-flow-functions-and-closures-C3** — `map` transforms each element, `filter` selects elements, and `reduce` combines them; choose these by intent rather than compressing code into a clever chain.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: swift-control-flow-functions-and-closures-S1, swift-control-flow-functions-and-closures-S2, swift-control-flow-functions-and-closures-S3, swift-control-flow-functions-and-closures-S4, swift-control-flow-functions-and-closures-S5, swift-control-flow-functions-and-closures-S6
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-control-flow-functions-and-closures-C4** — A non-throwing function communicates failure only through its declared return shape or another documented effect.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-control-flow-functions-and-closures-S5, swift-control-flow-functions-and-closures-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-control-flow-functions-and-closures-C5** — A closure parameter may be nonescaping by default; APIs that retain or schedule a closure need an escaping contract.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-control-flow-functions-and-closures-S5, swift-control-flow-functions-and-closures-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-control-flow-functions-and-closures-S1 — The Swift Programming Language — Control Flow** — Conditional and loop control flow; Conditional and loop control flow; Conditional and loop control flow; Conditional and loop control flow.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/controlflow/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-control-flow-functions-and-closures-S2 — The Swift Programming Language — Functions** — Function declarations, parameters and return types; Function declarations, parameters and return types; Function declarations, parameters and return types; Function declarations, parameters and return types.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/functions/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-control-flow-functions-and-closures-S3 — The Swift Programming Language — Closures** — Closure expressions, capture lists and escaping closures; Closure expressions, capture lists and escaping closures; Closure expressions, capture lists and escaping closures; Closure expressions, capture lists and escaping closures.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/closures/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-control-flow-functions-and-closures-S4 — Control Flow — official Swift book source** — Branches, loops, early exits and defer
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ControlFlow.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED`
- **swift-control-flow-functions-and-closures-S5 — Functions — official Swift book source** — Function declarations, parameters, return values and throwing functions
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Functions.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-control-flow-functions-and-closures-S6 — Closures — official Swift book source** — Closure expressions, capture lists and escaping closures
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Closures.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Optionals and safe unwrapping
**Topic:** `optionals-and-safe-unwrapping`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-optionals-and-safe-unwrapping-C1** — It is not a nullable pointer in the C sense and it is not a promise that a value will eventually arrive.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-optionals-and-safe-unwrapping-S4, swift-optionals-and-safe-unwrapping-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-optionals-and-safe-unwrapping-C2** — Pattern matching, `if let`, `guard let`, optional chaining and nil coalescing make absence visible at the point where it is handled.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-optionals-and-safe-unwrapping-S2, swift-optionals-and-safe-unwrapping-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-optionals-and-safe-unwrapping-C3** — Optional chaining short-circuits when an intermediate optional is nil and produces an optional result.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-optionals-and-safe-unwrapping-S2, swift-optionals-and-safe-unwrapping-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-optionals-and-safe-unwrapping-C4** — Nil coalescing selects a fallback but can hide the difference between a missing value and a deliberately chosen default.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-optionals-and-safe-unwrapping-S2, swift-optionals-and-safe-unwrapping-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-optionals-and-safe-unwrapping-C5** — `guard` is useful when later code requires a value and an early exit makes the invariant clear.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-optionals-and-safe-unwrapping-S4, swift-optionals-and-safe-unwrapping-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-optionals-and-safe-unwrapping-S1 — The Swift Programming Language — The Basics** — Optional types and optional binding; Optional types and optional binding; Optional types and optional binding; Optional types and optional binding.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/thebasics/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-optionals-and-safe-unwrapping-S2 — The Swift Programming Language — Optional Chaining** — Safe member access through optional values and nil propagation; Safe member access through optional values and nil propagation; Safe member access through optional values and nil propagation; Safe member access through optional values and nil propagation.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/optionalchaining/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-optionals-and-safe-unwrapping-S3 — The Basics — official Swift book source** — Optional types and absence of values
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED`
- **swift-optionals-and-safe-unwrapping-S4 — Optional Chaining — official Swift book source** — Optional chaining and safe access through optional values
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OptionalChaining.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Structures, classes and enumerations
**Topic:** `structures-classes-and-enumerations`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-structures-classes-and-enumerations-C1** — A structure is a value type: assigning it to another variable gives that variable an independent value, subject to the type’s stored-property semantics.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-structures-classes-and-enumerations-S1, swift-structures-classes-and-enumerations-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-structures-classes-and-enumerations-C2** — A class instance has identity and reference semantics: multiple references can observe the same instance.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-structures-classes-and-enumerations-S3, swift-structures-classes-and-enumerations-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-structures-classes-and-enumerations-C3** — Enumerations model a closed set of alternatives and can carry associated data for each case.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-structures-classes-and-enumerations-S2, swift-structures-classes-and-enumerations-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-structures-classes-and-enumerations-C4** — Stored properties must be initialized before an instance is fully initialized.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-structures-classes-and-enumerations-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-structures-classes-and-enumerations-C5** — Memberwise initializers are synthesized in cases where the language rules permit; declaring custom initializers can change what initializers are available.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-structures-classes-and-enumerations-S2, swift-structures-classes-and-enumerations-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-structures-classes-and-enumerations-S1 — The Swift Programming Language — Structures and Classes** — Value types, reference types, properties, methods and initialization; Value types, reference types, properties, methods and initialization; Value types, reference types, properties, methods and initialization; Value types, reference types, properties, methods and initialization.
  - URL: https://docs.swift.org/swift-book/LanguageGuide/ClassesAndStructures.html
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-structures-classes-and-enumerations-S2 — The Swift Programming Language — Enumerations** — Enumeration cases and associated values; Enumeration cases and associated values; Enumeration cases and associated values; Enumeration cases and associated values.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/enumerations/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-structures-classes-and-enumerations-S3 — Classes and Structures — official Swift book source** — Value types, reference types, identity and inheritance
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-structures-classes-and-enumerations-S4 — Enumerations — official Swift book source** — Enumeration cases, associated values and pattern matching
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Enumerations.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Properties, methods and access control
**Topic:** `properties-methods-and-access-control`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-properties-methods-and-access-control-C1** — A property is part of the type’s state or interface; it is not necessarily a stored memory location.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-properties-methods-and-access-control-S5, swift-properties-methods-and-access-control-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-properties-methods-and-access-control-C2** — A mutating method on a value type explicitly signals that it may change `self` or its stored properties.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-properties-methods-and-access-control-S5, swift-properties-methods-and-access-control-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-properties-methods-and-access-control-C3** — Access control expresses the intended visibility boundary of declarations, with `private`, `fileprivate`, `internal`, `package` and `public`/`open` serving different scopes.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-properties-methods-and-access-control-S6, swift-properties-methods-and-access-control-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-properties-methods-and-access-control-C4** — A computed property should have stable, understandable getter semantics; a setter should preserve the same invariants as direct initialization.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-properties-methods-and-access-control-S4, swift-properties-methods-and-access-control-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-properties-methods-and-access-control-C5** — `private(set)` allows callers to read a property without mutating it through that property.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-properties-methods-and-access-control-S4, swift-properties-methods-and-access-control-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-properties-methods-and-access-control-S1 — The Swift Programming Language — Properties** — Stored/computed properties, observers and property wrappers where applicable; Stored/computed properties, observers and property wrappers where applicable; Stored/computed properties, observers and property wrappers where applicable; Stored/computed properties, observers and property wrappers where applicable.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/properties/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-properties-methods-and-access-control-S2 — The Swift Programming Language — Methods** — Instance/type methods and mutating methods; Instance/type methods and mutating methods; Instance/type methods and mutating methods; Instance/type methods and mutating methods.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/methods/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-properties-methods-and-access-control-S3 — The Swift Programming Language — Access Control** — Access levels and module boundaries; Access levels and module boundaries; Access levels and module boundaries; Access levels and module boundaries.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/accesscontrol/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-properties-methods-and-access-control-S4 — Properties — official Swift book source** — Stored and computed properties, observers and property wrappers
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Properties.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-properties-methods-and-access-control-S5 — Methods — official Swift book source** — Instance and type methods, mutating methods
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Methods.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-properties-methods-and-access-control-S6 — Access Control — official Swift book source** — Access levels and module boundaries
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Protocols, extensions and protocol-oriented design
**Topic:** `protocols-extensions-and-protocol-oriented-design`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-protocols-extensions-and-protocol-oriented-design-C1** — An extension can add functionality to an existing type or provide default implementations for protocol requirements.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-protocols-extensions-and-protocol-oriented-design-S2, swift-protocols-extensions-and-protocol-oriented-design-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-protocols-extensions-and-protocol-oriented-design-C2** — Protocol-oriented design composes capabilities instead of requiring every concept to live in an inheritance tree.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-protocols-extensions-and-protocol-oriented-design-S2, swift-protocols-extensions-and-protocol-oriented-design-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-protocols-extensions-and-protocol-oriented-design-C3** — A protocol extension method that is not a protocol requirement can be statically selected in generic contexts; this matters when a caller expects a conformer-specific implementation to override a default.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-protocols-extensions-and-protocol-oriented-design-S3, swift-protocols-extensions-and-protocol-oriented-design-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-protocols-extensions-and-protocol-oriented-design-C4** — A default implementation can satisfy a requirement, while a same-named method that is not declared as a requirement does not create dynamic override behavior merely because the conforming type declares it.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-protocols-extensions-and-protocol-oriented-design-S4, swift-protocols-extensions-and-protocol-oriented-design-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-protocols-extensions-and-protocol-oriented-design-C5** — Constrained extensions make operations available only when their generic constraints hold.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-protocols-extensions-and-protocol-oriented-design-S2, swift-protocols-extensions-and-protocol-oriented-design-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-protocols-extensions-and-protocol-oriented-design-S1 — The Swift Programming Language — Protocols** — Protocol requirements, conformance and extensions; Protocol requirements, conformance and extensions; Protocol requirements, conformance and extensions; Protocol requirements, conformance and extensions.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/protocols/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-protocols-extensions-and-protocol-oriented-design-S2 — The Swift Programming Language — Extensions** — Extensions and protocol conformance extensions; Extensions and protocol conformance extensions; Extensions and protocol conformance extensions; Extensions and protocol conformance extensions.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/extensions/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-protocols-extensions-and-protocol-oriented-design-S3 — Protocols — official Swift book source** — Protocol requirements, conformance and protocol extensions
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Protocols.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-protocols-extensions-and-protocol-oriented-design-S4 — Extensions — official Swift book source** — Extensions, computed properties, methods and conformance
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Generics, associated types and opaque types
**Topic:** `generics-associated-types-and-opaque-types`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-generics-associated-types-and-opaque-types-C1** — Generics parameterize code over types while retaining a concrete type relationship at compile time.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-generics-associated-types-and-opaque-types-S3, swift-generics-associated-types-and-opaque-types-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-generics-associated-types-and-opaque-types-C2** — An opaque result type (`some P`) hides the concrete type chosen by the implementation while preserving one underlying type identity for the declaration.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-generics-associated-types-and-opaque-types-S4, swift-generics-associated-types-and-opaque-types-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-generics-associated-types-and-opaque-types-C3** — An existential (`any P`) stores a value whose concrete conforming type can vary at runtime.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-generics-associated-types-and-opaque-types-S4, swift-generics-associated-types-and-opaque-types-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-generics-associated-types-and-opaque-types-C4** — A generic function can express relationships such as returning the same element type that it receives.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-generics-associated-types-and-opaque-types-S3, swift-generics-associated-types-and-opaque-types-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-generics-associated-types-and-opaque-types-C5** — Associated-type constraints can connect input and output types across a protocol.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-generics-associated-types-and-opaque-types-S3, swift-generics-associated-types-and-opaque-types-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-generics-associated-types-and-opaque-types-S1 — The Swift Programming Language — Generics** — Generic functions/types, constraints and associated types; Generic functions/types, constraints and associated types; Generic functions/types, constraints and associated types; Generic functions/types, constraints and associated types.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/generics/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-generics-associated-types-and-opaque-types-S2 — The Swift Programming Language — Opaque and Boxed Protocol Types** — Opaque result types and boxed protocol types; Opaque result types and boxed protocol types; Opaque result types and boxed protocol types; Opaque result types and boxed protocol types.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/opaquetypes/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-generics-associated-types-and-opaque-types-S3 — Generics — official Swift book source** — Generic functions/types, constraints and associated types
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Generics.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-generics-associated-types-and-opaque-types-S4 — Opaque Types — official Swift book source** — Opaque result types and type identity
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/OpaqueTypes.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Error handling and memory management
**Topic:** `error-handling-and-memory-management`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-error-handling-and-memory-management-C1** — Swift represents recoverable failure through thrown errors and values such as `Result`; absence is a separate concept represented by an optional.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-error-handling-and-memory-management-S4, swift-error-handling-and-memory-management-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-error-handling-and-memory-management-C2** — A strong cycle keeps every object in the cycle alive; `weak` breaks the strong ownership edge and becomes nil when the instance is deallocated.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-error-handling-and-memory-management-S5, swift-error-handling-and-memory-management-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-error-handling-and-memory-management-C3** — `unowned` is appropriate only when the referenced object is guaranteed to outlive the reference.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-error-handling-and-memory-management-S5, swift-error-handling-and-memory-management-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-error-handling-and-memory-management-C4** — A throwing function declares that it can transfer control to an error handler.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-error-handling-and-memory-management-S1, swift-error-handling-and-memory-management-S4
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-error-handling-and-memory-management-C5** — `try?` intentionally collapses an error to nil and therefore loses the specific failure; `try!` turns a thrown error into a trap.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-error-handling-and-memory-management-S4, swift-error-handling-and-memory-management-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-error-handling-and-memory-management-S1 — The Swift Programming Language — Error Handling** — Throwing, catching and propagating errors; Throwing, catching and propagating errors; Throwing, catching and propagating errors; Throwing, catching and propagating errors.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/errorhandling/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-error-handling-and-memory-management-S2 — The Swift Programming Language — Automatic Reference Counting** — Strong/weak/unowned references and reference cycles; Strong/weak/unowned references and reference cycles; Strong/weak/unowned references and reference cycles; Strong/weak/unowned references and reference cycles.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/automaticreferencecounting/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-error-handling-and-memory-management-S3 — The Swift Programming Language — Memory Safety** — Memory access exclusivity and overlapping accesses; Memory access exclusivity and overlapping accesses; Memory access exclusivity and overlapping accesses; Memory access exclusivity and overlapping accesses.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/memorysafety/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-error-handling-and-memory-management-S4 — Error Handling — official Swift book source** — Error values, throw/try/catch and propagation
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-error-handling-and-memory-management-S5 — Automatic Reference Counting — official Swift book source** — Reference counting, strong/weak/unowned references and cycles
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AutomaticReferenceCounting.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Concurrency: tasks, actors and isolation
**Topic:** `concurrency-tasks-actors-and-isolation`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-concurrency-tasks-actors-and-isolation-C1** — An asynchronous function can suspend; `await` marks a possible suspension point and does not itself promise parallel execution.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-concurrency-tasks-actors-and-isolation-S3, swift-concurrency-tasks-actors-and-isolation-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-concurrency-tasks-actors-and-isolation-C2** — A task represents asynchronous work and has a lifetime and cancellation state.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-concurrency-tasks-actors-and-isolation-S2, swift-concurrency-tasks-actors-and-isolation-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-concurrency-tasks-actors-and-isolation-C3** — Actors isolate mutable state so access to actor-isolated state is serialized, but actor reentrancy means another operation may run while an actor method is suspended.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-concurrency-tasks-actors-and-isolation-S3, swift-concurrency-tasks-actors-and-isolation-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-concurrency-tasks-actors-and-isolation-C4** — Cancellation is cooperative: setting a cancellation flag does not forcibly terminate arbitrary synchronous code.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-concurrency-tasks-actors-and-isolation-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-concurrency-tasks-actors-and-isolation-C5** — A child task’s cancellation and error behavior depend on the structured task construct used.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-concurrency-tasks-actors-and-isolation-S2, swift-concurrency-tasks-actors-and-isolation-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-concurrency-tasks-actors-and-isolation-S1 — The Swift Programming Language — Concurrency** — Tasks, async/await, actors and isolation concepts; Tasks, async/await, actors and isolation concepts; Tasks, async/await, actors and isolation concepts; Tasks, async/await, actors and isolation concepts.
  - URL: https://docs.swift.org/latest/documentation/the-swift-programming-language/concurrency/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **swift-concurrency-tasks-actors-and-isolation-S2 — Apple Developer Documentation — Task** — Task lifecycle, asynchronous work and cooperative cancellation; Task lifecycle, asynchronous work and cooperative cancellation; Task lifecycle, asynchronous work and cooperative cancellation; Task lifecycle, asynchronous work and cooperative cancellation.
  - URL: https://developer.apple.com/documentation/swift/task
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-concurrency-tasks-actors-and-isolation-S3 — Concurrency — official Swift book source** — Tasks, async/await, actors, isolation and structured concurrency
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Concurrency.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED`

## Swift — Ownership features and performance
**Topic:** `ownership-features-and-performance`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-ownership-features-and-performance-C1** — Swift’s value semantics describe observable copying behavior; they do not require every assignment to eagerly duplicate a heap buffer.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-ownership-features-and-performance-S2, swift-ownership-features-and-performance-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-ownership-features-and-performance-C2** — Standard-library collections commonly use copy-on-write storage, allowing copies to share backing storage until mutation requires separation.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: swift-ownership-features-and-performance-S1, swift-ownership-features-and-performance-S2, swift-ownership-features-and-performance-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-ownership-features-and-performance-C3** — Ownership modifiers such as `borrowing` and `consuming` make parameter ownership intent explicit.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-ownership-features-and-performance-S1, swift-ownership-features-and-performance-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-ownership-features-and-performance-C4** — Noncopyable types can model resources whose value must not be duplicated, such as a one-owner lease or handle.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-ownership-features-and-performance-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-ownership-features-and-performance-C5** — A borrowing parameter lets a function use a value without consuming the caller’s ownership.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-ownership-features-and-performance-S1, swift-ownership-features-and-performance-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-ownership-features-and-performance-S1 — Swift Evolution SE-0377 — borrowing and consuming parameter ownership modifiers** — Implemented proposal; parameter ownership modifiers and ABI/source compatibility; Parameter ownership modifiers; Implemented proposal; parameter ownership modifiers and ABI/source compatibility; Parameter ownership modifiers; Implemented proposal; parameter ownership modifiers and ABI/source compatibility; Parameter ownership modifiers; Implemented proposal; parameter ownership modifiers and ABI/source compatibility.
  - URL: https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-ownership-features-and-performance-S2 — Swift Evolution SE-0390 — Noncopyable structs and enums** — Noncopyable values, borrowing/consuming operations and destruction semantics; Noncopyable structs and enums; Noncopyable values, borrowing/consuming operations and destruction semantics; Noncopyable structs and enums; Noncopyable values, borrowing/consuming operations and destruction semantics; Noncopyable structs and enums; Noncopyable values, borrowing/consuming operations and destruction semantics.
  - URL: https://github.com/swiftlang/swift-evolution/blob/main/proposals/0390-noncopyable-structs-and-enums.md
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-ownership-features-and-performance-S3 — Memory Safety — official Swift book source** — Memory access exclusivity and memory safety
  - URL: https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/MemorySafety.md
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Swift — Modules, Swift Package Manager and interoperability
**Topic:** `modules-swift-package-manager-and-interoperability`  
**Status:** `CLAIM_TO_SOURCE_MAPPED_BODY_REVIEW_BLOCKED`  
**Source-family finding:** Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.

### Claim-to-source findings
- **swift-modules-swift-package-manager-and-interoperability-C1** — A Swift package can contain multiple targets; targets compile source files into modules or test suites, and products expose selected targets to clients.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-modules-swift-package-manager-and-interoperability-S4, swift-modules-swift-package-manager-and-interoperability-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-modules-swift-package-manager-and-interoperability-C2** — A dependency requirement controls which versions SwiftPM may resolve, while the resolved package graph records the concrete selection.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-modules-swift-package-manager-and-interoperability-S4, swift-modules-swift-package-manager-and-interoperability-S3
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-modules-swift-package-manager-and-interoperability-C3** — Interoperability imports foreign declarations into Swift but cannot erase the ownership, nullability, ABI and lifetime rules of the original interface.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-modules-swift-package-manager-and-interoperability-S2, swift-modules-swift-package-manager-and-interoperability-S5
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-modules-swift-package-manager-and-interoperability-C4** — The package manifest declares products, targets, dependencies and settings.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-modules-swift-package-manager-and-interoperability-S4, swift-modules-swift-package-manager-and-interoperability-S1
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.
- **swift-modules-swift-package-manager-and-interoperability-C5** — Public API visibility must align with the visibility of every type exposed in its signatures.
  - Disposition: `OFFICIAL_SWIFT_BOOK_SOURCE_MIRROR_BODY_READ_VERSION_CAVEAT`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: swift-modules-swift-package-manager-and-interoperability-S2
  - Note: Exact Swift book body could not be retrieved; this is a source-section mapping, not a claim-level source-body confirmation.

### Exact topic source sections
- **swift-modules-swift-package-manager-and-interoperability-S1 — Swift Package Manager — Package Manager Documentation** — Packages, targets and module structure; Packages, targets and module structure; Packages, targets and module structure; Packages, targets and module structure.
  - URL: https://docs.swift.org/swiftpm/documentation/packagemanager/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-modules-swift-package-manager-and-interoperability-S2 — Swift.org — C++ Interoperability** — C++ API import/export and interop constraints; C/Objective-C interop is supported by default; C++ API import/export and interop constraints; C/Objective-C interop is supported by default; C++ API import/export and interop constraints; C/Objective-C interop is supported by default; C++ API import/export and interop constraints; C/Objective-C interop is supported by default.
  - URL: https://www.swift.org/documentation/cxx-interop/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-modules-swift-package-manager-and-interoperability-S3 — Swift Package Manager — Module Maps** — Module maps for C and C++ headers; Module maps for C and C++ headers; Module maps for C and C++ headers; Module maps for C and C++ headers.
  - URL: https://docs.swift.org/main/documentation/packagemanagerdocs/modulemaps/
  - Record section: Topic-specific official source locations (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-modules-swift-package-manager-and-interoperability-S4 — Swift Package Manager source repository** — Package manifest, package graph, targets and products
  - URL: https://github.com/swiftlang/swift-package-manager
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **swift-modules-swift-package-manager-and-interoperability-S5 — Swift C++ interoperability guide** — Supported Swift/C++ interoperability model
  - URL: https://www.swift.org/documentation/cxx-interop
  - Record section: V75 official source mirror; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Ruby installation, IRB and script execution
**Topic:** `ruby-installation-irb-and-script-execution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-ruby-installation-irb-and-script-execution-C1** — Interpreter selection, executable path, load path, gem environment, process arguments and working directory determine how Ruby code runs.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-ruby-installation-irb-and-script-execution-S3, ruby-ruby-installation-irb-and-script-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-ruby-installation-irb-and-script-execution-C2** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-ruby-installation-irb-and-script-execution-S1, ruby-ruby-installation-irb-and-script-execution-S5
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-ruby-installation-irb-and-script-execution-C3** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-ruby-installation-irb-and-script-execution-S5, ruby-ruby-installation-irb-and-script-execution-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-ruby-installation-irb-and-script-execution-C4** — Multiple Ruby installations can direct gem installation to a different interpreter.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-ruby-installation-irb-and-script-execution-S3, ruby-ruby-installation-irb-and-script-execution-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-ruby-installation-irb-and-script-execution-S1 — Ruby 3.3 — Ruby Syntax** — Ruby syntax guide and language-reference navigation; Ruby syntax guide and language-reference navigation; Ruby syntax guide and language-reference navigation; Ruby syntax guide and language-reference navigation.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-ruby-installation-irb-and-script-execution-S2 — Ruby releases** — Official documentation
  - URL: https://www.ruby-lang.org/en/downloads/
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-ruby-installation-irb-and-script-execution-S3 — Ruby options** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/ruby/options_md.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-ruby-installation-irb-and-script-execution-S4 — IRB** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/IRB.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **ruby-ruby-installation-irb-and-script-execution-S5 — Ruby 3.3 — Documentation and getting started index** — Official documentation entry point; Getting Started, language syntax and implementation/toolchain links.
  - URL: https://docs.ruby-lang.org/en/3.3/
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Ruby — Objects, literals, variables and expressions
**Topic:** `objects-literals-variables-and-expressions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-objects-literals-variables-and-expressions-C1** — Only false and nil are falsey; zero, empty strings and empty arrays are truthy.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-objects-literals-variables-and-expressions-S1, ruby-objects-literals-variables-and-expressions-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-objects-literals-variables-and-expressions-C2** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-objects-literals-variables-and-expressions-S3, ruby-objects-literals-variables-and-expressions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-objects-literals-variables-and-expressions-C3** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-objects-literals-variables-and-expressions-S2, ruby-objects-literals-variables-and-expressions-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-objects-literals-variables-and-expressions-C4** — Importing truthiness assumptions from Python, JavaScript or C causes branch bugs.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: ruby-objects-literals-variables-and-expressions-S1, ruby-objects-literals-variables-and-expressions-S2, ruby-objects-literals-variables-and-expressions-S3, ruby-objects-literals-variables-and-expressions-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **ruby-objects-literals-variables-and-expressions-S1 — Ruby 3.3 — Literals** — Numeric, string, array, hash and other literal forms; Numeric, string, array, hash and other literal forms; Numeric, string, array, hash and other literal forms; Numeric, string, array, hash and other literal forms.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/literals_rdoc.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-objects-literals-variables-and-expressions-S2 — Ruby syntax** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/syntax.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-objects-literals-variables-and-expressions-S3 — Object / Object / Object / Ruby 3.3 — Object** — Official documentation; Official documentation; Official documentation; Object model and common object behavior.
  - URL: https://docs.ruby-lang.org/en/3.3/Object.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-objects-literals-variables-and-expressions-S4 — String** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/String.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Control flow, methods and blocks
**Topic:** `control-flow-methods-and-blocks`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-control-flow-methods-and-blocks-C1** — Control flow includes conditional expressions, case, loops and iterator methods.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-control-flow-methods-and-blocks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-control-flow-methods-and-blocks-C2** — Methods define reusable behavior with positional, keyword and optional arguments; blocks let callers supply behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-control-flow-methods-and-blocks-S3, ruby-control-flow-methods-and-blocks-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-control-flow-methods-and-blocks-C3** — Ruby methods normally return their final evaluated expression, so each branch must return the intended value.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-control-flow-methods-and-blocks-S2, ruby-control-flow-methods-and-blocks-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-control-flow-methods-and-blocks-C4** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-control-flow-methods-and-blocks-S1, ruby-control-flow-methods-and-blocks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-control-flow-methods-and-blocks-C5** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-control-flow-methods-and-blocks-S1, ruby-control-flow-methods-and-blocks-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-control-flow-methods-and-blocks-S1 — Ruby 3.3 — Ruby Syntax** — Methods and calling methods syntax; Methods and calling methods syntax; Methods and calling methods syntax; Methods and calling methods syntax.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-control-flow-methods-and-blocks-S2 — Control expressions / Control expressions / Control expressions / Ruby 3.3 — Control expressions** — Official documentation; Official documentation; Official documentation; if/unless, loops, break/next and control expressions.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/control_expressions_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-control-flow-methods-and-blocks-S3 — Method definitions** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/methods_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-control-flow-methods-and-blocks-S4 — Kernel** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Kernel.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Arrays, hashes, ranges and enumerables
**Topic:** `arrays-hashes-ranges-and-enumerables`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-arrays-hashes-ranges-and-enumerables-C1** — Array and Hash are mutable collection types; Range represents inclusive or exclusive intervals.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-arrays-hashes-ranges-and-enumerables-S3, ruby-arrays-hashes-ranges-and-enumerables-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-arrays-hashes-ranges-and-enumerables-C2** — Enumerable supplies traversal and transformations when each is implemented.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-arrays-hashes-ranges-and-enumerables-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-arrays-hashes-ranges-and-enumerables-C3** — Collection pipelines are expressive, but key lookup, ordering, mutation and eager intermediate arrays still matter.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-arrays-hashes-ranges-and-enumerables-S1, ruby-arrays-hashes-ranges-and-enumerables-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-arrays-hashes-ranges-and-enumerables-C4** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-arrays-hashes-ranges-and-enumerables-S4, ruby-arrays-hashes-ranges-and-enumerables-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-arrays-hashes-ranges-and-enumerables-C5** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-arrays-hashes-ranges-and-enumerables-S4, ruby-arrays-hashes-ranges-and-enumerables-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-arrays-hashes-ranges-and-enumerables-S1 — Array / Array / Array / Ruby 3.3 — Array** — Official documentation; Official documentation; Official documentation; Array operations and indexing.
  - URL: https://docs.ruby-lang.org/en/3.3/Array.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **ruby-arrays-hashes-ranges-and-enumerables-S2 — Hash / Hash / Hash / Ruby 3.3 — Hash** — Official documentation; Official documentation; Official documentation; Key/value collection semantics.
  - URL: https://docs.ruby-lang.org/en/3.3/Hash.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-arrays-hashes-ranges-and-enumerables-S3 — Range** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Range.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-arrays-hashes-ranges-and-enumerables-S4 — Enumerable / Enumerable / Enumerable / Ruby 3.3 — Enumerable** — Official documentation; Official documentation; Official documentation; Enumerable traversal and transformation methods.
  - URL: https://docs.ruby-lang.org/en/3.3/Enumerable.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Classes, modules and mixins
**Topic:** `classes-modules-and-mixins`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-classes-modules-and-mixins-C1** — Modules group methods and constants and can be mixed into classes. include, extend and prepend affect lookup differently.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-classes-modules-and-mixins-S2, ruby-classes-modules-and-mixins-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-classes-modules-and-mixins-C2** — Mixins are behavior reuse, not multiple inheritance or automatic dependency injection.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-classes-modules-and-mixins-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-classes-modules-and-mixins-C3** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-classes-modules-and-mixins-S2, ruby-classes-modules-and-mixins-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-classes-modules-and-mixins-C4** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-classes-modules-and-mixins-S2, ruby-classes-modules-and-mixins-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-classes-modules-and-mixins-C5** — Mixins with unrelated mutable state create hidden coupling. extend changes one object rather than all instances.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-classes-modules-and-mixins-S3, ruby-classes-modules-and-mixins-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-classes-modules-and-mixins-S1 — Class and module syntax / Class and module syntax / Class and module syntax / Ruby 3.3 — Modules and classes syntax** — Official documentation; Official documentation; Official documentation; Class/module definitions and inheritance syntax.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/modules_and_classes_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-classes-modules-and-mixins-S2 — Module / Module / Module / Ruby 3.3 — Module** — Official documentation; Official documentation; Official documentation; Module composition and inclusion/prepending.
  - URL: https://docs.ruby-lang.org/en/3.3/Module.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-classes-modules-and-mixins-S3 — Class** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Class.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Inheritance, method lookup and visibility
**Topic:** `inheritance-method-lookup-and-visibility`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-inheritance-method-lookup-and-visibility-C1** — Method lookup searches a chain of prepended modules, class, included modules, superclasses and ancestors. super continues lookup.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-inheritance-method-lookup-and-visibility-S4, ruby-inheritance-method-lookup-and-visibility-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-inheritance-method-lookup-and-visibility-C2** — Public, protected and private affect call syntax and encapsulation, but are not security boundaries.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-inheritance-method-lookup-and-visibility-S2, ruby-inheritance-method-lookup-and-visibility-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-inheritance-method-lookup-and-visibility-C3** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-inheritance-method-lookup-and-visibility-S1, ruby-inheritance-method-lookup-and-visibility-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-inheritance-method-lookup-and-visibility-C4** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-inheritance-method-lookup-and-visibility-S1, ruby-inheritance-method-lookup-and-visibility-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-inheritance-method-lookup-and-visibility-C5** — Overriding methods without preserving argument and return contracts breaks substitutability.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-inheritance-method-lookup-and-visibility-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-inheritance-method-lookup-and-visibility-S1 — Ruby 3.3 — Class** — Class objects and inheritance; Class objects and inheritance; Class objects and inheritance; Class objects and inheritance.
  - URL: https://docs.ruby-lang.org/en/3.3/Class.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-inheritance-method-lookup-and-visibility-S2 — Method calls and super** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-inheritance-method-lookup-and-visibility-S3 — Module ancestors** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Module.html#method-i-ancestors
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-inheritance-method-lookup-and-visibility-S4 — Modules and classes / Modules and classes / Modules and classes / Ruby 3.3 — Modules and classes syntax** — Official documentation; Official documentation; Official documentation; Inheritance and visibility in class/module definitions.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/modules_and_classes_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Blocks, Procs, lambdas and closures
**Topic:** `blocks-procs-lambdas-and-closures`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-blocks-procs-lambdas-and-closures-C1** — A block is code passed to a method; the method can yield to it or capture it with &.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-blocks-procs-lambdas-and-closures-S1, ruby-blocks-procs-lambdas-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-blocks-procs-lambdas-and-closures-C2** — Proc and lambda are callable objects with different argument checking and return behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-blocks-procs-lambdas-and-closures-S2, ruby-blocks-procs-lambdas-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-blocks-procs-lambdas-and-closures-C3** — Closures retain access to their lexical environment, including mutable captured variables.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-blocks-procs-lambdas-and-closures-S2, ruby-blocks-procs-lambdas-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-blocks-procs-lambdas-and-closures-C4** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-blocks-procs-lambdas-and-closures-S1, ruby-blocks-procs-lambdas-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-blocks-procs-lambdas-and-closures-C5** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-blocks-procs-lambdas-and-closures-S1, ruby-blocks-procs-lambdas-and-closures-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-blocks-procs-lambdas-and-closures-S1 — Ruby 3.3 — Ruby Syntax** — Block argument and method-call syntax; Block argument and method-call syntax; Block argument and method-call syntax; Block argument and method-call syntax.
  - URL: https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-blocks-procs-lambdas-and-closures-S2 — Proc / Proc / Proc / Ruby 3.3 — Proc** — Official documentation; Official documentation; Official documentation; Proc objects, lambdas and closure behavior.
  - URL: https://docs.ruby-lang.org/en/3.3/Proc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-blocks-procs-lambdas-and-closures-S3 — Method** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Method.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-blocks-procs-lambdas-and-closures-S4 — Calling methods** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Exceptions, files and resource handling
**Topic:** `exceptions-files-and-resource-handling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-exceptions-files-and-resource-handling-C1** — File and IO code should specify encoding and define behavior for missing, malformed, oversized or partially read input.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-exceptions-files-and-resource-handling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-exceptions-files-and-resource-handling-C2** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-exceptions-files-and-resource-handling-S3, ruby-exceptions-files-and-resource-handling-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-exceptions-files-and-resource-handling-C3** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-exceptions-files-and-resource-handling-S3, ruby-exceptions-files-and-resource-handling-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-exceptions-files-and-resource-handling-C4** — Rescuing Exception or StandardError around an entire program hides defects.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-exceptions-files-and-resource-handling-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-exceptions-files-and-resource-handling-S1 — Exception / Exception / Exception / Ruby 3.3 — Exception** — Official documentation; Official documentation; Official documentation; Exception hierarchy and rescue/raise semantics.
  - URL: https://docs.ruby-lang.org/en/3.3/Exception.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-exceptions-files-and-resource-handling-S2 — Kernel** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Kernel.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-exceptions-files-and-resource-handling-S3 — File / File / File / Ruby 3.3 — File** — Official documentation; Official documentation; Official documentation; File operations and resource handling.
  - URL: https://docs.ruby-lang.org/en/3.3/File.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-exceptions-files-and-resource-handling-S4 — IO** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/IO.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Symbols, reflection and metaprogramming
**Topic:** `symbols-reflection-and-metaprogramming`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-symbols-reflection-and-metaprogramming-C1** — Symbols are immutable identifiers commonly used for method names and Hash keys.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-symbols-reflection-and-metaprogramming-S2, ruby-symbols-reflection-and-metaprogramming-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-symbols-reflection-and-metaprogramming-C2** — Reflection inspects classes, methods and constants. define_method creates behavior dynamically.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-symbols-reflection-and-metaprogramming-S1, ruby-symbols-reflection-and-metaprogramming-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-symbols-reflection-and-metaprogramming-C3** — Dynamic dispatch increases the need for input validation, allowlists and understandable contracts.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-symbols-reflection-and-metaprogramming-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-symbols-reflection-and-metaprogramming-C4** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-symbols-reflection-and-metaprogramming-S2, ruby-symbols-reflection-and-metaprogramming-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-symbols-reflection-and-metaprogramming-C5** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-symbols-reflection-and-metaprogramming-S2, ruby-symbols-reflection-and-metaprogramming-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-symbols-reflection-and-metaprogramming-S1 — Ruby 3.3 — Method** — Bound/unbound method reflection and invocation; Bound/unbound method reflection and invocation; Bound/unbound method reflection and invocation; Bound/unbound method reflection and invocation.
  - URL: https://docs.ruby-lang.org/en/3.3/Method.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-symbols-reflection-and-metaprogramming-S2 — Symbol / Symbol / Symbol / Ruby 3.3 — Symbol** — Official documentation; Official documentation; Official documentation; Symbol objects and identifier values.
  - URL: https://docs.ruby-lang.org/en/3.3/Symbol.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-symbols-reflection-and-metaprogramming-S3 — Module reflection** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Module.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-symbols-reflection-and-metaprogramming-S4 — Object dispatch / Object dispatch / Object dispatch / Ruby 3.3 — Object** — Official documentation; Official documentation; Official documentation; Object introspection and reflective methods.
  - URL: https://docs.ruby-lang.org/en/3.3/Object.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-symbols-reflection-and-metaprogramming-S5 — Kernel eval** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Kernel.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Fibers, threads and concurrency model
**Topic:** `fibers-threads-and-concurrency-model`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-fibers-threads-and-concurrency-model-C1** — Ruby threads support concurrent execution and Fibers provide cooperative execution.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-fibers-threads-and-concurrency-model-S2, ruby-fibers-threads-and-concurrency-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-fibers-threads-and-concurrency-model-C2** — CRuby’s Global VM Lock constrains simultaneous Ruby bytecode execution in one process, while threads can overlap blocking IO.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-fibers-threads-and-concurrency-model-S1, ruby-fibers-threads-and-concurrency-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-fibers-threads-and-concurrency-model-C3** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-fibers-threads-and-concurrency-model-S2, ruby-fibers-threads-and-concurrency-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-fibers-threads-and-concurrency-model-C4** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-fibers-threads-and-concurrency-model-S2, ruby-fibers-threads-and-concurrency-model-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-fibers-threads-and-concurrency-model-C5** — Fibers are not parallel threads and Ractors cannot share arbitrary mutable objects.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-fibers-threads-and-concurrency-model-S4, ruby-fibers-threads-and-concurrency-model-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-fibers-threads-and-concurrency-model-S1 — Thread / Thread / Thread / Ruby 3.3 — Thread** — Official documentation; Official documentation; Official documentation; Thread execution and synchronization primitives.
  - URL: https://docs.ruby-lang.org/en/3.3/Thread.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-fibers-threads-and-concurrency-model-S2 — Fiber / Fiber / Fiber / Ruby 3.3 — Fiber** — Official documentation; Official documentation; Official documentation; Fiber scheduling and cooperative execution.
  - URL: https://docs.ruby-lang.org/en/3.3/Fiber.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-fibers-threads-and-concurrency-model-S3 — Queue** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Thread/Queue.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-fibers-threads-and-concurrency-model-S4 — Ractor** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Ractor.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Gems, Bundler and project structure
**Topic:** `gems-bundler-and-project-structure`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-gems-bundler-and-project-structure-C1** — Bundler resolves declared dependencies and uses Gemfile.lock to reproduce the selected graph. require loads features through the load path.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-gems-bundler-and-project-structure-S2, ruby-gems-bundler-and-project-structure-S6
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-gems-bundler-and-project-structure-C2** — Version constraints, native extensions, executable bins and deployment groups must be handled deliberately.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: ruby-gems-bundler-and-project-structure-S1, ruby-gems-bundler-and-project-structure-S2, ruby-gems-bundler-and-project-structure-S3, ruby-gems-bundler-and-project-structure-S4, ruby-gems-bundler-and-project-structure-S5, ruby-gems-bundler-and-project-structure-S6
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **ruby-gems-bundler-and-project-structure-C3** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: ruby-gems-bundler-and-project-structure-S1, ruby-gems-bundler-and-project-structure-S2, ruby-gems-bundler-and-project-structure-S3, ruby-gems-bundler-and-project-structure-S4, ruby-gems-bundler-and-project-structure-S5, ruby-gems-bundler-and-project-structure-S6
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **ruby-gems-bundler-and-project-structure-C4** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: ruby-gems-bundler-and-project-structure-S1, ruby-gems-bundler-and-project-structure-S2, ruby-gems-bundler-and-project-structure-S3, ruby-gems-bundler-and-project-structure-S4, ruby-gems-bundler-and-project-structure-S5, ruby-gems-bundler-and-project-structure-S6
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **ruby-gems-bundler-and-project-structure-S1 — RubyGems — Command Reference** — gem command-line workflow and gem management; gem command-line workflow and gem management; gem command-line workflow and gem management; gem command-line workflow and gem management.
  - URL: https://guides.rubygems.org/command-reference/
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-gems-bundler-and-project-structure-S2 — Bundler — Getting Started** — Gemfile, dependency resolution and bundle execution; Gemfile, dependency resolution and bundle execution; Gemfile, dependency resolution and bundle execution; Gemfile, dependency resolution and bundle execution.
  - URL: https://guides.rubygems.org/getting_started/
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-gems-bundler-and-project-structure-S3 — Bundler guide** — Official documentation
  - URL: https://guides.rubygems.org/using_bundler_in_applications/
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-gems-bundler-and-project-structure-S4 — Gemfile reference** — Official documentation
  - URL: https://guides.rubygems.org/gemfile/
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **ruby-gems-bundler-and-project-structure-S5 — RubyGems guides** — Official documentation
  - URL: https://guides.rubygems.org/
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-gems-bundler-and-project-structure-S6 — Kernel require** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Kernel.html#method-i-require
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Ruby — Testing, profiling and performance
**Topic:** `testing-profiling-and-performance`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.

### Claim-to-source findings
- **ruby-testing-profiling-and-performance-C1** — Unit tests isolate logic; integration tests exercise real dependencies; system tests cover user workflows.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-testing-profiling-and-performance-S5
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-testing-profiling-and-performance-C2** — This is not a claim that Ruby 3.3 is the newest supported or recommended production series.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-testing-profiling-and-performance-S1, ruby-testing-profiling-and-performance-S5
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **ruby-testing-profiling-and-performance-C3** — Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: ruby-testing-profiling-and-performance-S5, ruby-testing-profiling-and-performance-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **ruby-testing-profiling-and-performance-S1 — Ruby 3.3 — GC** — Garbage collector diagnostics and tuning interfaces; Garbage collector diagnostics and tuning interfaces; Garbage collector diagnostics and tuning interfaces; Garbage collector diagnostics and tuning interfaces.
  - URL: https://docs.ruby-lang.org/en/3.3/GC.html
  - Record section: Catalogue source map — V75 claim-to-source review completed; independent editorial review pending; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-testing-profiling-and-performance-S2 — Minitest** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/standard_library_rdoc.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **ruby-testing-profiling-and-performance-S3 — Benchmark** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/Benchmark.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **ruby-testing-profiling-and-performance-S4 — Ruby profiler** — Official documentation
  - URL: https://docs.ruby-lang.org/en/3.3/GC/Profiler.html
  - Record section: Official source research; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `EXACT_URL_BODY_OPENED`
- **ruby-testing-profiling-and-performance-S5 — Ruby 3.3 — Documentation index** — Official Ruby documentation index links Testing Ruby and standard-library documentation.
  - URL: https://docs.ruby-lang.org/en/3.3/
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Dart — Dart SDK, project structure and execution
**Topic:** `dart-sdk-project-structure-and-execution`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-dart-sdk-project-structure-and-execution-C1** — The Dart SDK provides the `dart` command and core libraries for creating, formatting, analyzing, testing, documenting, compiling and running Dart programs.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-dart-sdk-project-structure-and-execution-S3, dart-dart-sdk-project-structure-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-dart-sdk-project-structure-and-execution-C2** — A package is described by `pubspec.yaml`; application entry points commonly live under `bin/`, reusable code under `lib/`, and tests under `test/`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-dart-sdk-project-structure-and-execution-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-dart-sdk-project-structure-and-execution-C3** — `dart analyze` performs static analysis; `dart format` formats source; `dart test` runs package tests when the test package is configured; `dart run` executes a package entry point.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-dart-sdk-project-structure-and-execution-S3, dart-dart-sdk-project-structure-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-dart-sdk-project-structure-and-execution-C4** — Reproducibility depends on recording the SDK, language version, dependency constraints and lockfile.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-dart-sdk-project-structure-and-execution-S2, dart-dart-sdk-project-structure-and-execution-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-dart-sdk-project-structure-and-execution-C5** — Verify package imports, missing dependency behavior, invalid CLI arguments and a clean analyzer run.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-dart-sdk-project-structure-and-execution-S3, dart-dart-sdk-project-structure-and-execution-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-dart-sdk-project-structure-and-execution-S1 — Dart SDK overview** — SDK contents and command-line tools
  - URL: https://dart.dev/tools/sdk
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **dart-dart-sdk-project-structure-and-execution-S2 — Get the Dart SDK / Get the Dart SDK / Get the Dart SDK / Dart — Get the Dart SDK** — Install and select the SDK; Install and select the SDK; Install and select the SDK; Install and select the Dart SDK; record `dart --version`.
  - URL: https://dart.dev/get-dart
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-dart-sdk-project-structure-and-execution-S3 — Dart — Libraries and imports** — Library boundaries, imports and exports; Library boundaries, imports and exports; Library boundaries, imports and exports; Libraries, imports, exports and library organization.
  - URL: https://dart.dev/language/libraries
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-dart-sdk-project-structure-and-execution-S4 — Dart CLI reference** — Command-line tool workflows
  - URL: https://dart.dev/tools/dart-tool
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## Dart — Variables, built-in types and null safety
**Topic:** `variables-built-in-types-and-null-safety`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-variables-built-in-types-and-null-safety-C1** — Dart is object-oriented: values are objects, including numbers, booleans and `null`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-variables-built-in-types-and-null-safety-S3, dart-variables-built-in-types-and-null-safety-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-variables-built-in-types-and-null-safety-C2** — A declaration can state the type explicitly or let the analyzer infer it from the initializer: Type inference does not make a variable dynamically typed.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-variables-built-in-types-and-null-safety-S1, dart-variables-built-in-types-and-null-safety-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-variables-built-in-types-and-null-safety-C3** — `retryCount` remains an `int`; assigning a `String` to it is rejected by static analysis.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-variables-built-in-types-and-null-safety-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-variables-built-in-types-and-null-safety-C4** — `dynamic` is different: it opts out of many static member checks at that point, so prefer `Object` or a more specific type when the value's shape is not yet known.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-variables-built-in-types-and-null-safety-S1, dart-variables-built-in-types-and-null-safety-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-variables-built-in-types-and-null-safety-C5** — A declaration's type and the mutability of its binding are separate decisions.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-variables-built-in-types-and-null-safety-S1, dart-variables-built-in-types-and-null-safety-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-variables-built-in-types-and-null-safety-S1 — Dart — Variables** — Variables, final/const and type inference.
  - URL: https://dart.dev/language/variables
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-variables-built-in-types-and-null-safety-S2 — Dart — Built-in types** — Numbers, strings, booleans, records, collections and null.
  - URL: https://dart.dev/language/built-in-types
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-variables-built-in-types-and-null-safety-S3 — Dart — Type system** — Sound type system and sound null safety.
  - URL: https://dart.dev/language/type-system
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Operators, control flow and pattern matching
**Topic:** `operators-control-flow-and-pattern-matching`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-operators-control-flow-and-pattern-matching-C1** — Operators combine values and express arithmetic, comparison, type tests, assignment and null-aware behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-operators-control-flow-and-pattern-matching-S1, dart-operators-control-flow-and-pattern-matching-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-operators-control-flow-and-pattern-matching-C2** — Precedence affects how expressions group; parentheses should clarify non-obvious intent.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-operators-control-flow-and-pattern-matching-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-operators-control-flow-and-pattern-matching-C3** — `if` and `switch` support branching, while Dart 3 patterns can destructure records and collections, test types and bind variables.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-operators-control-flow-and-pattern-matching-S2, dart-operators-control-flow-and-pattern-matching-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-operators-control-flow-and-pattern-matching-C4** — Switch expressions return a value and must be exhaustive for the static input type; guards add conditions to a matched case.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-operators-control-flow-and-pattern-matching-S3, dart-operators-control-flow-and-pattern-matching-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-operators-control-flow-and-pattern-matching-C5** — Pattern matching does not validate arbitrary external data by itself: the shape and domain constraints still need explicit checks.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-operators-control-flow-and-pattern-matching-S3, dart-operators-control-flow-and-pattern-matching-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-operators-control-flow-and-pattern-matching-S1 — Dart — Operators** — Operator behavior, precedence and null-aware operators; Operator behavior, precedence and null-aware operators; Operator behavior, precedence and null-aware operators; Operator semantics and precedence.
  - URL: https://dart.dev/language/operators
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-operators-control-flow-and-pattern-matching-S2 — Dart — Branches** — if, switch and control-flow branches; if, switch and control-flow branches; if, switch and control-flow branches; if, switch and pattern-based control flow.
  - URL: https://dart.dev/language/branches
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-operators-control-flow-and-pattern-matching-S3 — Dart — Patterns** — Pattern matching, destructuring and guards; Pattern matching, destructuring and guards; Pattern matching, destructuring and guards; Pattern syntax, matching and destructuring.
  - URL: https://dart.dev/language/patterns
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Functions, lexical scope and closures
**Topic:** `functions-lexical-scope-and-closures`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-functions-lexical-scope-and-closures-C1** — Functions are objects and have function types, so they can be stored, passed as arguments and returned.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-functions-lexical-scope-and-closures-S2, dart-functions-lexical-scope-and-closures-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-functions-lexical-scope-and-closures-C2** — Dart supports required positional parameters, optional positional parameters in square brackets and named parameters in braces; named parameters are optional unless marked `required`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-functions-lexical-scope-and-closures-S1, dart-functions-lexical-scope-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-functions-lexical-scope-and-closures-C3** — Lexical scope means a function resolves names from the source location where it is declared.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-functions-lexical-scope-and-closures-S1, dart-functions-lexical-scope-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-functions-lexical-scope-and-closures-C4** — A closure retains access to variables from its surrounding lexical scope even after the outer function has returned.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-functions-lexical-scope-and-closures-S1, dart-functions-lexical-scope-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-functions-lexical-scope-and-closures-C5** — Closures capture variables, not frozen snapshots, so later mutation can affect a closure’s result.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-functions-lexical-scope-and-closures-S1, dart-functions-lexical-scope-and-closures-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-functions-lexical-scope-and-closures-S1 — Dart — Functions** — Declarations, parameters, anonymous functions, scope and closures; Declarations, parameters, anonymous functions, scope and closures; Declarations, parameters, anonymous functions, scope and closures; Function declarations, parameters, lexical scope and closures.
  - URL: https://dart.dev/language/functions
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-functions-lexical-scope-and-closures-S2 — Dart API — Function / Dart API — Function / Dart API — Function / Dart API — Function class** — Function objects and callable behavior; Function objects and callable behavior; Function objects and callable behavior; Function objects and callable behavior in dart:core.
  - URL: https://api.dart.dev/dart-core/Function-class.html
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-functions-lexical-scope-and-closures-S3 — Effective Dart — Usage** — API and function design guidance
  - URL: https://dart.dev/effective-dart/usage
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Collections, records and iterables
**Topic:** `collections-records-and-iterables`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-collections-records-and-iterables-C1** — Lists preserve order and allow indexed access; sets represent unique elements according to equality and hash-code behavior; maps associate keys with values.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-collections-records-and-iterables-S1, dart-collections-records-and-iterables-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-collections-records-and-iterables-C2** — Iterable transformations such as `where` and `map` are generally lazy: their callbacks run as the result is iterated, not necessarily when the chain is created.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-collections-records-and-iterables-S3, dart-collections-records-and-iterables-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-collections-records-and-iterables-C3** — Records are fixed-size, structurally typed aggregates with positional or named fields; they are useful for returning a small group of values without declaring a nominal class.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-collections-records-and-iterables-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-collections-records-and-iterables-C4** — Check empty and singleton collections, duplicate set values, map key replacement, stable list order, record field access, and the result before and after materialization.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-collections-records-and-iterables-S1, dart-collections-records-and-iterables-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-collections-records-and-iterables-C5** — Do not mutate a collection while iterating unless the API explicitly supports that operation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-collections-records-and-iterables-S3, dart-collections-records-and-iterables-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-collections-records-and-iterables-S1 — Dart — Collections** — List, Set, Map literals, spreads and collection control flow; List, Set, Map literals, spreads and collection control flow; List, Set, Map literals, spreads and collection control flow; Lists, sets, maps and collection behavior.
  - URL: https://dart.dev/language/collections
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-collections-records-and-iterables-S2 — Dart — Records** — Structural record types, named/positional fields and destructuring; Structural record types, named/positional fields and destructuring; Structural record types, named/positional fields and destructuring; Record types, positional/named fields and destructuring.
  - URL: https://dart.dev/language/records
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-collections-records-and-iterables-S3 — Dart API — Iterable** — Lazy iterable transformations and iteration behavior
  - URL: https://api.dart.dev/dart-core/Iterable-class.html
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Classes, mixins, extensions and enums
**Topic:** `classes-mixins-extensions-and-enums`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-classes-mixins-extensions-and-enums-C1** — Dart classes define object shape and behavior; constructors establish invariants, while fields and methods expose the intended API.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-classes-mixins-extensions-and-enums-S1, dart-classes-mixins-extensions-and-enums-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-classes-mixins-extensions-and-enums-C2** — Inheritance models an “is-a” relationship, whereas mixins compose reusable behavior across otherwise unrelated class hierarchies.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-classes-mixins-extensions-and-enums-S1, dart-classes-mixins-extensions-and-enums-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-classes-mixins-extensions-and-enums-C3** — Extensions add statically resolved members to existing types without changing the original type.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-classes-mixins-extensions-and-enums-S4, dart-classes-mixins-extensions-and-enums-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-classes-mixins-extensions-and-enums-C4** — Enums model a closed set of alternatives and can carry fields and methods in enhanced declarations.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-classes-mixins-extensions-and-enums-S4, dart-classes-mixins-extensions-and-enums-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-classes-mixins-extensions-and-enums-C5** — A successful happy-path run does not prove failure handling or portability.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: dart-classes-mixins-extensions-and-enums-S1, dart-classes-mixins-extensions-and-enums-S2, dart-classes-mixins-extensions-and-enums-S3, dart-classes-mixins-extensions-and-enums-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **dart-classes-mixins-extensions-and-enums-S1 — Dart — Classes** — Class declarations, constructors, inheritance and interfaces; Class declarations, constructors, inheritance and interfaces; Class declarations, constructors, inheritance and interfaces; Classes, constructors, inheritance and interfaces.
  - URL: https://dart.dev/language/classes
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **dart-classes-mixins-extensions-and-enums-S2 — Dart — Mixins** — Reusable member implementations and mixin constraints; Reusable member implementations and mixin constraints; Reusable member implementations and mixin constraints; Mixin declarations and composition.
  - URL: https://dart.dev/language/mixins
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-classes-mixins-extensions-and-enums-S3 — Dart — Extensions** — Extension methods and static resolution
  - URL: https://dart.dev/language/extension-methods
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-classes-mixins-extensions-and-enums-S4 — Dart — Enums** — Fixed sets of values and enhanced enums; Fixed sets of values and enhanced enums; Fixed sets of values and enhanced enums; Enumerated types and enhanced enums.
  - URL: https://dart.dev/language/enums
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Generics and type system
**Topic:** `generics-and-type-system`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-generics-and-type-system-C1** — They let an API preserve the relationship between input and output types rather than falling back to `dynamic`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-generics-and-type-system-S3, dart-generics-and-type-system-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-generics-and-type-system-C2** — A generic function such as `T first<T>(Iterable<T>)` returns the same element type supplied by the caller.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-generics-and-type-system-S1, dart-generics-and-type-system-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-generics-and-type-system-C3** — A bound such as `T extends num` restricts valid type arguments to a useful capability set.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-generics-and-type-system-S1, dart-generics-and-type-system-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-generics-and-type-system-C4** — Dart uses reified generics, so type arguments are available at runtime in relevant type checks.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-generics-and-type-system-S1, dart-generics-and-type-system-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-generics-and-type-system-C5** — Sound typing combines static analysis and runtime checks; inference can omit annotations without removing the static type contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-generics-and-type-system-S2, dart-generics-and-type-system-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-generics-and-type-system-S1 — Dart — Generics** — Type parameters, bounds and generic collections; Type parameters, bounds and generic collections; Type parameters, bounds and generic collections; Generic types, type parameters, bounds and covariance.
  - URL: https://dart.dev/language/generics
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-generics-and-type-system-S2 — Dart — The type system / Dart — The type system / Dart — The type system / Dart — Type system** — Sound typing, inference, static analysis and runtime checks; Sound typing, inference, static analysis and runtime checks; Sound typing, inference, static analysis and runtime checks; Static type system and runtime type checks.
  - URL: https://dart.dev/language/type-system
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-generics-and-type-system-S3 — Dart — Type promotion** — Flow-based promotion of local values
  - URL: https://dart.dev/language/type-system#type-promotion
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Exceptions and asynchronous errors
**Topic:** `exceptions-and-asynchronous-errors`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-exceptions-and-asynchronous-errors-C1** — Dart exceptions are unchecked: a function signature does not declare a checked exception list.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-exceptions-and-asynchronous-errors-S1, dart-exceptions-and-asynchronous-errors-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-exceptions-and-asynchronous-errors-C2** — `throw` raises an object; `on` selects a type, `catch` can bind the error and stack trace, and `finally` runs cleanup whether the protected operation succeeds or fails.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-exceptions-and-asynchronous-errors-S3, dart-exceptions-and-asynchronous-errors-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-exceptions-and-asynchronous-errors-C3** — `rethrow` preserves the current error and stack trace when propagating from a catch block.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-exceptions-and-asynchronous-errors-S1, dart-exceptions-and-asynchronous-errors-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-exceptions-and-asynchronous-errors-C4** — `Exception` commonly represents conditions callers may reasonably handle; `Error` generally indicates a programming or runtime failure and should not be swallowed as routine input validation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-exceptions-and-asynchronous-errors-S3, dart-exceptions-and-asynchronous-errors-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-exceptions-and-asynchronous-errors-C5** — In asynchronous code, a failed Future completes with an error; `await` surfaces it at the await point so ordinary `try`/`catch` can handle it.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-exceptions-and-asynchronous-errors-S2, dart-exceptions-and-asynchronous-errors-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-exceptions-and-asynchronous-errors-S1 — Dart — Error handling** — Throwing, catching, rethrowing and finally; Throwing, catching, rethrowing and finally; Throwing, catching, rethrowing and finally; Exceptions, errors, throw and catch semantics.
  - URL: https://dart.dev/language/error-handling
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-exceptions-and-asynchronous-errors-S2 — Dart — Futures and error handling** — Error propagation in Future APIs
  - URL: https://dart.dev/libraries/async/futures-error-handling
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-exceptions-and-asynchronous-errors-S3 — Dart API — Error / Dart API — Error / Dart API — Error / Dart API — Error class** — Program failure objects and diagnostics; Program failure objects and diagnostics; Program failure objects and diagnostics; Program-failure Error objects and their distinction from catchable Exception conditions.
  - URL: https://api.dart.dev/dart-core/Error-class.html
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Futures, async/await and streams
**Topic:** `futures-async-await-and-streams`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-futures-async-await-and-streams-C1** — An `async` function returns a Future; `await` suspends that function until the awaited Future completes, while the event loop can continue processing other work.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-futures-async-await-and-streams-S1, dart-futures-async-await-and-streams-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-futures-async-await-and-streams-C2** — `Future.wait` coordinates multiple Futures but does not itself make CPU-bound synchronous work parallel.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-futures-async-await-and-streams-S4, dart-futures-async-await-and-streams-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-futures-async-await-and-streams-C3** — A `Stream<T>` represents a sequence of asynchronous events, including data, errors and completion.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-futures-async-await-and-streams-S2, dart-futures-async-await-and-streams-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-futures-async-await-and-streams-C4** — Streams can be single-subscription or broadcast; the choice affects listener lifecycle and whether events are replayed (ordinary streams do not automatically replay past events).
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-futures-async-await-and-streams-S3, dart-futures-async-await-and-streams-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-futures-async-await-and-streams-C5** — Include a timeout at the caller boundary for a deliberately non-completing test fixture; do not imply `await` automatically cancels timed-out work.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-futures-async-await-and-streams-S2, dart-futures-async-await-and-streams-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-futures-async-await-and-streams-S1 — Dart — Asynchronous programming** — Future, async/await, Stream and asynchronous loops; Future, async/await, Stream and asynchronous loops; Future, async/await, Stream and asynchronous loops; Future, async/await and Stream-based asynchronous control flow.
  - URL: https://dart.dev/language/async
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-futures-async-await-and-streams-S2 — Dart — Async/await tutorial** — Execution order and async error handling
  - URL: https://dart.dev/libraries/async/async-await
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-futures-async-await-and-streams-S3 — Dart — Streams** — Single-subscription and broadcast stream behavior
  - URL: https://dart.dev/libraries/async/using-streams
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-futures-async-await-and-streams-S4 — Dart API — Future / Dart API — Future / Dart API — Future / Dart API — Future class** — Future completion and composition; Future completion and composition; Future completion and composition; Asynchronous result representation and Future completion APIs.
  - URL: https://api.dart.dev/dart-async/Future-class.html
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Isolates and concurrency
**Topic:** `isolates-and-concurrency`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-isolates-and-concurrency-C1** — A single isolate runs Dart code on one event loop; asynchronous I/O can yield while waiting, allowing other events to be processed.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-isolates-and-concurrency-S1, dart-isolates-and-concurrency-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-isolates-and-concurrency-C2** — An isolate has its own memory and event loop, so isolates communicate through messages rather than shared mutable state.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-isolates-and-concurrency-S2, dart-isolates-and-concurrency-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-isolates-and-concurrency-C3** — This avoids shared-memory data races between isolates, but application-level ordering, duplicate messages, stale results and lifecycle races can still occur.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-isolates-and-concurrency-S2, dart-isolates-and-concurrency-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-isolates-and-concurrency-C4** — `Isolate.run` is useful for a one-off computation on supported native platforms; `Isolate.spawn` is appropriate for a longer-lived worker that exchanges multiple messages.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: dart-isolates-and-concurrency-S1, dart-isolates-and-concurrency-S2, dart-isolates-and-concurrency-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **dart-isolates-and-concurrency-C5** — Dart web has different concurrency capabilities and does not support the native isolate model.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-isolates-and-concurrency-S1, dart-isolates-and-concurrency-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-isolates-and-concurrency-S1 — Dart — Concurrency** — Event loop, asynchronous APIs, isolates and web limitations
  - URL: https://dart.dev/language/concurrency
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-isolates-and-concurrency-S2 — Dart — Isolates** — Spawning isolates and message passing; Spawning isolates and message passing; Spawning isolates and message passing; Isolate memory isolation and message passing.
  - URL: https://dart.dev/language/isolates
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-isolates-and-concurrency-S3 — Dart API — Isolate / Dart API — Isolate / Dart API — Isolate / Dart API — Isolate class** — Isolate lifecycle and control API; Isolate lifecycle and control API; Isolate lifecycle and control API; Isolate execution context, ports, lifecycle and control operations.
  - URL: https://api.dart.dev/dart-isolate/Isolate-class.html
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Libraries, packages and pub tooling
**Topic:** `libraries-packages-and-pub-tooling`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-libraries-packages-and-pub-tooling-C1** — Imports bring declarations into scope; prefixes avoid name collisions, and `show`/`hide` can narrow imported names.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-libraries-packages-and-pub-tooling-S1, dart-libraries-packages-and-pub-tooling-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-libraries-packages-and-pub-tooling-C2** — Identifiers beginning with underscore are library-private, not package-private or class-private.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-libraries-packages-and-pub-tooling-S3, dart-libraries-packages-and-pub-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-libraries-packages-and-pub-tooling-C3** — Packages are managed by pub and described by `pubspec.yaml`; dependencies may come from hosted packages, local paths or Git sources.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-libraries-packages-and-pub-tooling-S3, dart-libraries-packages-and-pub-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-libraries-packages-and-pub-tooling-C4** — Reusable packages should declare supported SDK constraints and keep public APIs intentional.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-libraries-packages-and-pub-tooling-S3, dart-libraries-packages-and-pub-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-libraries-packages-and-pub-tooling-C5** — Workspaces can coordinate multiple packages in a repository, but each package still needs clear dependency ownership.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-libraries-packages-and-pub-tooling-S3, dart-libraries-packages-and-pub-tooling-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-libraries-packages-and-pub-tooling-S1 — Dart — Libraries and imports** — Imports, exports, prefixes, show/hide and library privacy; Imports, exports, prefixes, show/hide and library privacy; Imports, exports, prefixes, show/hide and library privacy; Libraries, imports, exports and part directives.
  - URL: https://dart.dev/language/libraries
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-libraries-packages-and-pub-tooling-S2 — Dart — Pub packages** — Package layout, pubspec and dependency management; Package layout, pubspec and dependency management; Package layout, pubspec and dependency management; Package dependencies, package layout and pub tooling.
  - URL: https://dart.dev/tools/pub/packages
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-libraries-packages-and-pub-tooling-S3 — Dart — Pub workspaces** — Multi-package repository organization
  - URL: https://dart.dev/tools/pub/workspaces
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Dart — Interop, performance and testing
**Topic:** `interop-performance-and-testing`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.

### Claim-to-source findings
- **dart-interop-performance-and-testing-C1** — Interop crosses a language/runtime boundary and must make ownership, representation, lifetime and error behavior explicit.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-interop-performance-and-testing-S1, dart-interop-performance-and-testing-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-interop-performance-and-testing-C2** — Dart FFI is for calling native C APIs on supported native targets; it is not a general-purpose mechanism for every platform, and pointer/resource lifetime must follow the native API contract.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-interop-performance-and-testing-S1, dart-interop-performance-and-testing-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-interop-performance-and-testing-C3** — Performance work should begin with a reproducible measurement and a profile, not an intuition-driven rewrite.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-interop-performance-and-testing-S4, dart-interop-performance-and-testing-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-interop-performance-and-testing-C4** — Unit tests isolate behavior; integration tests exercise collaborating components and platform boundaries.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-interop-performance-and-testing-S2, dart-interop-performance-and-testing-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **dart-interop-performance-and-testing-C5** — DevTools can help inspect runtime behavior and performance, but profiling data is meaningful only with a defined workload, target and build mode.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: dart-interop-performance-and-testing-S3, dart-interop-performance-and-testing-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **dart-interop-performance-and-testing-S1 — Dart — C interop** — Foreign-function interface and native interop boundaries; Foreign-function interface and native interop boundaries; Foreign-function interface and native interop boundaries; C interop boundary and FFI declarations; confirm platform support separately.
  - URL: https://dart.dev/interop/c-interop
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-interop-performance-and-testing-S2 — Dart — Testing** — Unit and integration test workflows; Unit and integration test workflows; Unit and integration test workflows; Unit and integration test workflow.
  - URL: https://dart.dev/tools/testing
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-interop-performance-and-testing-S3 — Dart — DevTools** — Profiling, diagnostics and performance investigation; Profiling, diagnostics and performance investigation; Profiling, diagnostics and performance investigation; Profiling and runtime diagnostics.
  - URL: https://dart.dev/tools/dart-devtools
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **dart-interop-performance-and-testing-S4 — Dart — Performance** — Runtime performance profiling
  - URL: https://dart.dev/tools/dart-devtools/performance
  - Record section: Source basis; Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending); source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Relational model, tables and SQL dialects
**Topic:** `relational-model-tables-and-sql-dialects`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-relational-model-tables-and-sql-dialects-C1** — Relational schemas describe relations as tables with rows and columns, but practical SQL engines also expose constraints, types, indexes, collations and vendor-specific behavior.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-relational-model-tables-and-sql-dialects-S3, sql-relational-model-tables-and-sql-dialects-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-relational-model-tables-and-sql-dialects-C2** — SQL result sets commonly use bag semantics: duplicate rows can remain unless a distinct operation is requested.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-relational-model-tables-and-sql-dialects-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-relational-model-tables-and-sql-dialects-C3** — Portability requires identifying the dialect and testing semantics, not merely avoiding unfamiliar keywords.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-relational-model-tables-and-sql-dialects-S1, sql-relational-model-tables-and-sql-dialects-S2, sql-relational-model-tables-and-sql-dialects-S3, sql-relational-model-tables-and-sql-dialects-S4
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-relational-model-tables-and-sql-dialects-C4** — The primary key provides row identity, the unique key protects SKU uniqueness, NOT NULL and CHECK constrain values, and the query declares a deterministic order.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-relational-model-tables-and-sql-dialects-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-relational-model-tables-and-sql-dialects-C5** — Numeric precision, collation, JSON behavior, CHECK enforcement, identity generation and transaction semantics can differ across database products and versions.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-relational-model-tables-and-sql-dialects-S3, sql-relational-model-tables-and-sql-dialects-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-relational-model-tables-and-sql-dialects-S1 — MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System** — 1.2.1 What Is MySQL?; relational database management system overview
  - URL: https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **sql-relational-model-tables-and-sql-dialects-S2 — MySQL 8.4 Reference Manual — MySQL Standards Compliance** — 1.7.1 MySQL Extensions to Standard SQL; 1.7.2 MySQL Differences from Standard SQL; 1.7.3 How MySQL Deals with Constraints
  - URL: https://dev.mysql.com/doc/refman/8.4/en/compatibility.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **sql-relational-model-tables-and-sql-dialects-S3 — MySQL 8.4 Reference Manual — Data Types** — Chapter 13 Data Types: numeric, date/time, string, spatial and JSON categories
  - URL: https://dev.mysql.com/doc/refman/8.4/en/data-types.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-relational-model-tables-and-sql-dialects-S4 — MySQL 8.4 Reference Manual — CREATE TABLE Statement** — 15.1.20 CREATE TABLE Statement; column definitions, indexes, foreign keys and CHECK constraints
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-table.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`

## SQL — SELECT, projection, filtering and ordering
**Topic:** `select-projection-filtering-and-ordering`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-select-projection-filtering-and-ordering-C1** — A `SELECT` statement describes a result relation derived from one or more table expressions.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-select-projection-filtering-and-ordering-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-select-projection-filtering-and-ordering-C2** — Its select list determines the expressions returned; `FROM` supplies row sources; `WHERE` filters input rows; and `ORDER BY` requests a presentation order.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-select-projection-filtering-and-ordering-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-select-projection-filtering-and-ordering-C3** — These clauses have distinct jobs and should not be treated as interchangeable stages.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-select-projection-filtering-and-ordering-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-select-projection-filtering-and-ordering-C4** — The broad relational ideas are shared by SQL systems, but details such as `LIMIT`, identifier rules, expression behavior, SQL modes and optimizer choices are dialect-specific.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-select-projection-filtering-and-ordering-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-select-projection-filtering-and-ordering-C5** — A predicate evaluating to `UNKNOWN` (for example, a comparison involving `NULL`) is not retained.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-select-projection-filtering-and-ordering-S1
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **sql-select-projection-filtering-and-ordering-S1 — MySQL 8.4 Reference Manual — SELECT Statement** — 15.2.13 SELECT Statement; select list, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT
  - URL: https://dev.mysql.com/doc/refman/8.4/en/select.html
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — NULL semantics and three-valued logic
**Topic:** `null-semantics-and-three-valued-logic`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-null-semantics-and-three-valued-logic-C1** — `NULL` represents a missing or unknown value; it is not the same as numeric zero, an empty string or a false Boolean value.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-null-semantics-and-three-valued-logic-S1, sql-null-semantics-and-three-valued-logic-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-null-semantics-and-three-valued-logic-C2** — In SQL predicate evaluation, a comparison involving `NULL` commonly yields `UNKNOWN` rather than `TRUE` or `FALSE`.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-null-semantics-and-three-valued-logic-S1, sql-null-semantics-and-three-valued-logic-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-null-semantics-and-three-valued-logic-C3** — A `WHERE` clause retains only rows for which its predicate is true, so both false and unknown rows are filtered out.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-null-semantics-and-three-valued-logic-S1, sql-null-semantics-and-three-valued-logic-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-null-semantics-and-three-valued-logic-C4** — The SQL three-valued-logic model is broadly shared, but operators such as MySQL's NULL-safe equality operator `<=>`, coercion rules and type-specific details must be treated as dialect-specific.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-null-semantics-and-three-valued-logic-S2, sql-null-semantics-and-three-valued-logic-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-null-semantics-and-three-valued-logic-C5** — Ordinary equality and inequality comparisons with `NULL` do not return true for a null operand.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-null-semantics-and-three-valued-logic-S2, sql-null-semantics-and-three-valued-logic-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-null-semantics-and-three-valued-logic-S1 — MySQL 8.4 Reference Manual — Working with NULL Values** — 5.3.4.6 Working with NULL Values; IS NULL, IS NOT NULL, comparisons and GROUP BY behavior
  - URL: https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-null-semantics-and-three-valued-logic-S2 — MySQL 8.4 Reference Manual — Comparison Functions and Operators** — 14. comparison functions and operators; NULL-safe equality operator <=>
  - URL: https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html
  - Record section: source-catalogue.json sourceReview (source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Joins, set operations and relationships
**Topic:** `joins-set-operations-and-relationships`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-joins-set-operations-and-relationships-C1** — An INNER JOIN retains matched pairs; an outer join additionally preserves unmatched rows from one side.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-joins-set-operations-and-relationships-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-joins-set-operations-and-relationships-C2** — Predicate placement matters: a right-table condition in WHERE can eliminate NULL-extended rows and turn a LEFT JOIN into an effective inner filter.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-joins-set-operations-and-relationships-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-joins-set-operations-and-relationships-C3** — The filter for paid orders belongs in ON when all customers must remain in the result.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-joins-set-operations-and-relationships-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-joins-set-operations-and-relationships-C4** — Moving `o.status='PAID'` to WHERE rejects those rows because the predicate becomes UNKNOWN for the NULL-extended row.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-joins-set-operations-and-relationships-S1, sql-joins-set-operations-and-relationships-S2, sql-joins-set-operations-and-relationships-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-joins-set-operations-and-relationships-C5** — Verify cardinality, use constraints to express intended uniqueness, and pre-aggregate where necessary.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-joins-set-operations-and-relationships-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-joins-set-operations-and-relationships-S1 — MySQL 8.4 Reference Manual — JOIN Clause** — 15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING
  - URL: https://dev.mysql.com/doc/refman/8.4/en/join.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-joins-set-operations-and-relationships-S2 — MySQL 8.4 Reference Manual — Set Operations with UNION, INTERSECT, and EXCEPT** — 15.2.14 Set Operations with UNION, INTERSECT, and EXCEPT; result ordering and parentheses
  - URL: https://dev.mysql.com/doc/refman/8.4/en/set-operations.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-joins-set-operations-and-relationships-S3 — MySQL 8.4 Reference Manual — FOREIGN KEY Constraints** — 15.1.20.5 FOREIGN KEY Constraints; referential actions and enforcement
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Aggregate functions, GROUP BY and HAVING
**Topic:** `aggregate-functions-group-by-and-having`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-aggregate-functions-group-by-and-having-C1** — GROUP BY partitions input rows into groups; HAVING filters groups after aggregation, while WHERE filters source rows before grouping.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-aggregate-functions-group-by-and-having-S3, sql-aggregate-functions-group-by-and-having-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-aggregate-functions-group-by-and-having-C2** — COUNT(*) counts rows; COUNT(expression) excludes rows where the expression is NULL.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-aggregate-functions-group-by-and-having-S1, sql-aggregate-functions-group-by-and-having-S2, sql-aggregate-functions-group-by-and-having-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-aggregate-functions-group-by-and-having-C3** — Under MySQL ONLY_FULL_GROUP_BY, nonaggregated selected expressions must be grouped or functionally dependent on grouped columns.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-aggregate-functions-group-by-and-having-S2, sql-aggregate-functions-group-by-and-having-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-aggregate-functions-group-by-and-having-C4** — WHERE reduces the input rows before grouping; COUNT(refunded_at) counts only non-NULL refund timestamps; HAVING evaluates the aggregate per region.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-aggregate-functions-group-by-and-having-S1, sql-aggregate-functions-group-by-and-having-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-aggregate-functions-group-by-and-having-C5** — Joining facts to a one-to-many dimension can duplicate facts before aggregation.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-aggregate-functions-group-by-and-having-S1, sql-aggregate-functions-group-by-and-having-S2, sql-aggregate-functions-group-by-and-having-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **sql-aggregate-functions-group-by-and-having-S1 — MySQL 8.4 Reference Manual — Aggregate Function Descriptions** — 14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage
  - URL: https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **sql-aggregate-functions-group-by-and-having-S2 — MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY** — 14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence
  - URL: https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-aggregate-functions-group-by-and-having-S3 — MySQL 8.4 Reference Manual — GROUP BY Modifiers** — 14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING()
  - URL: https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Subqueries, CTEs and recursive queries
**Topic:** `subqueries-ctes-and-recursive-queries`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-subqueries-ctes-and-recursive-queries-C1** — A subquery is a query nested in another SQL expression or table expression.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-subqueries-ctes-and-recursive-queries-S2, sql-subqueries-ctes-and-recursive-queries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-subqueries-ctes-and-recursive-queries-C2** — Scalar subqueries return one column and at most one row; EXISTS tests whether a qualifying row exists; correlated subqueries refer to an outer query row.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-subqueries-ctes-and-recursive-queries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-subqueries-ctes-and-recursive-queries-C3** — A common table expression (CTE) names a query expression for one statement.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-subqueries-ctes-and-recursive-queries-S2, sql-subqueries-ctes-and-recursive-queries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-subqueries-ctes-and-recursive-queries-C4** — A recursive CTE uses an anchor member and recursive member and must have a termination condition.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-subqueries-ctes-and-recursive-queries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-subqueries-ctes-and-recursive-queries-C5** — Each recursive step finds direct reports of rows already in the CTE and increases depth.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-subqueries-ctes-and-recursive-queries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-subqueries-ctes-and-recursive-queries-S1 — MySQL 8.4 Reference Manual — Subqueries** — 15.2.15 Subqueries; scalar, row, table and correlated subqueries
  - URL: https://dev.mysql.com/doc/refman/8.4/en/subqueries.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-subqueries-ctes-and-recursive-queries-S2 — MySQL 8.4 Reference Manual — WITH (Common Table Expressions)** — 15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits
  - URL: https://dev.mysql.com/doc/refman/8.4/en/with.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — INSERT, UPDATE, DELETE and MERGE
**Topic:** `insert-update-delete-and-merge`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-insert-update-delete-and-merge-C1** — ON DUPLICATE KEY UPDATE` is a MySQL upsert extension; `REPLACE` has delete-then-insert semantics and is not a portable synonym for MERGE.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-insert-update-delete-and-merge-S4, sql-insert-update-delete-and-merge-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-insert-update-delete-and-merge-C2** — The incoming row alias is used by MySQL’s upsert syntax, then a bounded UPDATE and DELETE demonstrate separate row-changing operations.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-insert-update-delete-and-merge-S3, sql-insert-update-delete-and-merge-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-insert-update-delete-and-merge-C3** — Upsert behavior depends on the unique keys that conflict and can activate update triggers.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-insert-update-delete-and-merge-S4, sql-insert-update-delete-and-merge-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-insert-update-delete-and-merge-C4** — REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-insert-update-delete-and-merge-S4, sql-insert-update-delete-and-merge-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-insert-update-delete-and-merge-C5** — Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-insert-update-delete-and-merge-S3, sql-insert-update-delete-and-merge-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-insert-update-delete-and-merge-S1 — MySQL 8.4 Reference Manual — INSERT Statement** — 15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement
  - URL: https://dev.mysql.com/doc/refman/8.4/en/insert.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-insert-update-delete-and-merge-S2 — MySQL 8.4 Reference Manual — UPDATE Statement** — 15.2.17 UPDATE Statement; single-table and multiple-table syntax
  - URL: https://dev.mysql.com/doc/refman/8.4/en/update.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-insert-update-delete-and-merge-S3 — MySQL 8.4 Reference Manual — DELETE Statement** — 15.2.2 DELETE Statement; single-table and multiple-table syntax
  - URL: https://dev.mysql.com/doc/refman/8.4/en/delete.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-insert-update-delete-and-merge-S4 — MySQL 8.4 Reference Manual — REPLACE Statement** — 15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior
  - URL: https://dev.mysql.com/doc/refman/8.4/en/replace.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Constraints, keys and data integrity
**Topic:** `constraints-keys-and-data-integrity`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-constraints-keys-and-data-integrity-C1** — A primary key identifies each row; a unique constraint prevents duplicate candidate values; a foreign key enforces a referential relationship; NOT NULL rejects missing values; and CHECK constrains row values.
  - Disposition: `SECTION_MATCHED_WITH_SOURCE_PAGE_EVIDENCE`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-constraints-keys-and-data-integrity-S2, sql-constraints-keys-and-data-integrity-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-constraints-keys-and-data-integrity-C2** — Constraints are the final integrity boundary even when the application performs earlier validation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-constraints-keys-and-data-integrity-S2, sql-constraints-keys-and-data-integrity-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-constraints-keys-and-data-integrity-C3** — In MySQL, use an engine that supports the required constraint behavior and verify enforcement on the declared version.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-constraints-keys-and-data-integrity-S3, sql-constraints-keys-and-data-integrity-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-constraints-keys-and-data-integrity-C4** — The schema enforces unique customer email, nonnegative money-like values and an existing parent customer for each invoice.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-constraints-keys-and-data-integrity-S1, sql-constraints-keys-and-data-integrity-S2, sql-constraints-keys-and-data-integrity-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-constraints-keys-and-data-integrity-C5** — `ON DELETE RESTRICT` prevents removing a customer that still has referencing invoices.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-constraints-keys-and-data-integrity-S1, sql-constraints-keys-and-data-integrity-S2, sql-constraints-keys-and-data-integrity-S3
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.

### Exact topic source sections
- **sql-constraints-keys-and-data-integrity-S1 — MySQL 8.4 Reference Manual — CREATE TABLE Statement** — 15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-table.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `PRIOR_BATCH_BODY_OPENED`
- **sql-constraints-keys-and-data-integrity-S2 — MySQL 8.4 Reference Manual — FOREIGN KEY Constraints** — 15.1.20.5 FOREIGN KEY Constraints; foreign_key_checks and referential actions
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-constraints-keys-and-data-integrity-S3 — MySQL 8.4 Reference Manual — CHECK Constraints** — 15.1.20.6 CHECK Constraints; permitted expressions and enforcement
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Transactions, isolation and locking
**Topic:** `transactions-isolation-and-locking`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-transactions-isolation-and-locking-C1** — InnoDB provides transactional behavior and isolation levels with MVCC and locking.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-transactions-isolation-and-locking-S2, sql-transactions-isolation-and-locking-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-transactions-isolation-and-locking-C2** — REPEATABLE READ is the default InnoDB isolation level in typical MySQL 8.4 configurations; exact reads and locks depend on statement type, index access and isolation.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-transactions-isolation-and-locking-S2, sql-transactions-isolation-and-locking-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-transactions-isolation-and-locking-C3** — FOR UPDATE` is a locking read used inside a transaction for rows to be updated.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-transactions-isolation-and-locking-S2, sql-transactions-isolation-and-locking-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-transactions-isolation-and-locking-C4** — The locking read serializes competing writers for the selected inventory row under the transaction.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-transactions-isolation-and-locking-S3, sql-transactions-isolation-and-locking-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-transactions-isolation-and-locking-C5** — The application should commit only when exactly one unit was reserved and roll back otherwise.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-transactions-isolation-and-locking-S2, sql-transactions-isolation-and-locking-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-transactions-isolation-and-locking-S1 — MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements** — 15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits
  - URL: https://dev.mysql.com/doc/refman/8.4/en/commit.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-transactions-isolation-and-locking-S2 — MySQL 8.4 Reference Manual — Transaction Isolation Levels** — 17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences
  - URL: https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-transactions-isolation-and-locking-S3 — MySQL 8.4 Reference Manual — Consistent Nonlocking Reads** — 17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ
  - URL: https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Indexes, query plans and optimization
**Topic:** `indexes-query-plans-and-optimization`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-indexes-query-plans-and-optimization-C1** — An index is an access structure that can reduce rows examined or provide ordering, but it adds storage and write-maintenance cost.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-indexes-query-plans-and-optimization-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-indexes-query-plans-and-optimization-C2** — Composite indexes are generally most useful from their leftmost prefix; column order must align with selective predicates and required ordering.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-indexes-query-plans-and-optimization-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-indexes-query-plans-and-optimization-C3** — The composite index starts with the two equality predicates and includes the ordering column, giving the optimizer an access path that may reduce filtering and sorting work.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-indexes-query-plans-and-optimization-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-indexes-query-plans-and-optimization-C4** — The actual plan depends on data distribution, statistics, selectivity and chosen access direction.
  - Disposition: `TOPIC_SOURCE_SET_MAPPED_CLAUSE_PINPOINT_PENDING`
  - Mapping confidence: `TOPIC_SOURCE_BUNDLE_FALLBACK`
  - Mapped source IDs: sql-indexes-query-plans-and-optimization-S1, sql-indexes-query-plans-and-optimization-S2
  - Note: This claim is linked to the complete curated source set for its topic because no single section title matched strongly enough; do not imply a single-clause confirmation.
- **sql-indexes-query-plans-and-optimization-C5** — A plausible index can still be ignored when it is not selective or statistics are stale.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-indexes-query-plans-and-optimization-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-indexes-query-plans-and-optimization-S1 — MySQL 8.4 Reference Manual — Optimization and Indexes** — 10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage
  - URL: https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-indexes-query-plans-and-optimization-S2 — MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN** — 10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format
  - URL: https://dev.mysql.com/doc/refman/8.4/en/using-explain.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Views, procedures, triggers and functions
**Topic:** `views-procedures-triggers-and-functions`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-views-procedures-triggers-and-functions-C1** — A view stores a query definition over base tables and can expose a stable projection; it does not automatically provide row-level authorization.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-views-procedures-triggers-and-functions-S3, sql-views-procedures-triggers-and-functions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-views-procedures-triggers-and-functions-C2** — MySQL views cannot use session TEMPORARY tables as their base objects, so the lab uses a regular table in a disposable schema.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-views-procedures-triggers-and-functions-S1, sql-views-procedures-triggers-and-functions-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-views-procedures-triggers-and-functions-C3** — Stored procedures/functions encapsulate database logic with parameter, characteristic and privilege behavior.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-views-procedures-triggers-and-functions-S2, sql-views-procedures-triggers-and-functions-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-views-procedures-triggers-and-functions-C4** — Triggers run in response to table events and can introduce hidden write effects.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-views-procedures-triggers-and-functions-S3, sql-views-procedures-triggers-and-functions-S4
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-views-procedures-triggers-and-functions-C5** — DEFINER and INVOKER security modes affect privilege context and must be reviewed explicitly.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-views-procedures-triggers-and-functions-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-views-procedures-triggers-and-functions-S1 — MySQL 8.4 Reference Manual — CREATE VIEW Statement** — 15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-view.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-views-procedures-triggers-and-functions-S2 — MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements** — 15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-views-procedures-triggers-and-functions-S3 — MySQL 8.4 Reference Manual — CREATE TRIGGER Statement** — 15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references
  - URL: https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-views-procedures-triggers-and-functions-S4 — MySQL 8.4 Reference Manual — Stored Program Restrictions** — 27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions
  - URL: https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## SQL — Window functions and analytical queries
**Topic:** `window-functions-and-analytical-queries`  
**Status:** `CLAIM_TO_SOURCE_REVIEWED_AUTHOR_SIDE`  
**Source-family finding:** MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

### Claim-to-source findings
- **sql-window-functions-and-analytical-queries-C1** — A window function computes a value over rows related to the current row without collapsing the result to one row per group.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-window-functions-and-analytical-queries-S1, sql-window-functions-and-analytical-queries-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-window-functions-and-analytical-queries-C2** — PARTITION BY defines groups; ORDER BY defines sequence within each partition; the frame determines which rows contribute for frame-sensitive functions.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-window-functions-and-analytical-queries-S2, sql-window-functions-and-analytical-queries-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-window-functions-and-analytical-queries-C3** — Ranking functions, navigation functions and aggregate windows solve different analytical tasks.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-window-functions-and-analytical-queries-S1, sql-window-functions-and-analytical-queries-S2
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-window-functions-and-analytical-queries-C4** — The explicit ROWS frame calculates a running total in chronological order; the outer ORDER BY independently defines final display order.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-window-functions-and-analytical-queries-S2, sql-window-functions-and-analytical-queries-S3
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.
- **sql-window-functions-and-analytical-queries-C5** — Default frames can produce peer-aware behavior that differs from a physical row-by-row running total.
  - Disposition: `SECTION_MAPPED_BODY_NOT_OPENED_IN_THIS_PASS`
  - Mapping confidence: `MEDIUM_OR_HIGH_SECTION_TERM_ALIGNMENT`
  - Mapped source IDs: sql-window-functions-and-analytical-queries-S4, sql-window-functions-and-analytical-queries-S1
  - Note: Mapped to the most relevant topic-specific source section(s); keep version, platform and implementation scope explicit.

### Exact topic source sections
- **sql-window-functions-and-analytical-queries-S1 — MySQL 8.4 Reference Manual — Window Function Descriptions** — 14.20.1 Window Function Descriptions; ranking, navigation and value functions
  - URL: https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-window-functions-and-analytical-queries-S2 — MySQL 8.4 Reference Manual — Window Function Concepts and Syntax** — 14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order
  - URL: https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-window-functions-and-analytical-queries-S3 — MySQL 8.4 Reference Manual — Window Function Frame Specification** — 14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries
  - URL: https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`
- **sql-window-functions-and-analytical-queries-S4 — MySQL 8.4 Reference Manual — Named Windows** — 14.20.4 Named Windows; WINDOW clause and reuse
  - URL: https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html
  - Record section: Source sections checked; source-catalogue.json sourceReview (reference.md, source-catalogue.json)
  - Body evidence: `MAPPED_NOT_BODY_VERIFIED`

## Cross-track source caveats

- **python:** `SOURCE_SECTIONS_MAPPED_VERSION_RECONCILIATION_REQUIRED` — The source catalogue targets Python 3.15.2 while local specimens were checked on CPython 3.13.5; the reader returned pre-release 3.15.0rc1/b4 labels on some pages. Do not treat the runtime checks as Python 3.15.2 verification.
- **javascript:** `SOURCE_SECTIONS_MAPPED_HOST_BOUNDARIES_RECORDED` — The catalogue maps ECMAScript 2026 and MDN topic sections; separate ECMAScript semantics from browser and Node host APIs. Exact page-body evidence is limited to the prior sampled review register.
- **java:** `SOURCE_SECTIONS_MAPPED_JAVA_21_BASELINE` — Oracle Java SE 21 JLS/JVMS sections are mapped to the Java 21 baseline. Exact page-body evidence is limited to previously sampled sources; do not overstate all source pages as body-read.
- **c:** `STANDARD_DRAFT_CAVEAT` — WG14 N2176 is a C17 committee ballot draft, not the published ISO/IEC 9899:2018 text. cppreference is secondary; avoid calling N2176 normative ISO text.
- **cpp:** `CXX20_EDITION_CAVEAT` — eel.is is a living working draft, not a frozen C++20 ISO publication. The records also identify WG21 N4860 as the 2020 Draft International Standard; retain the published ISO edition caveat.
- **csharp:** `OFFICIAL_DOCS_ACCESS_WARNING` — Microsoft Learn official source sections are mapped; several pages displayed authorization warnings in the reader. Treat source-body confirmation as partial and retain C# 14/.NET 10 version pins.
- **typescript:** `SOURCE_SECTIONS_MAPPED_LIVING_DOC_VERSION_CAVEAT` — The official TypeScript Handbook is a living document and currently lists TypeScript 6.0; pin compiler version, target and module mode per example. Do not infer all handbook text was body-read in this pass.
- **php:** `SELECTED_ERROR_AND_EXCEPTION_PAGES_BODY_READ` — The official PHP Errors, Exceptions and Throwable pages were readable and used to correct the generic error-handling source. Other PHP manual pages remain mapped with rolling-manual/PHP 8.x version caveats.
- **go:** `OFFICIAL_SOURCE_VERSION_CACHE_MISMATCH` — Go 1.27.4 release is reported by official Go blog/download search results, but the reader cache for go.dev/dl and release history returned Go 1.26.5, and go.dev/doc/go1.27 still labels its page draft. V75 replaces default pkg.go.dev links with go.dev/src package sources; manually reconcile live release pages before publication.
- **rust:** `SOURCE_SECTIONS_MAPPED_TOOLCHAIN_UNAVAILABLE` — The source catalogue maps the current Rust Book stable snapshot (Rust 1.97+, Edition 2024). The Book is explanatory, not the normative language reference; local rustc was unavailable, so no local runtime validation is claimed.
- **kotlin:** `SELECTED_OFFICIAL_DOCS_BODY_READ_VERSION_CAVEAT` — Selected official Kotlin pages were readable. Current docs are Kotlin 2.x, while the linked specification is 1.9-rfc+0.1 and V65 local smoke checks used Kotlin 1.9.0; those checks do not validate the Kotlin 2.x curriculum.
- **swift:** `OFFICIAL_SOURCE_REPOSITORY_MAPPED_DOC_RENDERER_BLOCKED` — Swift DocC pages failed to render. V75 adds exact official swiftlang/swift-book source-file mirrors for each topic, but does not claim all source bodies were independently read. The repository main branch identifies TSPL 6.4 while local code checks used Swift 6.2.1.
- **ruby:** `SELECTED_RUBY_33_PAGES_BODY_READ` — Ruby 3.3 standard-library and GC::Profiler pages were readable. Stale Minitest/Profiler URLs and obsolete Bundler guides were corrected; current Bundler guide links that returned cache misses remain URL-mapped, not body-verified.
- **dart:** `SOURCE_SECTIONS_MAPPED_DART_3X_VERSION_PIN_REQUIRED` — Official Dart language/API source sections are mapped to Dart 3.x; exact SDK patch and target still need a release pin. Do not overstate the complete set of pages as body-read.
- **sql:** `MYSQL_84_SOURCE_SECTIONS_MAPPED` — MySQL 8.4 manual sections are mapped. Clearly label MySQL-specific behavior; do not imply SQL portability. Exact page-body evidence is limited to prior sampled sources.

## Limitations and release handling

- Coverage is complete for all 180 reference records; it does not claim that the separate 180 tutorial and 180 interview records received claim-level review.
- This is an author-side source mapping and selected page-body review, not independent human editorial approval or legal clearance.
- Any source URL labelled MAPPED_NOT_BODY_VERIFIED was not represented as page-body checked.
- Swift DocC book pages were blocked by JavaScript/cache retrieval. V75 added official swiftlang/swift-book source-file links for all relevant LanguageGuide chapters, but did not claim all source bodies were independently read. The repository book identifies TSPL 6.4 while the local tested compiler is Swift 6.2.1.
- C N2176 is a ballot draft, not published ISO/IEC 9899:2018; C++ eel.is is a living working draft, not the published C++20 standard.
- Some Microsoft Learn pages returned relevant excerpts while displaying authorization warnings.
- The published C++20 ISO text and C17 ISO text may require licensed access for final normative clearance.

All 540 learning records remain `DRAFT` and `NOT_PUBLISHED`. No source-review gate was changed by this author-side review.
