# Practical lab: Getting started and execution in Python

## Measurable learning outcome
Create one file that can be imported by tests and also launched as a command-line program without starting twice.

## Prerequisites
A terminal, a Python 3 interpreter and familiarity with functions and module files.

## Build the example
```python
def main() -> None:
    print("Codivara script entry")


if __name__ == "__main__":
    main()
```

## Walkthrough
1. Define the reusable work inside `main()` rather than at module scope.
2. Add the `__main__` guard so only top-level script execution calls the entry point.
3. Run the file directly and observe the entry-point message.
4. Import the file from a second Python process; confirm import defines `main` without printing the message.
5. Repeat with `python -m package.module` when the file belongs to a package.

## Observed output
```text
Codivara script entry
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- Importing a module executes its top-level statements once per module cache entry; import-time network calls, file writes and expensive work create surprising side effects.
- The `__main__` guard does not make code safe to import if side effects already occur before the guard.
- A script can launch successfully and still fail later because its working directory, permissions or dependencies differ.

## Project exercise
Create a small report module that exposes `build_report(rows)` and a CLI `main()`. Add a test that imports `build_report` and prove the test import does not print, prompt or write files.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.1 Structure of a program; §4.4 Runtime components.
- [Python Tutorial — Using the Python Interpreter](https://docs.python.org/3.15/tutorial/interpreter.html) — §2.1 Invoking the Interpreter.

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
