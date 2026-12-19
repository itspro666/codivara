-- Codivara V49: seed Python technologies and topic metadata for the Knowledge Library.
-- Additive and re-runnable: existing technology/topic rows are preserved.
-- This migration creates catalogue metadata only; it does not publish articles,
-- tutorials, interview answers, or alter any content review/publication state.

INSERT INTO technologies (language_id, name, slug, description, active)
SELECT l.id, seed.name, seed.slug, seed.description, TRUE
FROM languages l
JOIN (
    SELECT 'Core Python' AS name, 'core-python' AS slug, 'Python syntax, names, built-in types, operators and control flow.' AS description
    UNION ALL
    SELECT 'Python Functions' AS name, 'python-functions' AS slug, 'Function design, arguments, scope, closures, decorators and callable behavior.' AS description
    UNION ALL
    SELECT 'Python Object-Oriented Programming' AS name, 'python-oop' AS slug, 'Classes, inheritance, composition, data model and object protocols.' AS description
    UNION ALL
    SELECT 'Python Collections' AS name, 'python-collections' AS slug, 'Sequences, mappings, sets, comprehensions and collection trade-offs.' AS description
    UNION ALL
    SELECT 'Python Modules and Packaging' AS name, 'python-modules-packaging' AS slug, 'Imports, packages, environments, dependency management and distribution.' AS description
    UNION ALL
    SELECT 'Python Exceptions and I/O' AS name, 'python-exceptions-io' AS slug, 'Exception design, files, streams, context managers and resource handling.' AS description
    UNION ALL
    SELECT 'Python Iteration and Generators' AS name, 'python-iteration-generators' AS slug, 'Iterables, iterators, generators, lazy evaluation and asynchronous iteration.' AS description
    UNION ALL
    SELECT 'Python Concurrency and Asyncio' AS name, 'python-concurrency-asyncio' AS slug, 'Threads, processes, futures, asyncio and concurrency trade-offs.' AS description
    UNION ALL
    SELECT 'Python Testing and Quality' AS name, 'python-testing-quality' AS slug, 'Unit testing, pytest, mocking, debugging, typing and code quality.' AS description
    UNION ALL
    SELECT 'Python Data Formats and Persistence' AS name, 'python-data-persistence' AS slug, 'JSON, CSV, serialization, SQLite, DB-API and transaction basics.' AS description
    UNION ALL
    SELECT 'Python Runtime and Performance' AS name, 'python-runtime-performance' AS slug, 'CPython runtime concepts, memory behavior, profiling and optimization.' AS description
    UNION ALL
    SELECT 'Python Standard Library' AS name, 'python-standard-library' AS slug, 'Practical standard-library modules for dates, paths, logging, networking and automation.' AS description
) seed
WHERE l.slug = 'python'
  AND NOT EXISTS (
      SELECT 1 FROM technologies existing
      WHERE existing.language_id = l.id AND existing.slug = seed.slug
  );

INSERT INTO topics (technology_id, title, slug, description, sort_order, active)
SELECT tech.id, seed.title, seed.slug, seed.description, seed.sort_order, TRUE
FROM technologies tech
JOIN languages lang ON lang.id = tech.language_id
JOIN (
    SELECT 'core-python' AS technology_slug, 'Syntax, indentation and execution' AS title, 'syntax-indentation-execution' AS slug, 'Study syntax, indentation and execution in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'core-python' AS technology_slug, 'Variables, names and assignment' AS title, 'variables-names-assignment' AS slug, 'Study variables, names and assignment in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'core-python' AS technology_slug, 'Built-in types and type conversion' AS title, 'built-in-types-conversion' AS slug, 'Study built-in types and type conversion in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'core-python' AS technology_slug, 'Expressions, operators and control flow' AS title, 'expressions-operators-control-flow' AS slug, 'Study expressions, operators and control flow in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-functions' AS technology_slug, 'Defining functions and return values' AS title, 'defining-functions-return-values' AS slug, 'Study defining functions and return values in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-functions' AS technology_slug, 'Arguments, parameters and unpacking' AS title, 'arguments-parameters-unpacking' AS slug, 'Study arguments, parameters and unpacking in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-functions' AS technology_slug, 'Scope, closures and nonlocal' AS title, 'scope-closures-nonlocal' AS slug, 'Study scope, closures and nonlocal in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-functions' AS technology_slug, 'Decorators and callable objects' AS title, 'decorators-callable-objects' AS slug, 'Study decorators and callable objects in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-oop' AS technology_slug, 'Classes, instances and attributes' AS title, 'classes-instances-attributes' AS slug, 'Study classes, instances and attributes in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-oop' AS technology_slug, 'Inheritance, composition and MRO' AS title, 'inheritance-composition-mro' AS slug, 'Study inheritance, composition and mro in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-oop' AS technology_slug, 'Properties, descriptors and dataclasses' AS title, 'properties-descriptors-dataclasses' AS slug, 'Study properties, descriptors and dataclasses in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-oop' AS technology_slug, 'Special methods and data model' AS title, 'special-methods-data-model' AS slug, 'Study special methods and data model in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-collections' AS technology_slug, 'Lists, tuples and sequence operations' AS title, 'lists-tuples-sequences' AS slug, 'Study lists, tuples and sequence operations in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-collections' AS technology_slug, 'Dictionaries and mapping operations' AS title, 'dictionaries-mappings' AS slug, 'Study dictionaries and mapping operations in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-collections' AS technology_slug, 'Sets, frozensets and set algebra' AS title, 'sets-frozensets-algebra' AS slug, 'Study sets, frozensets and set algebra in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-collections' AS technology_slug, 'Comprehensions and collection trade-offs' AS title, 'comprehensions-collection-tradeoffs' AS slug, 'Study comprehensions and collection trade-offs in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-modules-packaging' AS technology_slug, 'Modules, imports and import resolution' AS title, 'modules-imports-resolution' AS slug, 'Study modules, imports and import resolution in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-modules-packaging' AS technology_slug, 'Packages and package structure' AS title, 'packages-structure' AS slug, 'Study packages and package structure in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-modules-packaging' AS technology_slug, 'Virtual environments and dependency management' AS title, 'virtual-environments-dependencies' AS slug, 'Study virtual environments and dependency management in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-modules-packaging' AS technology_slug, 'pyproject.toml, wheels and distribution' AS title, 'pyproject-wheels-distribution' AS slug, 'Study pyproject.toml, wheels and distribution in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-exceptions-io' AS technology_slug, 'Exception hierarchy and handling' AS title, 'exception-hierarchy-handling' AS slug, 'Study exception hierarchy and handling in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-exceptions-io' AS technology_slug, 'Custom exceptions and exception chaining' AS title, 'custom-exceptions-chaining' AS slug, 'Study custom exceptions and exception chaining in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-exceptions-io' AS technology_slug, 'Files, paths and text encodings' AS title, 'files-paths-encodings' AS slug, 'Study files, paths and text encodings in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-exceptions-io' AS technology_slug, 'Context managers and resource cleanup' AS title, 'context-managers-resource-cleanup' AS slug, 'Study context managers and resource cleanup in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-iteration-generators' AS technology_slug, 'Iterable and iterator protocols' AS title, 'iterable-iterator-protocols' AS slug, 'Study iterable and iterator protocols in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-iteration-generators' AS technology_slug, 'Generator functions and yield' AS title, 'generator-functions-yield' AS slug, 'Study generator functions and yield in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-iteration-generators' AS technology_slug, 'Generator expressions and lazy evaluation' AS title, 'generator-expressions-lazy-evaluation' AS slug, 'Study generator expressions and lazy evaluation in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-iteration-generators' AS technology_slug, 'Async iterators and asynchronous generators' AS title, 'async-iterators-generators' AS slug, 'Study async iterators and asynchronous generators in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-concurrency-asyncio' AS technology_slug, 'Threading and shared-state safety' AS title, 'threading-shared-state' AS slug, 'Study threading and shared-state safety in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-concurrency-asyncio' AS technology_slug, 'Multiprocessing and process pools' AS title, 'multiprocessing-process-pools' AS slug, 'Study multiprocessing and process pools in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-concurrency-asyncio' AS technology_slug, 'Futures and concurrent execution' AS title, 'futures-concurrent-execution' AS slug, 'Study futures and concurrent execution in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-concurrency-asyncio' AS technology_slug, 'asyncio tasks, cancellation and synchronization' AS title, 'asyncio-tasks-cancellation' AS slug, 'Study asyncio tasks, cancellation and synchronization in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-testing-quality' AS technology_slug, 'unittest and test discovery' AS title, 'unittest-test-discovery' AS slug, 'Study unittest and test discovery in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-testing-quality' AS technology_slug, 'pytest fixtures and parametrization' AS title, 'pytest-fixtures-parametrization' AS slug, 'Study pytest fixtures and parametrization in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-testing-quality' AS technology_slug, 'Mocking, patching and isolation' AS title, 'mocking-patching-isolation' AS slug, 'Study mocking, patching and isolation in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-testing-quality' AS technology_slug, 'Debugging, type checking and quality tools' AS title, 'debugging-type-checking-quality' AS slug, 'Study debugging, type checking and quality tools in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-data-persistence' AS technology_slug, 'JSON and structured data' AS title, 'json-structured-data' AS slug, 'Study json and structured data in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-data-persistence' AS technology_slug, 'CSV and tabular files' AS title, 'csv-tabular-files' AS slug, 'Study csv and tabular files in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-data-persistence' AS technology_slug, 'SQLite and Python DB-API' AS title, 'sqlite-python-dbapi' AS slug, 'Study sqlite and python db-api in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-data-persistence' AS technology_slug, 'Transactions, serialization and data integrity' AS title, 'transactions-serialization-integrity' AS slug, 'Study transactions, serialization and data integrity in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-runtime-performance' AS technology_slug, 'Python implementations and CPython overview' AS title, 'implementations-cpython-overview' AS slug, 'Study python implementations and cpython overview in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-runtime-performance' AS technology_slug, 'Object lifetime and memory management' AS title, 'object-lifetime-memory' AS slug, 'Study object lifetime and memory management in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-runtime-performance' AS technology_slug, 'Profiling and measuring performance' AS title, 'profiling-measuring-performance' AS slug, 'Study profiling and measuring performance in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-runtime-performance' AS technology_slug, 'Optimization, caching and algorithmic cost' AS title, 'optimization-caching-cost' AS slug, 'Study optimization, caching and algorithmic cost in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
    UNION ALL
    SELECT 'python-standard-library' AS technology_slug, 'pathlib, os and filesystem operations' AS title, 'pathlib-os-filesystem' AS slug, 'Study pathlib, os and filesystem operations in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 1 AS sort_order
    UNION ALL
    SELECT 'python-standard-library' AS technology_slug, 'datetime, time and time zones' AS title, 'datetime-time-timezones' AS slug, 'Study datetime, time and time zones in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 2 AS sort_order
    UNION ALL
    SELECT 'python-standard-library' AS technology_slug, 'logging, configuration and diagnostics' AS title, 'logging-configuration-diagnostics' AS slug, 'Study logging, configuration and diagnostics in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 3 AS sort_order
    UNION ALL
    SELECT 'python-standard-library' AS technology_slug, 'subprocess, HTTP clients and automation' AS title, 'subprocess-http-automation' AS slug, 'Study subprocess, http clients and automation in Python, including core concepts, practical usage, edge cases and engineering trade-offs.' AS description, 4 AS sort_order
) seed ON seed.technology_slug = tech.slug
WHERE lang.slug = 'python'
  AND NOT EXISTS (
      SELECT 1 FROM topics existing
      WHERE existing.technology_id = tech.id AND existing.slug = seed.slug
  );
