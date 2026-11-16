# Practical lab: Modules, packages and import system in Python

## Measurable learning outcome
Understand a standard-library import and design a small package whose modules can be launched and imported consistently.

## Prerequisites
Functions, files, directories and basic command-line use.

## Build the example
```python
import json

record = json.loads('{"language": "Python", "topics": 12}')
print(record["language"], record["topics"])
print(json.dumps({"active": True}, sort_keys=True))
```

## Walkthrough
1. Import a standard-library module and call a public function from it.
2. Inspect the module name and explain the name bound by the import statement.
3. Create a package with `__init__.py`, a reusable module and a separate entry-point module.
4. Run the entry point with `python -m package.entry` from the project root.
5. Add a test that imports the reusable module without triggering application startup.

## Observed output
```text
Python 12
{"active": true}
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A local file named `json.py`, `typing.py` or another imported module can shadow the intended module depending on the import path.
- Relative imports need package context; running an internal package file directly can make that context unavailable.
- Import-time side effects can run in a new process and complicate tests, command-line tools and application startup.

## Project exercise
Create a `gradebook` package with a `calculations` module and a `cli` module. Add a test that imports `calculations` and verify that the package does not print or open files on import.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — The import system](https://docs.python.org/3.15/reference/import.html) — §5 The import system; searching; loading; packages; package-relative imports.
- [Python Tutorial — Modules](https://docs.python.org/3.15/tutorial/modules.html) — Modules as scripts; packages; package search path.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record's DRAFT status.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
