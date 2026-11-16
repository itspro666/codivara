# Getting started and execution in Python

## Core concept
A Python program is executed as code blocks, including module bodies, function bodies and class definitions. The interpreter creates execution frames for those blocks. A module run as the top-level program is named `__main__`; importing that same module normally executes its top-level statements under its module name instead. This distinction is why reusable modules should define functions and classes at import time but put command-line startup behind an `if __name__ == "__main__":` guard.

The interpreter is a program launched by the operating system. Command-line options, the current working directory, environment, import path and the selected Python executable influence how a script is found and run. Those are execution-environment concerns, not all language semantics. Prefer `python -m package.module` when you want Python to resolve a module within a package context; invoking a file path directly can give a different `sys.path[0]`.

A useful mental model is: the shell selects an interpreter process, the interpreter locates and compiles source as needed, then executes code blocks in frames with namespaces. A successful launch does not prove that all imports, runtime dependencies, filesystem permissions or external services will be available later.

## Example
```python
def main() -> None:
    print("Codivara script entry")


if __name__ == "__main__":
    main()
```

When this file is executed as the top-level script, its module name is `__main__` and `main()` runs. When imported by another module, the function is defined but the guarded call is skipped. This makes the file importable without triggering command-line behavior.

## Observed output
```text
Codivara script entry
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- Importing a module executes its top-level statements once per module cache entry; import-time network calls, file writes and expensive work create surprising side effects.
- The `__main__` guard does not make code safe to import if side effects already occur before the guard.
- A script can launch successfully and still fail later because its working directory, permissions or dependencies differ.

## Common misconceptions
- Confusing the Python interpreter with the shell or operating system.
- Assuming direct file execution and `-m` package execution always produce identical import paths.
- Putting application startup, prompts or network calls at module import time.

## Engineering guidance
- Pin the interpreter executable and version in development and CI instructions.
- Keep import-time work declarative; put side effects in explicit entry points.
- Use a package-aware launch command for package modules and test both import and script behavior.

## Sources reviewed
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.1 Structure of a program; §4.4 Runtime components.
- [Python Tutorial — Using the Python Interpreter](https://docs.python.org/3.15/tutorial/interpreter.html) — §2.1 Invoking the Interpreter.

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
