# Modules, packages and import system in Python

## Core concept
A module is a namespace created from a source file or another supported module provider. The `import` statement asks Python's import machinery to find and load a module, then binds a name in the importing scope. The machinery uses finders and loaders, and successfully loaded modules are normally cached in `sys.modules`. Importing a package can execute its initialization code, and importing a submodule may also bind names on the parent package.

A regular package commonly contains `__init__.py`; namespace packages can span multiple locations and do not require that file. Absolute imports name a module from the import root. Relative imports are interpreted in package context and are not a general substitute for path manipulation. The current working directory and `sys.path` affect resolution, which is why ambiguous local filenames can shadow standard-library or third-party modules.

The mental model is a search-and-load pipeline followed by name binding. Do not mutate `sys.path` casually, import modules by untrusted user-controlled strings, or execute code merely to inspect an installed package. Organize package boundaries around stable responsibilities and test the package from the same installation/launch mode used in deployment.

## Example
```python
import json

record = json.loads('{"language": "Python", "topics": 12}')
print(record["language"], record["topics"])
print(json.dumps({"active": True}, sort_keys=True))
```

The `import` statement loads the standard-library `json` module and binds it to the local name `json`. The example uses its public API; the import search, module cache and name binding are handled by Python's import machinery.

## Observed output
```text
Python 12
{"active": true}
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A local file named `json.py`, `typing.py` or another imported module can shadow the intended module depending on the import path.
- Relative imports need package context; running an internal package file directly can make that context unavailable.
- Import-time side effects can run in a new process and complicate tests, command-line tools and application startup.

## Common misconceptions
- Treating a directory as a package without understanding regular versus namespace packages.
- Using filesystem path strings as a replacement for Python's import system.
- Assuming `import x.y` always binds the name `y` exactly as `from x import y` would.
- Running a module by file path when its relative imports require package execution context.

## Engineering guidance
- Use a clear package layout and non-conflicting module names.
- Keep package initialization small and avoid expensive side effects in `__init__.py`.
- Prefer explicit absolute imports for application code unless package-relative imports improve internal cohesion.
- Test from an installed package or with `python -m` rather than only from an IDE working directory.

## Sources reviewed
- [Python Language Reference — The import system](https://docs.python.org/3.15/reference/import.html) — §5 The import system; searching; loading; packages; package-relative imports.
- [Python Tutorial — Modules](https://docs.python.org/3.15/tutorial/modules.html) — Modules as scripts; packages; package search path.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
