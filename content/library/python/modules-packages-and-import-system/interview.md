# Interview preparation: Modules, packages and import system in Python

## Interview question
Describe the main steps Python performs when an import statement loads a package module.

## Interview-ready short answer
Python's import machinery searches for a module using finders, loads it with a loader, caches it in `sys.modules` and binds a name in the importing scope. Package context affects relative imports and parent-package behavior.

## Detailed technical answer
An import is not merely a filesystem read. Python consults the import system, including meta-path finders and path-based finders, to locate a module specification. A loader creates or executes the module, and the module object is commonly cached in `sys.modules` so later imports reuse it. Packages establish a namespace for submodules; regular packages usually include `__init__.py`, while namespace packages can aggregate portions from multiple locations. Relative imports are resolved from the current package, so launching a nested file directly can change or remove that context. Import path shadowing and top-level side effects are common causes of hard-to-reproduce defects. Package code should use stable names, small initialization routines and deployment-like tests.

## Misconceptions and probing points
- Treating a directory as a package without understanding regular versus namespace packages.
- Using filesystem path strings as a replacement for Python's import system.
- Assuming `import x.y` always binds the name `y` exactly as `from x import y` would.
- Running a module by file path when its relative imports require package execution context.

## Follow-up questions
1. What is the role of `sys.modules`?
2. How do namespace packages differ from regular packages?
3. Why can a relative import fail when a file is executed directly?
4. What risks are introduced by modifying `sys.path` at runtime?

## Interviewer intent
Tests the candidate's ability to explain Python's search/load/bind model and build packages that behave consistently across tests, command-line execution and deployment.

## Source basis
- [Python Language Reference — The import system](https://docs.python.org/3.15/reference/import.html) — §5 The import system; searching; loading; packages; package-relative imports.
- [Python Tutorial — Modules](https://docs.python.org/3.15/tutorial/modules.html) — Modules as scripts; packages; package search path.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
