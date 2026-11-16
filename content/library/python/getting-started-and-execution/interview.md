# Interview preparation: Getting started and execution in Python

## Interview question
What is the purpose of the `if __name__ == "__main__":` guard, and what still executes when a module is imported?

## Interview-ready short answer
Python assigns `__main__` to the module used as the top-level program. The guard runs startup code only in that case; module-level statements above the guard still execute during import.

## Detailed technical answer
A module is a code block with its own global namespace. When a file is executed as the program, its `__name__` is `__main__`; when imported, the module is normally named by its import name and cached in `sys.modules`. A guard around the entry-point call keeps reusable definitions importable without launching the application. It does not suppress other top-level code, so imports should avoid hidden side effects. For package applications, `python -m package.module` uses the import machinery and can establish package context more consistently than running an internal file path directly. The correct choice depends on packaging and deployment, not on a universal rule that one command is always superior.

## Misconceptions and probing points
- Confusing the Python interpreter with the shell or operating system.
- Assuming direct file execution and `-m` package execution always produce identical import paths.
- Putting application startup, prompts or network calls at module import time.

## Follow-up questions
1. Why can direct execution of a package file break a relative import?
2. What does Python place in `sys.modules`, and how does it affect repeated imports?
3. Which work belongs at import time and which belongs in `main()`?
4. How would you test import side effects?

## Interviewer intent
Checks whether a candidate understands Python's module execution model and can design import-safe application entry points rather than memorizing the guard syntax.

## Source basis
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.1 Structure of a program; §4.4 Runtime components.
- [Python Tutorial — Using the Python Interpreter](https://docs.python.org/3.15/tutorial/interpreter.html) — §2.1 Invoking the Interpreter.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
