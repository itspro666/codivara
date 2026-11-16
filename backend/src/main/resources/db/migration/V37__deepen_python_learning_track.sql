-- Codivara V37: source-reviewed and deepened Python track content.
-- Additive update only. It preserves IDs and all DRAFT/review/publication states.
-- All updates are restricted to existing Python records that are still DRAFT.
SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Getting started and execution, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Getting started and execution in Python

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
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def main() -> None:
    print("Codivara script entry")


if __name__ == "__main__":
    main()',
    x.expected_output='Codivara script entry
', x.explanation='When this file is executed as the top-level script, its module name is `__main__` and `main()` runs. When imported by another module, the function is defined but the guarded call is skipped. This makes the file importable without triggering command-line behavior.',
    x.common_mistakes='Confusing the Python interpreter with the shell or operating system.
Assuming direct file execution and `-m` package execution always produce identical import paths.
Putting application startup, prompts or network calls at module import time.', x.best_practices='Pin the interpreter executable and version in development and CI instructions.
Keep import-time work declarative; put side effects in explicit entry points.
Use a package-aware launch command for package modules and test both import and script behavior.',
    x.official_source_url='https://docs.python.org/3.15/reference/executionmodel.html', x.code_sha256='7987c69cfcdde20beeaf9e711c358389c00ba5192ab75f90fde663543c8f9000'
WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND x.slug='getting-started-and-execution-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Getting started and execution, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='BEGINNER', x.estimated_minutes=35, x.prerequisites='A terminal, a Python 3 interpreter and familiarity with functions and module files.',
    x.content_markdown='# Practical lab: Getting started and execution in Python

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

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def main() -> None:
    print("Codivara script entry")


if __name__ == "__main__":
    main()',
    x.expected_output='Codivara script entry
', x.walkthrough='Define the reusable work inside `main()` rather than at module scope.
Add the `__main__` guard so only top-level script execution calls the entry point.
Run the file directly and observe the entry-point message.
Import the file from a second Python process; confirm import defines `main` without printing the message.
Repeat with `python -m package.module` when the file belongs to a package.', x.project_exercise='Create a small report module that exposes `build_report(rows)` and a CLI `main()`. Add a test that imports `build_report` and prove the test import does not print, prompt or write files.',
    x.official_source_url='https://docs.python.org/3.15/reference/executionmodel.html', x.code_sha256='7987c69cfcdde20beeaf9e711c358389c00ba5192ab75f90fde663543c8f9000'
WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND x.slug='getting-started-and-execution-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='What is the purpose of the `if __name__ == "__main__":` guard, and what still executes when a module is imported?', x.short_answer='Python assigns `__main__` to the module used as the top-level program. The guard runs startup code only in that case; module-level statements above the guard still execute during import.', x.detailed_answer='A module is a code block with its own global namespace. When a file is executed as the program, its `__name__` is `__main__`; when imported, the module is normally named by its import name and cached in `sys.modules`. A guard around the entry-point call keeps reusable definitions importable without launching the application. It does not suppress other top-level code, so imports should avoid hidden side effects. For package applications, `python -m package.module` uses the import machinery and can establish package context more consistently than running an internal file path directly. The correct choice depends on packaging and deployment, not on a universal rule that one command is always superior.',
    x.difficulty='BEGINNER', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why can direct execution of a package file break a relative import?
What does Python place in `sys.modules`, and how does it affect repeated imports?
Which work belongs at import time and which belongs in `main()`?
How would you test import side effects?', x.interviewer_intent='Checks whether a candidate understands Python''s module execution model and can design import-safe application entry points rather than memorizing the guard syntax.',
    x.official_source_url='https://docs.python.org/3.15/reference/executionmodel.html'
WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND x.slug='getting-started-and-execution-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Execution model', s.source_url='https://docs.python.org/3.15/reference/executionmodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§4.1 Structure of a program; §4.4 Runtime components',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Using the Python Interpreter','https://docs.python.org/3.15/tutorial/interpreter.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§2.1 Invoking the Interpreter','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/interpreter.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Execution model', s.source_url='https://docs.python.org/3.15/reference/executionmodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§4.1 Structure of a program; §4.4 Runtime components',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Using the Python Interpreter','https://docs.python.org/3.15/tutorial/interpreter.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§2.1 Invoking the Interpreter','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/interpreter.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Execution model', s.source_url='https://docs.python.org/3.15/reference/executionmodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§4.1 Structure of a program; §4.4 Runtime components',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Using the Python Interpreter','https://docs.python.org/3.15/tutorial/interpreter.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§2.1 Invoking the Interpreter','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='getting-started-and-execution' AND c.slug='getting-started-and-execution-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/interpreter.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Names, objects and built-in types, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Names, objects and built-in types in Python

## Core concept
Python variables are names bound to objects; assignment does not copy an object. Every object has an identity, a type and a value. Identity remains stable during an object''s lifetime, while the value of a mutable object can change. A list, for example, can be modified in place; a tuple cannot have its item references replaced, although a tuple may contain a mutable object whose own state changes.

Equality (`==`) asks whether two values compare equal. Identity (`is`) asks whether two expressions refer to the same object. Use identity checks for singletons such as `None`, not as a substitute for value comparison. A type controls supported operations, and built-in types have documented behavior for truth testing, comparison, iteration and mutability.

The key mental model is a graph of names and references pointing to objects. Two names may point to one mutable object, so a mutation through either name is visible through the other. A shallow copy creates a new outer container but still shares nested objects; deep copying has different cost and semantics and should not be automatic.

## Example
```python
original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])
```

The assignment to `alias` binds a second name to the same list. Appending through `alias` mutates that shared object. Identity and equality are both true here, but they answer different questions.

## Observed output
```text
[''red'', ''blue'']
True
True
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- `is` may appear true for some equal immutable values because implementations can reuse objects; never rely on interning for program logic.
- A tuple is immutable as a container, but an object stored inside it may still be mutable.
- `bool` is a subclass of `int`; validation that requires an integer but forbids booleans should test for `bool` explicitly.

## Common misconceptions
- Assuming `b = a` creates an independent copy.
- Using `is` to compare strings, numbers or container values.
- Calling a tuple containing a list deeply immutable.
- Assuming all objects are truthy or that a false-like value is necessarily `None`.

## Engineering guidance
- Document whether a function mutates an input or returns a new value.
- Use immutable value objects where shared mutation would be risky.
- Use `is None` for sentinel checks and `==` for value equality.
- Choose shallow or deep copying based on the nested ownership model.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.1 Objects, values and types.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])',
    x.expected_output='[''red'', ''blue'']
True
True
', x.explanation='The assignment to `alias` binds a second name to the same list. Appending through `alias` mutates that shared object. Identity and equality are both true here, but they answer different questions.',
    x.common_mistakes='Assuming `b = a` creates an independent copy.
Using `is` to compare strings, numbers or container values.
Calling a tuple containing a list deeply immutable.
Assuming all objects are truthy or that a false-like value is necessarily `None`.', x.best_practices='Document whether a function mutates an input or returns a new value.
Use immutable value objects where shared mutation would be risky.
Use `is None` for sentinel checks and `==` for value equality.
Choose shallow or deep copying based on the nested ownership model.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='f0208c27ac4940f3125f459c3e5e46260c559e2720baf7eb2dd11c62925c5e10'
WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND x.slug='names-objects-and-built-in-types-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Names, objects and built-in types, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='BEGINNER', x.estimated_minutes=35, x.prerequisites='Basic Python assignment, lists, tuples and function calls.',
    x.content_markdown='# Practical lab: Names, objects and built-in types in Python

## Measurable learning outcome
Predict aliasing and mutation behavior, then write a defensive function that does not unexpectedly mutate caller-owned data.

## Prerequisites
Basic Python assignment, lists, tuples and function calls.

## Build the example
```python
original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])
```

## Walkthrough
1. Bind two names to one list and inspect identity with `is`.
2. Mutate through the second name and inspect the first name.
3. Create a shallow copy with `list(original)` and show that the outer list is different.
4. Add a nested list to the source and demonstrate that a shallow copy still shares that inner list.
5. Choose an explicit copy or immutable representation for the function''s ownership contract.

## Observed output
```text
[''red'', ''blue'']
True
True
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- `is` may appear true for some equal immutable values because implementations can reuse objects; never rely on interning for program logic.
- A tuple is immutable as a container, but an object stored inside it may still be mutable.
- `bool` is a subclass of `int`; validation that requires an integer but forbids booleans should test for `bool` explicitly.

## Project exercise
Implement `normalise_tags(tags)` so it returns a new list of stripped, non-empty tags without mutating the caller''s list. Test empty input, whitespace-only values and repeated references to the original list.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.1 Objects, values and types.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Truth Value Testing; Numeric Types; Sequence Types; Mapping Types.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='original = ["red"]
alias = original
alias.append("blue")

print(original)
print(original is alias)
print(original == ["red", "blue"])',
    x.expected_output='[''red'', ''blue'']
True
True
', x.walkthrough='Bind two names to one list and inspect identity with `is`.
Mutate through the second name and inspect the first name.
Create a shallow copy with `list(original)` and show that the outer list is different.
Add a nested list to the source and demonstrate that a shallow copy still shares that inner list.
Choose an explicit copy or immutable representation for the function''s ownership contract.', x.project_exercise='Implement `normalise_tags(tags)` so it returns a new list of stripped, non-empty tags without mutating the caller''s list. Test empty input, whitespace-only values and repeated references to the original list.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='f0208c27ac4940f3125f459c3e5e46260c559e2720baf7eb2dd11c62925c5e10'
WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND x.slug='names-objects-and-built-in-types-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='Explain the difference between assignment, equality, identity and copying for a mutable Python object.', x.short_answer='Assignment binds another name to an object; `==` compares values, `is` compares identity, and copying creates another object at some level. A shallow copy does not recursively copy nested objects.', x.detailed_answer='Python''s data model represents program data as objects. Names are bindings, not boxes that own independent values. When two names reference one list, an in-place mutation through either name is visible through both. Equality is delegated to the operands'' comparison behavior and can be customized; identity is an object-identity test. Use `is None` for the singleton sentinel, but use `==` for ordinary value comparison. Copying needs an explicit depth decision: a shallow list copy creates a new outer list but preserves references to nested values. Deep copying can be expensive or inappropriate for objects representing files, sockets, caches or other external resources. API design should state mutation and ownership expectations.',
    x.difficulty='BEGINNER', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why is `is` appropriate for `None` but not string equality?
What does a shallow copy do to a list of lists?
How can a function avoid mutating a caller-owned list?
Why can `bool` pass an `isinstance(value, int)` check?', x.interviewer_intent='Tests precise reasoning about Python''s object model and whether the candidate can identify aliasing bugs and choose an appropriate API ownership contract.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html'
WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND x.slug='names-objects-and-built-in-types-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.1 Objects, values and types',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Truth Value Testing; Numeric Types; Sequence Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.1 Objects, values and types',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Truth Value Testing; Numeric Types; Sequence Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.1 Objects, values and types',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Truth Value Testing; Numeric Types; Sequence Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='names-objects-and-built-in-types' AND c.slug='names-objects-and-built-in-types-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Expressions, operators and control flow, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Expressions, operators and control flow in Python

## Core concept
An expression produces a value; a statement performs an action such as binding a name or selecting a control-flow path. Python defines operator precedence, associativity and evaluation behavior. Parentheses should be used when they make business rules easier to read, even when precedence is already known. Comparisons can be chained (`low <= value < high`) and are not simply textual rewrites into independent comparisons.

The Boolean operators `and` and `or` short-circuit: the right operand is evaluated only when needed. They return one of their operands rather than necessarily returning a `bool`, which is useful for fallback expressions but can surprise code that expects a strict Boolean. Conditions use truth-value testing, so empty containers and numeric zero are false-like; a check for presence should be chosen carefully when zero or an empty string is a valid value.

`if`, `for` and `while` compound statements control execution. A `for` loop requests items from an iterator until it is exhausted; it is not limited to numeric ranges. A `while` loop repeats while its condition is truthy and needs a progress condition or explicit exit to avoid an infinite loop. Validate inputs before applying business rules, and test exact boundaries.

## Example
```python
def discount_cents(subtotal_cents: int, member: bool) -> int:
    if subtotal_cents < 0:
        raise ValueError("subtotal cannot be negative")
    if member or subtotal_cents >= 10_000:
        return subtotal_cents * 9 // 10
    return subtotal_cents


for subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):
    print(discount_cents(subtotal, member))
```

The rule has an explicit invalid-input path and a threshold boundary. Integer cents avoid introducing binary floating-point rounding into this illustrative money calculation. The `or` expression short-circuits when `member` is already true.

## Observed output
```text
8000
7200
9000
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A total of exactly 10,000 cents qualifies because the condition is `>=`, not `>`.
- Negative values are rejected before the discount rule is evaluated.
- Truth-value testing treats zero and empty containers as false; use explicit `is None` or length checks when those values are meaningful.

## Common misconceptions
- Forgetting operator precedence or relying on an opaque compound condition.
- Using `or` as if it always returned `True` or `False`.
- Using floating-point values for exact currency arithmetic without a rounding policy.
- Writing loops without a termination condition or progress invariant.

## Engineering guidance
- Name complex conditions and split rules into small functions.
- Test values immediately below, at and above every threshold.
- Use integer minor units or `decimal.Decimal` for monetary calculations.
- Prefer `for` over manually managed index loops when iterating an iterable.

## Sources reviewed
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.1 if; §8.2 while; §8.3 for.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def discount_cents(subtotal_cents: int, member: bool) -> int:
    if subtotal_cents < 0:
        raise ValueError("subtotal cannot be negative")
    if member or subtotal_cents >= 10_000:
        return subtotal_cents * 9 // 10
    return subtotal_cents


for subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):
    print(discount_cents(subtotal, member))',
    x.expected_output='8000
7200
9000
', x.explanation='The rule has an explicit invalid-input path and a threshold boundary. Integer cents avoid introducing binary floating-point rounding into this illustrative money calculation. The `or` expression short-circuits when `member` is already true.',
    x.common_mistakes='Forgetting operator precedence or relying on an opaque compound condition.
Using `or` as if it always returned `True` or `False`.
Using floating-point values for exact currency arithmetic without a rounding policy.
Writing loops without a termination condition or progress invariant.', x.best_practices='Name complex conditions and split rules into small functions.
Test values immediately below, at and above every threshold.
Use integer minor units or `decimal.Decimal` for monetary calculations.
Prefer `for` over manually managed index loops when iterating an iterable.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='1616f28964d5d267e1752b3e7f8eeb2e55e7e9035e3eafb25c639b9cb7d61671'
WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Expressions, operators and control flow, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='BEGINNER', x.estimated_minutes=35, x.prerequisites='Integer values, Boolean expressions, function definitions and `for` loops.',
    x.content_markdown='# Practical lab: Expressions, operators and control flow in Python

## Measurable learning outcome
Encode a business rule with an explicit validation path and prove its threshold behavior using boundary tests.

## Prerequisites
Integer values, Boolean expressions, function definitions and `for` loops.

## Build the example
```python
def discount_cents(subtotal_cents: int, member: bool) -> int:
    if subtotal_cents < 0:
        raise ValueError("subtotal cannot be negative")
    if member or subtotal_cents >= 10_000:
        return subtotal_cents * 9 // 10
    return subtotal_cents


for subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):
    print(discount_cents(subtotal, member))
```

## Walkthrough
1. Read the function contract: the input is a non-negative integer number of cents.
2. Trace each input through validation and the short-circuiting membership/threshold condition.
3. Run the three included examples and compare their results to the rule.
4. Add tests for -1, 9,999, 10,000 and 10,001 cents.
5. Refactor the condition into a named predicate only if it improves readability without changing behavior.

## Observed output
```text
8000
7200
9000
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A total of exactly 10,000 cents qualifies because the condition is `>=`, not `>`.
- Negative values are rejected before the discount rule is evaluated.
- Truth-value testing treats zero and empty containers as false; use explicit `is None` or length checks when those values are meaningful.

## Project exercise
Add a maximum discount cap and a separate rule for an empty cart. Specify how the new rules interact, then add tests for every boundary and for both Boolean branches.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — Arithmetic conversions; Boolean operations; Comparisons; Operator precedence.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.1 if; §8.2 while; §8.3 for.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def discount_cents(subtotal_cents: int, member: bool) -> int:
    if subtotal_cents < 0:
        raise ValueError("subtotal cannot be negative")
    if member or subtotal_cents >= 10_000:
        return subtotal_cents * 9 // 10
    return subtotal_cents


for subtotal, member in ((8_000, False), (8_000, True), (10_000, False)):
    print(discount_cents(subtotal, member))',
    x.expected_output='8000
7200
9000
', x.walkthrough='Read the function contract: the input is a non-negative integer number of cents.
Trace each input through validation and the short-circuiting membership/threshold condition.
Run the three included examples and compare their results to the rule.
Add tests for -1, 9,999, 10,000 and 10,001 cents.
Refactor the condition into a named predicate only if it improves readability without changing behavior.', x.project_exercise='Add a maximum discount cap and a separate rule for an empty cart. Specify how the new rules interact, then add tests for every boundary and for both Boolean branches.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='1616f28964d5d267e1752b3e7f8eeb2e55e7e9035e3eafb25c639b9cb7d61671'
WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='How do Python''s `and` and `or` operators evaluate, and how would you test a threshold-based control-flow rule?', x.short_answer='`and` and `or` short-circuit and return one of their operands. A reliable threshold rule validates inputs first, makes boundary operators explicit and tests values below, at and above the boundary.', x.detailed_answer='Python conditions use truth-value testing, not just literal `True` or `False`. `and` evaluates its right operand only when the left operand is truthy; `or` evaluates its right operand only when the left operand is false-like. The result is an operand, so an expression such as `value or fallback` may return a non-Boolean object. `if`, `for` and `while` control execution using expressions and suites. Chained comparisons evaluate the shared operand once and express range checks clearly. For business rules, reject invalid inputs before evaluating a decision, make inclusive/exclusive boundaries deliberate, and test values immediately below, exactly at and immediately above thresholds. Avoid floats for exact financial amounts unless a decimal and rounding policy is defined.',
    x.difficulty='BEGINNER', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why does `value or default` replace a valid zero?
How does a chained comparison differ from an `and` expression?
What is the difference between iterating a list and iterating `range(len(list))`?
How do you detect an off-by-one threshold defect?', x.interviewer_intent='Assesses operator semantics, readable control-flow design and the candidate''s method for finding boundary defects in business logic.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html'
WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND x.slug='expressions-operators-and-control-flow-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Arithmetic conversions; Boolean operations; Comparisons; Operator precedence',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§8.1 if; §8.2 while; §8.3 for','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Arithmetic conversions; Boolean operations; Comparisons; Operator precedence',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§8.1 if; §8.2 while; §8.3 for','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Arithmetic conversions; Boolean operations; Comparisons; Operator precedence',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§8.1 if; §8.2 while; §8.3 for','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='expressions-operators-and-control-flow' AND c.slug='expressions-operators-and-control-flow-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Functions, scope and closures, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Functions, scope and closures in Python

## Core concept
A function definition creates a function object and binds it to a name. Calling it creates a new execution frame with local bindings for parameters and local variables. Python resolves names using the nested-scope rules commonly summarized as Local, Enclosing, Global and Builtins (LEGB). A name assigned anywhere in a function body is normally treated as local throughout that function unless declared `global` or `nonlocal`. Reading such a name before its local binding can raise `UnboundLocalError`.

A closure is a function together with references to bindings from an enclosing scope. It does not freeze a copy of each value; it retains access to the captured cell. `nonlocal` lets an inner function rebind a name in the nearest enclosing function scope, while `global` targets the module namespace. Default argument expressions are evaluated when the `def` statement executes, not on every call, so mutable defaults can accidentally share state.

Functions should have explicit input/output contracts, avoid hidden shared state and raise meaningful exceptions for invalid input. Type annotations document intent and support external tools but do not generally enforce runtime types. Keep callbacks and closures short enough that their captured state and lifetime are obvious.

## Example
```python
def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(2)
print(counter())
print(counter(3))
```

Each call to `make_counter` creates a new enclosing scope and a new `count` binding. The returned inner function retains that binding. `nonlocal` rebinds the captured variable instead of creating a new local `count`.

## Observed output
```text
3
6
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A closure keeps the captured binding alive after the outer function returns.
- A loop that creates callbacks can capture the same changing loop variable; bind the intended value or use a helper scope.
- A mutable default argument is shared across calls because it is created once when the function is defined.

## Common misconceptions
- Assuming closures take an immutable snapshot of a variable''s value.
- Using `global` where `nonlocal` is the correct nested-scope operation.
- Using a list or dictionary as a default argument to accumulate per-call state.
- Assuming annotations reject invalid runtime values.

## Engineering guidance
- Use `None` as a sentinel when a mutable default is required, then create the new container inside the function.
- Keep closure state minimal and expose a clear interface.
- Prefer explicit parameters and return values over hidden module-level mutation.
- Test repeated calls and independent instances of a closure.

## Sources reviewed
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.7 Function definitions.
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.2 Naming and binding; §4.2.2 Resolution of names.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(2)
print(counter())
print(counter(3))',
    x.expected_output='3
6
', x.explanation='Each call to `make_counter` creates a new enclosing scope and a new `count` binding. The returned inner function retains that binding. `nonlocal` rebinds the captured variable instead of creating a new local `count`.',
    x.common_mistakes='Assuming closures take an immutable snapshot of a variable''s value.
Using `global` where `nonlocal` is the correct nested-scope operation.
Using a list or dictionary as a default argument to accumulate per-call state.
Assuming annotations reject invalid runtime values.', x.best_practices='Use `None` as a sentinel when a mutable default is required, then create the new container inside the function.
Keep closure state minimal and expose a clear interface.
Prefer explicit parameters and return values over hidden module-level mutation.
Test repeated calls and independent instances of a closure.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='4760243418d704d19a7d4bf6276fea6fc7ce814ca2e416413bebbd8014d63917'
WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND x.slug='functions-scope-and-closures-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Functions, scope and closures, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='INTERMEDIATE', x.estimated_minutes=35, x.prerequisites='Function calls, local variables, parameters, return values and nested functions.',
    x.content_markdown='# Practical lab: Functions, scope and closures in Python

## Measurable learning outcome
Build a stateful callable with a closure and verify that separate factory calls do not share state.

## Prerequisites
Function calls, local variables, parameters, return values and nested functions.

## Build the example
```python
def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(2)
print(counter())
print(counter(3))
```

## Walkthrough
1. Read `make_counter` and identify the outer and inner function scopes.
2. Call the factory twice and store the returned functions separately.
3. Increment each counter and prove that the captured `count` cells are independent.
4. Try a negative step and decide whether the API should allow it or validate it.
5. Add a test showing the returned function remains usable after the factory frame has returned.

## Observed output
```text
3
6
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A closure keeps the captured binding alive after the outer function returns.
- A loop that creates callbacks can capture the same changing loop variable; bind the intended value or use a helper scope.
- A mutable default argument is shared across calls because it is created once when the function is defined.

## Project exercise
Implement `make_rate_limiter(limit)` as a closure that counts accepted calls. Define whether a rejected call changes the count and test that separate limiters have independent state.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.7 Function definitions.
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.2 Naming and binding; §4.2.2 Resolution of names.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(2)
print(counter())
print(counter(3))',
    x.expected_output='3
6
', x.walkthrough='Read `make_counter` and identify the outer and inner function scopes.
Call the factory twice and store the returned functions separately.
Increment each counter and prove that the captured `count` cells are independent.
Try a negative step and decide whether the API should allow it or validate it.
Add a test showing the returned function remains usable after the factory frame has returned.', x.project_exercise='Implement `make_rate_limiter(limit)` as a closure that counts accepted calls. Define whether a rejected call changes the count and test that separate limiters have independent state.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='4760243418d704d19a7d4bf6276fea6fc7ce814ca2e416413bebbd8014d63917'
WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND x.slug='functions-scope-and-closures-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='What is a closure in Python, and how do `nonlocal` and the default-argument evaluation rule affect it?', x.short_answer='A closure retains access to bindings from an enclosing function scope. `nonlocal` rebinds an enclosing local name. Default argument expressions are evaluated once when the function is defined, so mutable defaults can be shared unexpectedly.', x.detailed_answer='A nested function can refer to names in an enclosing function''s scope. Python retains the relevant closure cells when the inner function outlives the outer call. Reading a captured value is different from rebinding it: `nonlocal` declares that assignments target the nearest enclosing function binding. Without that declaration, an assignment makes the name local in the current function. Default parameter expressions are evaluated when the `def` statement runs, so `def add(item, items=[])` reuses the same list across calls. Use a `None` sentinel and allocate a new list inside the function when per-call state is intended. Closures are useful for encapsulating small stateful callables, but large or long-lived hidden state may be clearer as an object.',
    x.difficulty='INTERMEDIATE', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why can reading a name before assignment cause `UnboundLocalError`?
When should a closure be replaced by a class?
How would you fix a mutable default argument?
What does a closure retain after its outer function returns?', x.interviewer_intent='Checks practical knowledge of lexical scope, function object behavior and common state-sharing bugs in callbacks and APIs.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html'
WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND x.slug='functions-scope-and-closures-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.7 Function definitions',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Execution model','https://docs.python.org/3.15/reference/executionmodel.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§4.2 Naming and binding; §4.2.2 Resolution of names','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/executionmodel.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.7 Function definitions',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Execution model','https://docs.python.org/3.15/reference/executionmodel.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§4.2 Naming and binding; §4.2.2 Resolution of names','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/executionmodel.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.7 Function definitions',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Execution model','https://docs.python.org/3.15/reference/executionmodel.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','§4.2 Naming and binding; §4.2.2 Resolution of names','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='functions-scope-and-closures' AND c.slug='functions-scope-and-closures-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/executionmodel.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Collections, comprehensions and iterators, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Collections, comprehensions and iterators in Python

## Core concept
Choose a collection based on the operations and invariants the program needs. Lists are ordered mutable sequences and allow duplicates. Tuples are immutable sequences. Dictionaries map hashable keys to values and preserve insertion order. Sets represent distinct elements and provide efficient membership operations on average. These are different abstractions, not merely interchangeable containers.

An iterable can produce an iterator; an iterator maintains iteration state and is normally consumed as values are requested. A `for` loop asks for the next item until `StopIteration` signals exhaustion. List, set and dictionary comprehensions build concrete collections. A generator expression creates a lazy iterator, so it can avoid materializing an intermediate collection but can only be consumed once. Laziness changes when work happens and when errors are raised; it is not automatically faster.

A comprehension should express a clear transformation or filter. For large data streams, consider iterators and generators, but document one-shot consumption and avoid retaining unnecessary references. Dictionary/set membership depends on hashing and equality contracts: objects used as keys must remain hash-stable while stored.

## Example
```python
values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))
```

The list comprehension creates a new list of even values. The generator expression feeds values to `sum` without building a second list. The iterator is consumed one item at a time; the default passed to `next` handles normal exhaustion without raising `StopIteration` to the caller.

## Observed output
```text
[2, 4]
20
2 4 done
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- An iterator is usually exhausted after one complete traversal; requesting another item raises `StopIteration`.
- A generator expression is lazy, so exceptions and side effects in its expression may occur during iteration rather than at construction.
- A dictionary key must obey the hash/equality contract; mutating hash-relevant state while an object is a key can break lookup expectations.

## Common misconceptions
- Assuming a generator can be traversed repeatedly like a list.
- Building a full list when a streaming reduction is sufficient.
- Using a set when order or duplicate values are meaningful.
- Using mutable objects as dictionary keys or assuming list membership is constant-time.

## Engineering guidance
- Choose the narrowest collection that expresses the domain invariant.
- Use a generator for one-pass pipelines and a list when repeated access or indexing is required.
- Avoid deeply nested comprehensions; extract a named function when the transformation becomes difficult to read.
- Measure memory and runtime on representative data rather than assuming laziness is always faster.

## Sources reviewed
- [Python Tutorial — Data Structures](https://docs.python.org/3.15/tutorial/datastructures.html) — §5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques.
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — List displays; comprehensions; generator expressions.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Sequence Types; Set Types; Mapping Types.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))',
    x.expected_output='[2, 4]
20
2 4 done
', x.explanation='The list comprehension creates a new list of even values. The generator expression feeds values to `sum` without building a second list. The iterator is consumed one item at a time; the default passed to `next` handles normal exhaustion without raising `StopIteration` to the caller.',
    x.common_mistakes='Assuming a generator can be traversed repeatedly like a list.
Building a full list when a streaming reduction is sufficient.
Using a set when order or duplicate values are meaningful.
Using mutable objects as dictionary keys or assuming list membership is constant-time.', x.best_practices='Choose the narrowest collection that expresses the domain invariant.
Use a generator for one-pass pipelines and a list when repeated access or indexing is required.
Avoid deeply nested comprehensions; extract a named function when the transformation becomes difficult to read.
Measure memory and runtime on representative data rather than assuming laziness is always faster.',
    x.official_source_url='https://docs.python.org/3.15/tutorial/datastructures.html', x.code_sha256='9edb5263614166a33e44e671c162e6cdd80432d07e84c537cf25966eab72bc6a'
WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND x.slug='collections-comprehensions-and-iterators-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Collections, comprehensions and iterators, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='INTERMEDIATE', x.estimated_minutes=35, x.prerequisites='Lists, sets, dictionaries, `for` loops and function calls.',
    x.content_markdown='# Practical lab: Collections, comprehensions and iterators in Python

## Measurable learning outcome
Transform a sequence, aggregate it lazily and explain which data structures are materialized and which are consumed on demand.

## Prerequisites
Lists, sets, dictionaries, `for` loops and function calls.

## Build the example
```python
values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))
```

## Walkthrough
1. Create a list of integer values and filter it with a list comprehension.
2. Use a generator expression to compute an aggregate without creating a second list.
3. Create an iterator with `iter` and request items with `next`.
4. Observe exhaustion and use the default parameter of `next` for a deliberate end marker.
5. Compare the memory/retention implications of a list and an iterator for a much larger input.

## Observed output
```text
[2, 4]
20
2 4 done
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- An iterator is usually exhausted after one complete traversal; requesting another item raises `StopIteration`.
- A generator expression is lazy, so exceptions and side effects in its expression may occur during iteration rather than at construction.
- A dictionary key must obey the hash/equality contract; mutating hash-relevant state while an object is a key can break lookup expectations.

## Project exercise
Read a large text stream line by line, yield only non-empty normalized records, and count them without retaining the entire file in memory. Add a test for an empty file and a final line without a newline.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Tutorial — Data Structures](https://docs.python.org/3.15/tutorial/datastructures.html) — §5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques.
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — List displays; comprehensions; generator expressions.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Sequence Types; Set Types; Mapping Types.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='values = [1, 2, 3, 4, 5]
evens = [value for value in values if value % 2 == 0]
squared_total = sum(value * value for value in evens)
iterator = iter(evens)

print(evens)
print(squared_total)
print(next(iterator), next(iterator), next(iterator, "done"))',
    x.expected_output='[2, 4]
20
2 4 done
', x.walkthrough='Create a list of integer values and filter it with a list comprehension.
Use a generator expression to compute an aggregate without creating a second list.
Create an iterator with `iter` and request items with `next`.
Observe exhaustion and use the default parameter of `next` for a deliberate end marker.
Compare the memory/retention implications of a list and an iterator for a much larger input.', x.project_exercise='Read a large text stream line by line, yield only non-empty normalized records, and count them without retaining the entire file in memory. Add a test for an empty file and a final line without a newline.',
    x.official_source_url='https://docs.python.org/3.15/tutorial/datastructures.html', x.code_sha256='9edb5263614166a33e44e671c162e6cdd80432d07e84c537cf25966eab72bc6a'
WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND x.slug='collections-comprehensions-and-iterators-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='How do iterables, iterators, comprehensions and generator expressions differ in Python?', x.short_answer='An iterable can provide an iterator; an iterator yields stateful values until exhausted. Comprehensions build collections, while generator expressions defer producing values and are usually one-shot.', x.detailed_answer='A `for` loop requests an iterator from its iterable and repeatedly calls `next` until the iterator is exhausted. Lists and dictionaries are reusable collections; a generator object is a stateful iterator. A list comprehension eagerly materializes its result, while a generator expression evaluates incrementally as values are requested. Eager materialization is useful when data must be indexed, reused or inspected; lazy iteration can reduce peak memory for one-pass pipelines. Sets remove duplicates and support membership checks, while dictionaries associate keys with values. Complexity depends on the chosen collection and operation, so state average-case assumptions and measure with realistic data. Do not treat all iterators as restartable or assume lazy evaluation is automatically faster.',
    x.difficulty='INTERMEDIATE', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='What happens when `next()` is called on an exhausted iterator?
When is a list comprehension preferable to a generator expression?
Why must dictionary keys be hashable?
How would you process a file that is too large to fit in memory?', x.interviewer_intent='Evaluates whether the candidate can choose collection abstractions, reason about eager versus lazy execution and avoid memory or repeated-iteration defects.',
    x.official_source_url='https://docs.python.org/3.15/tutorial/datastructures.html'
WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND x.slug='collections-comprehensions-and-iterators-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Tutorial — Data Structures', s.source_url='https://docs.python.org/3.15/tutorial/datastructures.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Expressions','https://docs.python.org/3.15/reference/expressions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','List displays; comprehensions; generator expressions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/expressions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Sequence Types; Set Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Tutorial — Data Structures', s.source_url='https://docs.python.org/3.15/tutorial/datastructures.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Expressions','https://docs.python.org/3.15/reference/expressions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','List displays; comprehensions; generator expressions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/expressions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Sequence Types; Set Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Tutorial — Data Structures', s.source_url='https://docs.python.org/3.15/tutorial/datastructures.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Expressions','https://docs.python.org/3.15/reference/expressions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','List displays; comprehensions; generator expressions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/expressions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Types','https://docs.python.org/3.15/library/stdtypes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Sequence Types; Set Types; Mapping Types','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='collections-comprehensions-and-iterators' AND c.slug='collections-comprehensions-and-iterators-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/stdtypes.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Modules, packages and import system, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Modules, packages and import system in Python

## Core concept
A module is a namespace created from a source file or another supported module provider. The `import` statement asks Python''s import machinery to find and load a module, then binds a name in the importing scope. The machinery uses finders and loaders, and successfully loaded modules are normally cached in `sys.modules`. Importing a package can execute its initialization code, and importing a submodule may also bind names on the parent package.

A regular package commonly contains `__init__.py`; namespace packages can span multiple locations and do not require that file. Absolute imports name a module from the import root. Relative imports are interpreted in package context and are not a general substitute for path manipulation. The current working directory and `sys.path` affect resolution, which is why ambiguous local filenames can shadow standard-library or third-party modules.

The mental model is a search-and-load pipeline followed by name binding. Do not mutate `sys.path` casually, import modules by untrusted user-controlled strings, or execute code merely to inspect an installed package. Organize package boundaries around stable responsibilities and test the package from the same installation/launch mode used in deployment.

## Example
```python
import json

record = json.loads(''{"language": "Python", "topics": 12}'')
print(record["language"], record["topics"])
print(json.dumps({"active": True}, sort_keys=True))
```

The `import` statement loads the standard-library `json` module and binds it to the local name `json`. The example uses its public API; the import search, module cache and name binding are handled by Python''s import machinery.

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
- Using filesystem path strings as a replacement for Python''s import system.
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
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import json

record = json.loads(''{"language": "Python", "topics": 12}'')
print(record["language"], record["topics"])
print(json.dumps({"active": True}, sort_keys=True))',
    x.expected_output='Python 12
{"active": true}
', x.explanation='The `import` statement loads the standard-library `json` module and binds it to the local name `json`. The example uses its public API; the import search, module cache and name binding are handled by Python''s import machinery.',
    x.common_mistakes='Treating a directory as a package without understanding regular versus namespace packages.
Using filesystem path strings as a replacement for Python''s import system.
Assuming `import x.y` always binds the name `y` exactly as `from x import y` would.
Running a module by file path when its relative imports require package execution context.', x.best_practices='Use a clear package layout and non-conflicting module names.
Keep package initialization small and avoid expensive side effects in `__init__.py`.
Prefer explicit absolute imports for application code unless package-relative imports improve internal cohesion.
Test from an installed package or with `python -m` rather than only from an IDE working directory.',
    x.official_source_url='https://docs.python.org/3.15/reference/import.html', x.code_sha256='898f3d59f8c8a9025e12a4cf48d33750efafb667c7e883c0d2184a1da9c28a22'
WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND x.slug='modules-packages-and-import-system-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Modules, packages and import system, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='INTERMEDIATE', x.estimated_minutes=35, x.prerequisites='Functions, files, directories and basic command-line use.',
    x.content_markdown='# Practical lab: Modules, packages and import system in Python

## Measurable learning outcome
Understand a standard-library import and design a small package whose modules can be launched and imported consistently.

## Prerequisites
Functions, files, directories and basic command-line use.

## Build the example
```python
import json

record = json.loads(''{"language": "Python", "topics": 12}'')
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

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import json

record = json.loads(''{"language": "Python", "topics": 12}'')
print(record["language"], record["topics"])
print(json.dumps({"active": True}, sort_keys=True))',
    x.expected_output='Python 12
{"active": true}
', x.walkthrough='Import a standard-library module and call a public function from it.
Inspect the module name and explain the name bound by the import statement.
Create a package with `__init__.py`, a reusable module and a separate entry-point module.
Run the entry point with `python -m package.entry` from the project root.
Add a test that imports the reusable module without triggering application startup.', x.project_exercise='Create a `gradebook` package with a `calculations` module and a `cli` module. Add a test that imports `calculations` and verify that the package does not print or open files on import.',
    x.official_source_url='https://docs.python.org/3.15/reference/import.html', x.code_sha256='898f3d59f8c8a9025e12a4cf48d33750efafb667c7e883c0d2184a1da9c28a22'
WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND x.slug='modules-packages-and-import-system-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='Describe the main steps Python performs when an import statement loads a package module.', x.short_answer='Python''s import machinery searches for a module using finders, loads it with a loader, caches it in `sys.modules` and binds a name in the importing scope. Package context affects relative imports and parent-package behavior.', x.detailed_answer='An import is not merely a filesystem read. Python consults the import system, including meta-path finders and path-based finders, to locate a module specification. A loader creates or executes the module, and the module object is commonly cached in `sys.modules` so later imports reuse it. Packages establish a namespace for submodules; regular packages usually include `__init__.py`, while namespace packages can aggregate portions from multiple locations. Relative imports are resolved from the current package, so launching a nested file directly can change or remove that context. Import path shadowing and top-level side effects are common causes of hard-to-reproduce defects. Package code should use stable names, small initialization routines and deployment-like tests.',
    x.difficulty='INTERMEDIATE', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='What is the role of `sys.modules`?
How do namespace packages differ from regular packages?
Why can a relative import fail when a file is executed directly?
What risks are introduced by modifying `sys.path` at runtime?', x.interviewer_intent='Tests the candidate''s ability to explain Python''s search/load/bind model and build packages that behave consistently across tests, command-line execution and deployment.',
    x.official_source_url='https://docs.python.org/3.15/reference/import.html'
WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND x.slug='modules-packages-and-import-system-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — The import system', s.source_url='https://docs.python.org/3.15/reference/import.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5 The import system; searching; loading; packages; package-relative imports',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Modules','https://docs.python.org/3.15/tutorial/modules.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Modules as scripts; packages; package search path','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/modules.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — The import system', s.source_url='https://docs.python.org/3.15/reference/import.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5 The import system; searching; loading; packages; package-relative imports',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Modules','https://docs.python.org/3.15/tutorial/modules.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Modules as scripts; packages; package search path','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/modules.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — The import system', s.source_url='https://docs.python.org/3.15/reference/import.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§5 The import system; searching; loading; packages; package-relative imports',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Modules','https://docs.python.org/3.15/tutorial/modules.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Modules as scripts; packages; package search path','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='modules-packages-and-import-system' AND c.slug='modules-packages-and-import-system-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/modules.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Classes, data model and object protocols, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Classes, data model and object protocols in Python

## Core concept
A class statement executes a class body in a new namespace and creates a class object. Calling the class normally creates an instance, after which attribute lookup, method binding and special-method protocols define how the object behaves. Python''s object model is intentionally extensible: iteration, length, context management, arithmetic, comparison and representation are expressed through documented protocols.

Special methods such as `__len__` and `__iter__` are looked up according to type-level rules; assigning an arbitrary instance attribute with the same name is not generally equivalent to implementing the protocol. A method found on a class can become a bound method that carries the instance as its first argument. Inheritance and method resolution order determine which implementation is selected.

Use protocols to make an object work naturally with built-in operations, but implement only the behavior the abstraction can guarantee. Avoid exposing mutable internal collections directly when callers should not mutate them. Define equality and hashing consistently if instances will be used as dictionary keys or set members.

## Example
```python
class ReadingQueue:
    def __init__(self, titles: list[str]) -> None:
        self._titles = list(titles)

    def __len__(self) -> int:
        return len(self._titles)

    def __iter__(self):
        return iter(self._titles)


queue = ReadingQueue(["Reference", "Tutorial"])
print(len(queue))
print(list(queue))
```

`__len__` makes `len(queue)` meaningful, and `__iter__` returns an iterator over the queue''s contents. The constructor copies the input list so the caller cannot mutate the queue indirectly through the original list.

## Observed output
```text
2
[''Reference'', ''Tutorial'']
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A custom `__len__` should return a non-negative integer; invalid results cause built-in operations to fail.
- If `__iter__` returns the internal mutable list itself, callers can bypass the abstraction''s invariants.
- Defining equality without a compatible hash policy can make objects unsuitable as mapping keys.

## Common misconceptions
- Implementing special methods only on an instance and expecting all implicit special-method lookup to use them.
- Returning a mutable internal container when the class promises encapsulation.
- Overriding `__eq__` without considering `__hash__` and mutability.
- Using inheritance when composition would keep the contract simpler.

## Engineering guidance
- Implement the smallest protocol that communicates the object''s behavior.
- Keep invariants inside the class and expose read-only iteration where appropriate.
- Document equality, ordering and hash semantics explicitly.
- Test the object through the built-in operation that the protocol is intended to support.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3 Special method names; basic customization; attribute access.
- [Python Tutorial — Classes](https://docs.python.org/3.15/tutorial/classes.html) — Class objects; instance objects; inheritance; iterators.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='class ReadingQueue:
    def __init__(self, titles: list[str]) -> None:
        self._titles = list(titles)

    def __len__(self) -> int:
        return len(self._titles)

    def __iter__(self):
        return iter(self._titles)


queue = ReadingQueue(["Reference", "Tutorial"])
print(len(queue))
print(list(queue))',
    x.expected_output='2
[''Reference'', ''Tutorial'']
', x.explanation='`__len__` makes `len(queue)` meaningful, and `__iter__` returns an iterator over the queue''s contents. The constructor copies the input list so the caller cannot mutate the queue indirectly through the original list.',
    x.common_mistakes='Implementing special methods only on an instance and expecting all implicit special-method lookup to use them.
Returning a mutable internal container when the class promises encapsulation.
Overriding `__eq__` without considering `__hash__` and mutability.
Using inheritance when composition would keep the contract simpler.', x.best_practices='Implement the smallest protocol that communicates the object''s behavior.
Keep invariants inside the class and expose read-only iteration where appropriate.
Document equality, ordering and hash semantics explicitly.
Test the object through the built-in operation that the protocol is intended to support.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='f266499acf2be518b1a264b60e78a97c5bfb57e97dfacb9d7cc338f5668c47a0'
WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND x.slug='classes-data-model-and-object-protocols-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Classes, data model and object protocols, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='INTERMEDIATE', x.estimated_minutes=35, x.prerequisites='Classes, constructors, lists, methods and `for` loops.',
    x.content_markdown='# Practical lab: Classes, data model and object protocols in Python

## Measurable learning outcome
Implement a small iterable domain object and validate it through Python''s `len` and iteration protocols.

## Prerequisites
Classes, constructors, lists, methods and `for` loops.

## Build the example
```python
class ReadingQueue:
    def __init__(self, titles: list[str]) -> None:
        self._titles = list(titles)

    def __len__(self) -> int:
        return len(self._titles)

    def __iter__(self):
        return iter(self._titles)


queue = ReadingQueue(["Reference", "Tutorial"])
print(len(queue))
print(list(queue))
```

## Walkthrough
1. Create a class that owns a copy of its input data.
2. Implement `__len__` and `__iter__` with their documented contracts.
3. Use `len`, `list` and a `for` loop against the object without accessing its private attribute.
4. Test an empty instance and prove the original input list cannot mutate the queue after construction.
5. Decide whether callers need mutation methods or a read-only abstraction.

## Observed output
```text
2
[''Reference'', ''Tutorial'']
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A custom `__len__` should return a non-negative integer; invalid results cause built-in operations to fail.
- If `__iter__` returns the internal mutable list itself, callers can bypass the abstraction''s invariants.
- Defining equality without a compatible hash policy can make objects unsuitable as mapping keys.

## Project exercise
Create a `TemperatureSeries` object that supports iteration and length, validates numeric values, and exposes a mean method. Test empty input, invalid values and whether equality should compare series contents.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3 Special method names; basic customization; attribute access.
- [Python Tutorial — Classes](https://docs.python.org/3.15/tutorial/classes.html) — Class objects; instance objects; inheritance; iterators.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='class ReadingQueue:
    def __init__(self, titles: list[str]) -> None:
        self._titles = list(titles)

    def __len__(self) -> int:
        return len(self._titles)

    def __iter__(self):
        return iter(self._titles)


queue = ReadingQueue(["Reference", "Tutorial"])
print(len(queue))
print(list(queue))',
    x.expected_output='2
[''Reference'', ''Tutorial'']
', x.walkthrough='Create a class that owns a copy of its input data.
Implement `__len__` and `__iter__` with their documented contracts.
Use `len`, `list` and a `for` loop against the object without accessing its private attribute.
Test an empty instance and prove the original input list cannot mutate the queue after construction.
Decide whether callers need mutation methods or a read-only abstraction.', x.project_exercise='Create a `TemperatureSeries` object that supports iteration and length, validates numeric values, and exposes a mean method. Test empty input, invalid values and whether equality should compare series contents.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='f266499acf2be518b1a264b60e78a97c5bfb57e97dfacb9d7cc338f5668c47a0'
WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND x.slug='classes-data-model-and-object-protocols-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='How do Python''s data model and special-method protocols let a user-defined class work with built-in operations?', x.short_answer='Built-in operations consult documented special-method protocols such as `__len__`, `__iter__` and `__enter__`. Implementing the protocol with its required return and error behavior lets an object participate in Python syntax and APIs.', x.detailed_answer='Python classes create objects whose behavior is interpreted through protocols. For example, `len(obj)` uses the type''s length protocol, and iteration obtains an iterator through the iterator protocol. Special-method lookup for implicit operations follows type-level rules, so dynamically attaching a similarly named attribute to one instance is not a general substitute for defining the method on the class. Method descriptors also explain how functions become bound methods when accessed through instances. A sound class implements only the protocols it can satisfy, protects internal invariants and considers equality/hash consistency. If objects are mutable, hash behavior requires particular care because dictionary and set keys depend on stable hashing and equality.',
    x.difficulty='INTERMEDIATE', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why does `len(obj)` not simply read `obj.__len__` like an ordinary attribute?
What is the difference between an iterable and an iterator?
How does method binding supply `self`?
What must be considered when implementing `__eq__` and `__hash__`?', x.interviewer_intent='Checks whether the candidate understands protocol-based design beyond syntax and can build well-behaved interoperable domain objects.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html'
WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND x.slug='classes-data-model-and-object-protocols-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3 Special method names; basic customization; attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Classes','https://docs.python.org/3.15/tutorial/classes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Class objects; instance objects; inheritance; iterators','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/classes.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3 Special method names; basic customization; attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Classes','https://docs.python.org/3.15/tutorial/classes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Class objects; instance objects; inheritance; iterators','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/classes.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3 Special method names; basic customization; attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Tutorial — Classes','https://docs.python.org/3.15/tutorial/classes.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Class objects; instance objects; inheritance; iterators','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='classes-data-model-and-object-protocols' AND c.slug='classes-data-model-and-object-protocols-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/tutorial/classes.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Exceptions, context managers and resource handling, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Exceptions, context managers and resource handling in Python

## Core concept
Exceptions represent abnormal control flow. A raised exception propagates through callers until a compatible handler is found or the program terminates. Catch the narrowest exception that the current layer can handle meaningfully; catching `BaseException` or using a bare `except` can intercept process-control exceptions and hide defects. Use `else` for work that should run only when the `try` suite completed without an exception, and `finally` for cleanup that must run during normal or exceptional exit.

A context manager packages setup and cleanup around a block. On entry, the context manager''s `__enter__` method runs and may provide a value to the `as` target. On exit, `__exit__` receives exception information; returning a truthy value suppresses the exception, so suppression should be deliberate. The `with` statement ensures the exit protocol runs after successful entry, including when the body raises.

Resource management applies to file handles, locks, temporary directories, transactions and other objects with lifecycles. Use built-in context managers or `contextlib` rather than relying on garbage collection to close resources. Do not log secrets in exception messages, and preserve the original exception chain when translating errors between application layers.

## Example
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())
```

The temporary directory is created on entry and removed on exit. The `Path` object still exists as a Python object afterward, but the filesystem entry it named no longer exists. Text encoding is explicit so the example does not depend on a platform default.

## Observed output
```text
Codivara
False
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- If `__enter__` raises, the manager''s `__exit__` is not called because entry did not complete.
- An `__exit__` implementation that returns true suppresses the body exception; accidental suppression can hide data loss.
- Cleanup code can itself raise and may replace or chain an exception from the body.

## Common misconceptions
- Using broad exception handlers that conceal programming errors.
- Assuming `finally` or `__exit__` automatically makes a multi-step operation transactional.
- Relying on object destruction or garbage collection to release files and locks promptly.
- Swallowing an exception without recording or handling the failed operation.

## Engineering guidance
- Use `with` for resources with a defined context-manager protocol.
- Catch exceptions at the layer that can add context, retry safely or recover.
- Use explicit encodings for text files.
- Preserve exception causes with `raise NewError(...) from exc` when translating errors.

## Sources reviewed
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.4 The try statement; §8.5 The with statement.
- [Python Library Reference — Built-in Exceptions](https://docs.python.org/3.15/library/exceptions.html) — Exception hierarchy and built-in exception classes.
- [Python Library Reference — contextlib](https://docs.python.org/3.15/library/contextlib.html) — Context manager utilities and contextmanager.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())',
    x.expected_output='Codivara
False
', x.explanation='The temporary directory is created on entry and removed on exit. The `Path` object still exists as a Python object afterward, but the filesystem entry it named no longer exists. Text encoding is explicit so the example does not depend on a platform default.',
    x.common_mistakes='Using broad exception handlers that conceal programming errors.
Assuming `finally` or `__exit__` automatically makes a multi-step operation transactional.
Relying on object destruction or garbage collection to release files and locks promptly.
Swallowing an exception without recording or handling the failed operation.', x.best_practices='Use `with` for resources with a defined context-manager protocol.
Catch exceptions at the layer that can add context, retry safely or recover.
Use explicit encodings for text files.
Preserve exception causes with `raise NewError(...) from exc` when translating errors.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='129be9250b2cb5561467d40c76d782e5193c0b8c634feda1c46ff248f0f5f0fe'
WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND x.slug='exceptions-context-managers-and-resource-handling-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Exceptions, context managers and resource handling, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='ADVANCED', x.estimated_minutes=35, x.prerequisites='Exceptions, `try`/`except`, file paths and function calls.',
    x.content_markdown='# Practical lab: Exceptions, context managers and resource handling in Python

## Measurable learning outcome
Use a temporary resource safely and prove that cleanup occurs after leaving the context.

## Prerequisites
Exceptions, `try`/`except`, file paths and function calls.

## Build the example
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())
```

## Walkthrough
1. Create a temporary directory through `TemporaryDirectory`.
2. Write and read a UTF-8 text file while inside the `with` block.
3. Leave the context and check that the path no longer exists.
4. Raise a controlled exception inside a second context and confirm cleanup still occurs.
5. Add a failure path for a missing file and catch only `FileNotFoundError` where recovery is appropriate.

## Observed output
```text
Codivara
False
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- If `__enter__` raises, the manager''s `__exit__` is not called because entry did not complete.
- An `__exit__` implementation that returns true suppresses the body exception; accidental suppression can hide data loss.
- Cleanup code can itself raise and may replace or chain an exception from the body.

## Project exercise
Implement a context manager for a small in-memory transaction that commits on normal exit and rolls back on an exception. Define whether cleanup errors can mask the original failure and test both paths.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.4 The try statement; §8.5 The with statement.
- [Python Library Reference — Built-in Exceptions](https://docs.python.org/3.15/library/exceptions.html) — Exception hierarchy and built-in exception classes.
- [Python Library Reference — contextlib](https://docs.python.org/3.15/library/contextlib.html) — Context manager utilities and contextmanager.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "lesson.txt"
    path.write_text("Codivara\\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())

print(path.exists())',
    x.expected_output='Codivara
False
', x.walkthrough='Create a temporary directory through `TemporaryDirectory`.
Write and read a UTF-8 text file while inside the `with` block.
Leave the context and check that the path no longer exists.
Raise a controlled exception inside a second context and confirm cleanup still occurs.
Add a failure path for a missing file and catch only `FileNotFoundError` where recovery is appropriate.', x.project_exercise='Implement a context manager for a small in-memory transaction that commits on normal exit and rolls back on an exception. Define whether cleanup errors can mask the original failure and test both paths.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html', x.code_sha256='129be9250b2cb5561467d40c76d782e5193c0b8c634feda1c46ff248f0f5f0fe'
WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND x.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='What guarantees does a Python context manager provide, and how does exception handling interact with `__exit__`?', x.short_answer='After `__enter__` succeeds, `with` guarantees that `__exit__` is invoked when the suite exits. `__exit__` can inspect an exception and suppress it by returning true, so suppression must be intentional.', x.detailed_answer='A context manager separates resource acquisition from deterministic cleanup. The `with` statement evaluates the manager, resolves its entry and exit methods, calls `__enter__`, executes the body and then calls `__exit__` with exception details if the body failed. If `__exit__` returns true, the exception is suppressed; otherwise it propagates. Use context managers for files, locks, temporary directories and transaction-like resources. Exception handlers should catch errors the current layer can meaningfully recover from. A handler that catches everything can hide bugs or intercept cancellation and process-control signals. When translating an exception, preserve the cause and avoid leaking secrets through logs or messages. A context manager guarantees protocol invocation, not that every application-level operation is atomic or that cleanup itself cannot fail.',
    x.difficulty='ADVANCED', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='What happens if `__enter__` raises?
When should `__exit__` suppress an exception?
How do `else` and `finally` differ in a `try` statement?
Why is a context manager not automatically a database transaction?', x.interviewer_intent='Evaluates resource-lifecycle reasoning, exception boundaries and whether the candidate understands the guarantees and limitations of context managers.',
    x.official_source_url='https://docs.python.org/3.15/reference/compound_stmts.html'
WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND x.slug='exceptions-context-managers-and-resource-handling-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.4 The try statement; §8.5 The with statement',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Exceptions','https://docs.python.org/3.15/library/exceptions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Exception hierarchy and built-in exception classes','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/exceptions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — contextlib','https://docs.python.org/3.15/library/contextlib.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Context manager utilities and contextmanager','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/contextlib.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.4 The try statement; §8.5 The with statement',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Exceptions','https://docs.python.org/3.15/library/exceptions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Exception hierarchy and built-in exception classes','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/exceptions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — contextlib','https://docs.python.org/3.15/library/contextlib.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Context manager utilities and contextmanager','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/contextlib.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Compound statements', s.source_url='https://docs.python.org/3.15/reference/compound_stmts.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§8.4 The try statement; §8.5 The with statement',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — Built-in Exceptions','https://docs.python.org/3.15/library/exceptions.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Exception hierarchy and built-in exception classes','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/exceptions.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — contextlib','https://docs.python.org/3.15/library/contextlib.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Context manager utilities and contextmanager','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='exceptions-context-managers-and-resource-handling' AND c.slug='exceptions-context-managers-and-resource-handling-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/contextlib.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Generators, coroutines and asynchronous I/O, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Generators, coroutines and asynchronous I/O in Python

## Core concept
Calling a generator function returns a generator iterator; its body begins when the iterator is advanced and pauses at each `yield`, retaining its local state. A generator is useful for incremental production of values and can keep memory use bounded. A coroutine function declared with `async def` returns a coroutine object. The coroutine runs when scheduled or awaited by an event loop; calling it alone does not execute its body to completion.

`await` suspends the current coroutine while an awaitable is pending and gives the event loop an opportunity to run other ready work. This is cooperative concurrency: a coroutine that performs long CPU-bound work without awaiting can block the loop. Asynchronous generators combine `async def` and `yield`, and are consumed with `async for`. They are useful when each next item requires asynchronous work, such as waiting for an I/O operation.

Asynchronous I/O is not the same as parallel CPU execution. It works best when the libraries involved expose non-blocking awaitable operations. Calling blocking file, network or CPU code directly inside a coroutine can stall all tasks on that event loop. Use timeouts, cancellation-aware cleanup and bounded concurrency in production code.

## Example
```python
import asyncio


def batches(values: list[int], size: int):
    for start in range(0, len(values), size):
        yield values[start : start + size]


async def async_values(values: list[int]):
    for value in values:
        await asyncio.sleep(0)
        yield value


async def main() -> None:
    chunks = list(batches([1, 2, 3, 4, 5], 2))
    total = 0
    async for value in async_values([1, 2, 3]):
        total += value
    print(chunks, total)


asyncio.run(main())
```

`batches` is a synchronous generator. `async_values` is an asynchronous generator: each iteration awaits a cooperative scheduling point before yielding. `asyncio.run` creates and manages the event loop for this top-level program.

## Observed output
```text
[[1, 2], [3, 4], [5]] 6
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A coroutine object that is never awaited or scheduled does not run as intended and may produce a runtime warning.
- A blocking call inside a coroutine can stall the event loop even though the function uses `async def`.
- Async generators and tasks may need explicit closure/cancellation handling when consumers stop early.

## Common misconceptions
- Assuming `async def` means CPU work runs on another thread.
- Creating a coroutine and forgetting to await or schedule it.
- Calling blocking libraries directly inside an event-loop thread.
- Assuming generator objects are reusable collections.

## Engineering guidance
- Use native async libraries all the way through an asynchronous call chain.
- Bound concurrent tasks and apply timeouts to external operations.
- Propagate cancellation and use `try/finally` or async context managers for cleanup.
- Use generators for incremental values and coroutines for asynchronous operations; explain which one each function returns.

## Sources reviewed
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — Coroutine function definitions; async for; async with.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop; asynchronous iteration.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import asyncio


def batches(values: list[int], size: int):
    for start in range(0, len(values), size):
        yield values[start : start + size]


async def async_values(values: list[int]):
    for value in values:
        await asyncio.sleep(0)
        yield value


async def main() -> None:
    chunks = list(batches([1, 2, 3, 4, 5], 2))
    total = 0
    async for value in async_values([1, 2, 3]):
        total += value
    print(chunks, total)


asyncio.run(main())',
    x.expected_output='[[1, 2], [3, 4], [5]] 6
', x.explanation='`batches` is a synchronous generator. `async_values` is an asynchronous generator: each iteration awaits a cooperative scheduling point before yielding. `asyncio.run` creates and manages the event loop for this top-level program.',
    x.common_mistakes='Assuming `async def` means CPU work runs on another thread.
Creating a coroutine and forgetting to await or schedule it.
Calling blocking libraries directly inside an event-loop thread.
Assuming generator objects are reusable collections.', x.best_practices='Use native async libraries all the way through an asynchronous call chain.
Bound concurrent tasks and apply timeouts to external operations.
Propagate cancellation and use `try/finally` or async context managers for cleanup.
Use generators for incremental values and coroutines for asynchronous operations; explain which one each function returns.',
    x.official_source_url='https://docs.python.org/3.15/reference/expressions.html', x.code_sha256='400e5e517bc0932f5b78fb0eb65de29bf86fabd1ecaf2bd6906a34560e536b49'
WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND x.slug='generators-coroutines-and-asynchronous-i-o-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Generators, coroutines and asynchronous I/O, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='ADVANCED', x.estimated_minutes=35, x.prerequisites='Functions, iterables, `for` loops and basic exception handling.',
    x.content_markdown='# Practical lab: Generators, coroutines and asynchronous I/O in Python

## Measurable learning outcome
Build and consume both synchronous and asynchronous generators, then explain how control is transferred at each yield/await.

## Prerequisites
Functions, iterables, `for` loops and basic exception handling.

## Build the example
```python
import asyncio


def batches(values: list[int], size: int):
    for start in range(0, len(values), size):
        yield values[start : start + size]


async def async_values(values: list[int]):
    for value in values:
        await asyncio.sleep(0)
        yield value


async def main() -> None:
    chunks = list(batches([1, 2, 3, 4, 5], 2))
    total = 0
    async for value in async_values([1, 2, 3]):
        total += value
    print(chunks, total)


asyncio.run(main())
```

## Walkthrough
1. Write a generator that yields fixed-size chunks from a list.
2. Iterate it and confirm that each chunk is produced only when requested.
3. Write an asynchronous generator that awaits a scheduling point before yielding each value.
4. Consume it with `async for` inside a coroutine.
5. Run the top-level coroutine with `asyncio.run` and explain what a blocking operation would do to the event loop.

## Observed output
```text
[[1, 2], [3, 4], [5]] 6
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A coroutine object that is never awaited or scheduled does not run as intended and may produce a runtime warning.
- A blocking call inside a coroutine can stall the event loop even though the function uses `async def`.
- Async generators and tasks may need explicit closure/cancellation handling when consumers stop early.

## Project exercise
Write an async producer that reads from a bounded queue and a consumer that stops after a defined number of records. Ensure task cancellation and queue shutdown do not leave pending tasks.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — §6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators.
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — Coroutine function definitions; async for; async with.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop; asynchronous iteration.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import asyncio


def batches(values: list[int], size: int):
    for start in range(0, len(values), size):
        yield values[start : start + size]


async def async_values(values: list[int]):
    for value in values:
        await asyncio.sleep(0)
        yield value


async def main() -> None:
    chunks = list(batches([1, 2, 3, 4, 5], 2))
    total = 0
    async for value in async_values([1, 2, 3]):
        total += value
    print(chunks, total)


asyncio.run(main())',
    x.expected_output='[[1, 2], [3, 4], [5]] 6
', x.walkthrough='Write a generator that yields fixed-size chunks from a list.
Iterate it and confirm that each chunk is produced only when requested.
Write an asynchronous generator that awaits a scheduling point before yielding each value.
Consume it with `async for` inside a coroutine.
Run the top-level coroutine with `asyncio.run` and explain what a blocking operation would do to the event loop.', x.project_exercise='Write an async producer that reads from a bounded queue and a consumer that stops after a defined number of records. Ensure task cancellation and queue shutdown do not leave pending tasks.',
    x.official_source_url='https://docs.python.org/3.15/reference/expressions.html', x.code_sha256='400e5e517bc0932f5b78fb0eb65de29bf86fabd1ecaf2bd6906a34560e536b49'
WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND x.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='What is the difference between a generator, a coroutine and an asynchronous generator in Python?', x.short_answer='A generator yields values through an iterator protocol; a coroutine is an awaitable computation scheduled or awaited by an event loop; an asynchronous generator yields values through `async for` and can await between yields.', x.detailed_answer='A generator function containing `yield` returns a generator iterator whose execution is suspended and resumed as the caller requests values. An `async def` coroutine function returns a coroutine object that must be awaited or scheduled. `await` yields control at an awaitable suspension point, allowing the event loop to run other ready tasks. An asynchronous generator combines `async def` with `yield` and is consumed asynchronously. These abstractions do not make blocking code non-blocking: CPU-heavy loops or synchronous I/O can stall an event loop. Production systems should use compatible asynchronous libraries, bound task concurrency, define timeouts, and ensure cancellation/cleanup paths are correct.',
    x.difficulty='ADVANCED', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why does calling an `async def` function not immediately run it to completion?
What happens if a coroutine performs blocking I/O on the event-loop thread?
When is a generator preferable to returning a list?
How do you ensure an async generator is cleaned up when a consumer exits early?', x.interviewer_intent='Tests the candidate''s ability to distinguish lazy iteration from asynchronous scheduling and identify event-loop starvation and lifecycle problems.',
    x.official_source_url='https://docs.python.org/3.15/reference/expressions.html'
WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND x.slug='generators-coroutines-and-asynchronous-i-o-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutine function definitions; async for; async with','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop; asynchronous iteration','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutine function definitions; async for; async with','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop; asynchronous iteration','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Expressions', s.source_url='https://docs.python.org/3.15/reference/expressions.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§6.2.7 Generator expressions; §6.2.8 Yield expressions; asynchronous generators',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Language Reference — Compound statements','https://docs.python.org/3.15/reference/compound_stmts.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutine function definitions; async for; async with','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/reference/compound_stmts.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop; asynchronous iteration','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='generators-coroutines-and-asynchronous-i-o' AND c.slug='generators-coroutines-and-asynchronous-i-o-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Typing, descriptors and metaprogramming, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Typing, descriptors and metaprogramming in Python

## Core concept
Python''s type annotations describe intended types and relationships for static-analysis tools, IDEs and documentation. The runtime does not generally enforce function or variable annotations. Runtime validation must be implemented explicitly or delegated to a library with a documented validation contract. `Any` intentionally disables many static checks; use it at well-defined boundaries rather than allowing it to spread through a codebase.

A descriptor is an object stored on a class that defines attribute access behavior through methods such as `__get__`, `__set__` or `__delete__`. A descriptor with `__set__` or `__delete__` is a data descriptor and participates in attribute lookup with precedence rules distinct from ordinary instance attributes. `__set_name__` lets a descriptor learn the name assigned to it during class creation. Properties, methods and many framework fields use descriptor behavior.

Metaprogramming includes decorators, class decorators, descriptors, metaclasses and class-creation hooks. These mechanisms are powerful but can make control flow and types harder to inspect. Prefer ordinary functions and classes until a repeated cross-cutting behavior genuinely benefits from a protocol-level abstraction. When runtime validation is required, make its error behavior explicit and test it independently of type checking.

## Example
```python
from __future__ import annotations


class NonNegativeInt:
    def __set_name__(self, owner: type, name: str) -> None:
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:
        if instance is None:
            return self
        return getattr(instance, self.storage_name, 0)

    def __set__(self, instance: object, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("value must be a non-negative integer")
        setattr(instance, self.storage_name, value)


class Course:
    enrolled = NonNegativeInt()


course = Course()
course.enrolled = 12
print(course.enrolled)
try:
    course.enrolled = -1
except ValueError:
    print("rejected")
```

The descriptor learns its attribute name through `__set_name__`, stores values under a private instance attribute and validates each assignment. It deliberately rejects booleans because `bool` is a subclass of `int`.

## Observed output
```text
12
rejected
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A descriptor stored on a class is shared by instances; per-instance values belong on each instance, not in mutable descriptor state.
- The `__get__` return type differs when accessed on the class versus an instance.
- Type annotations alone do not reject invalid assignments; the descriptor''s runtime check is what enforces the example''s rule.

## Common misconceptions
- Assuming a type hint performs runtime validation.
- Storing per-instance state in a descriptor attribute shared by every instance.
- Ignoring data-descriptor versus non-data-descriptor lookup precedence.
- Introducing a metaclass for behavior that a decorator or ordinary helper could express more simply.

## Engineering guidance
- Keep type-checker assumptions and runtime validation responsibilities separate.
- Use descriptors only when repeated attribute behavior is part of a reusable abstraction.
- Test class-level and instance-level attribute access as separate cases.
- Document how the abstraction behaves with inheritance and invalid assignments.

## Sources reviewed
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3.2.2 Implementing Descriptors; class creation and attribute access.
- [Python Library Reference — typing](https://docs.python.org/3.15/library/typing.html) — Support for type hints; generic types; protocols and runtime distinctions.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from __future__ import annotations


class NonNegativeInt:
    def __set_name__(self, owner: type, name: str) -> None:
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:
        if instance is None:
            return self
        return getattr(instance, self.storage_name, 0)

    def __set__(self, instance: object, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("value must be a non-negative integer")
        setattr(instance, self.storage_name, value)


class Course:
    enrolled = NonNegativeInt()


course = Course()
course.enrolled = 12
print(course.enrolled)
try:
    course.enrolled = -1
except ValueError:
    print("rejected")',
    x.expected_output='12
rejected
', x.explanation='The descriptor learns its attribute name through `__set_name__`, stores values under a private instance attribute and validates each assignment. It deliberately rejects booleans because `bool` is a subclass of `int`.',
    x.common_mistakes='Assuming a type hint performs runtime validation.
Storing per-instance state in a descriptor attribute shared by every instance.
Ignoring data-descriptor versus non-data-descriptor lookup precedence.
Introducing a metaclass for behavior that a decorator or ordinary helper could express more simply.', x.best_practices='Keep type-checker assumptions and runtime validation responsibilities separate.
Use descriptors only when repeated attribute behavior is part of a reusable abstraction.
Test class-level and instance-level attribute access as separate cases.
Document how the abstraction behaves with inheritance and invalid assignments.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='22ffc8412fd3b35948062d26ae084ca2969771daee47215d56b8d7ad7f66b437'
WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND x.slug='typing-descriptors-and-metaprogramming-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Typing, descriptors and metaprogramming, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='EXPERT', x.estimated_minutes=35, x.prerequisites='Classes, attribute access, type annotations and exceptions.',
    x.content_markdown='# Practical lab: Typing, descriptors and metaprogramming in Python

## Measurable learning outcome
Implement a reusable data descriptor and distinguish its runtime enforcement from static type annotations.

## Prerequisites
Classes, attribute access, type annotations and exceptions.

## Build the example
```python
from __future__ import annotations


class NonNegativeInt:
    def __set_name__(self, owner: type, name: str) -> None:
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:
        if instance is None:
            return self
        return getattr(instance, self.storage_name, 0)

    def __set__(self, instance: object, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("value must be a non-negative integer")
        setattr(instance, self.storage_name, value)


class Course:
    enrolled = NonNegativeInt()


course = Course()
course.enrolled = 12
print(course.enrolled)
try:
    course.enrolled = -1
except ValueError:
    print("rejected")
```

## Walkthrough
1. Read the descriptor''s `__set_name__`, `__get__` and `__set__` methods.
2. Assign a valid integer and read it back through an instance.
3. Access the descriptor through the class and explain why it returns itself.
4. Try a negative value, a string and `True`; confirm each invalid value is rejected.
5. Create two instances and prove their values are stored independently.

## Observed output
```text
12
rejected
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A descriptor stored on a class is shared by instances; per-instance values belong on each instance, not in mutable descriptor state.
- The `__get__` return type differs when accessed on the class versus an instance.
- Type annotations alone do not reject invalid assignments; the descriptor''s runtime check is what enforces the example''s rule.

## Project exercise
Create a reusable validated-text descriptor with a configurable minimum length. Add static annotations and runtime checks, then explain which guarantees come from each layer.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3.2.2 Implementing Descriptors; class creation and attribute access.
- [Python Library Reference — typing](https://docs.python.org/3.15/library/typing.html) — Support for type hints; generic types; protocols and runtime distinctions.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from __future__ import annotations


class NonNegativeInt:
    def __set_name__(self, owner: type, name: str) -> None:
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type | None = None) -> int | NonNegativeInt:
        if instance is None:
            return self
        return getattr(instance, self.storage_name, 0)

    def __set__(self, instance: object, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("value must be a non-negative integer")
        setattr(instance, self.storage_name, value)


class Course:
    enrolled = NonNegativeInt()


course = Course()
course.enrolled = 12
print(course.enrolled)
try:
    course.enrolled = -1
except ValueError:
    print("rejected")',
    x.expected_output='12
rejected
', x.walkthrough='Read the descriptor''s `__set_name__`, `__get__` and `__set__` methods.
Assign a valid integer and read it back through an instance.
Access the descriptor through the class and explain why it returns itself.
Try a negative value, a string and `True`; confirm each invalid value is rejected.
Create two instances and prove their values are stored independently.', x.project_exercise='Create a reusable validated-text descriptor with a configurable minimum length. Add static annotations and runtime checks, then explain which guarantees come from each layer.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html', x.code_sha256='22ffc8412fd3b35948062d26ae084ca2969771daee47215d56b8d7ad7f66b437'
WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND x.slug='typing-descriptors-and-metaprogramming-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='How does Python''s descriptor protocol work, and why are type annotations not sufficient for runtime validation?', x.short_answer='Descriptors customize attribute access through `__get__`, `__set__` and `__delete__`. Type annotations are metadata for tools and are not generally enforced by Python; runtime constraints need explicit validation.', x.detailed_answer='A descriptor is an object placed on a class that implements one or more attribute-access methods. Data descriptors define `__set__` or `__delete__` and have precedence rules that differ from ordinary instance attributes. `__set_name__` is called during class creation and lets a descriptor identify its owning attribute name. The descriptor object is usually shared across instances, so values should be stored on each instance rather than on the descriptor itself. Type annotations serve static analysis and documentation; Python does not automatically enforce them at function calls or assignments. A robust design separates static contracts from runtime input validation. Descriptors are justified when the same validation, storage or access behavior must be reused consistently; ordinary properties or explicit methods are often easier to debug for simpler cases.',
    x.difficulty='EXPERT', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='What is the difference between a data descriptor and a non-data descriptor?
Why must descriptor instance data not be stored in the descriptor object itself?
How does `__set_name__` support reusable descriptors?
When is a property preferable to a custom descriptor or metaclass?', x.interviewer_intent='Evaluates expert-level understanding of attribute resolution, reusable runtime protocols and the boundary between static typing and runtime correctness.',
    x.official_source_url='https://docs.python.org/3.15/reference/datamodel.html'
WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND x.slug='typing-descriptors-and-metaprogramming-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3.2.2 Implementing Descriptors; class creation and attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — typing','https://docs.python.org/3.15/library/typing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Support for type hints; generic types; protocols and runtime distinctions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/typing.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3.2.2 Implementing Descriptors; class creation and attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — typing','https://docs.python.org/3.15/library/typing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Support for type hints; generic types; protocols and runtime distinctions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/typing.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Language Reference — Data model', s.source_url='https://docs.python.org/3.15/reference/datamodel.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='§3.3.2.2 Implementing Descriptors; class creation and attribute access',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — typing','https://docs.python.org/3.15/library/typing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Support for type hints; generic types; protocols and runtime distinctions','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='typing-descriptors-and-metaprogramming' AND c.slug='typing-descriptors-and-metaprogramming-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/typing.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Concurrency: threads, processes and asyncio, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Concurrency: threads, processes and asyncio in Python

## Core concept
Concurrency is the structuring of work so tasks can make progress during overlapping periods; parallelism is simultaneous execution. Python offers several models with different costs and failure modes. Threads share one process address space and are useful for overlapping blocking I/O, but shared mutable state requires synchronization. Processes have separate address spaces and can use multiple CPU cores, at the cost of startup, serialization and inter-process communication. `asyncio` uses cooperative scheduling: one event-loop thread runs ready coroutines and switches at awaitable suspension points.

In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time, so threads are not generally the default way to parallelize CPU-bound pure-Python code. Since Python 3.13, optional free-threaded builds can disable the GIL; this is not the default build and extension compatibility and thread-safety still matter. Always record the interpreter implementation and build configuration before drawing performance conclusions.

Choose a model based on workload and library compatibility. Use locks/queues or immutable messages for shared thread state, process-safe APIs for process pools, and async-native libraries in an event loop. Bound concurrency, define cancellation and timeout behavior, and avoid blocking an event loop or holding locks across slow external operations.

## Example
```python
from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)
```

The thread pool submits independent calls and collects results in input order. This illustrates executor lifecycle and result handling; the function is too small to demonstrate a performance benefit. Real workload selection requires measurement and consideration of GIL/build mode, I/O behavior and synchronization.

## Observed output
```text
[1, 4, 9, 16]
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- In common GIL-enabled CPython builds, Python bytecode threads do not provide general CPU parallelism; optional free-threaded builds alter this but are not the default.
- Process-pool functions and arguments generally need to be serializable under the selected start method; code should be protected from unintended re-execution on import.
- A coroutine that blocks the event-loop thread prevents other tasks on that loop from progressing.

## Common misconceptions
- Using threads, processes and asyncio as if they had identical scheduling and memory semantics.
- Assuming threads automatically make shared data safe.
- Creating unbounded tasks or processes from untrusted input.
- Benchmarking an empty or unrealistic workload and generalizing the result.

## Engineering guidance
- Choose concurrency primitives after classifying the work as I/O-bound, CPU-bound or coordination-bound.
- Use bounded executors, queues and semaphores to constrain resource use.
- Make shared-state ownership explicit and synchronize compound operations.
- Test cancellation, shutdown, worker failure and partial completion.

## Sources reviewed
- [Python Library Reference — threading](https://docs.python.org/3.15/library/threading.html) — Introduction; GIL and performance considerations; free-threaded builds.
- [Python Library Reference — multiprocessing](https://docs.python.org/3.15/library/multiprocessing.html) — Process pools; start methods; process communication.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)',
    x.expected_output='[1, 4, 9, 16]
', x.explanation='The thread pool submits independent calls and collects results in input order. This illustrates executor lifecycle and result handling; the function is too small to demonstrate a performance benefit. Real workload selection requires measurement and consideration of GIL/build mode, I/O behavior and synchronization.',
    x.common_mistakes='Using threads, processes and asyncio as if they had identical scheduling and memory semantics.
Assuming threads automatically make shared data safe.
Creating unbounded tasks or processes from untrusted input.
Benchmarking an empty or unrealistic workload and generalizing the result.', x.best_practices='Choose concurrency primitives after classifying the work as I/O-bound, CPU-bound or coordination-bound.
Use bounded executors, queues and semaphores to constrain resource use.
Make shared-state ownership explicit and synchronize compound operations.
Test cancellation, shutdown, worker failure and partial completion.',
    x.official_source_url='https://docs.python.org/3.15/library/threading.html', x.code_sha256='efaffec6db8c0cbf22d4186b8774658160e3bc1c551a959220361e16f47cb285'
WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND x.slug='concurrency-threads-processes-and-asyncio-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Concurrency: threads, processes and asyncio, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='ADVANCED', x.estimated_minutes=35, x.prerequisites='Functions, exceptions, iterables and basic operating-system process concepts.',
    x.content_markdown='# Practical lab: Concurrency: threads, processes and asyncio in Python

## Measurable learning outcome
Use a bounded executor and explain when a thread, process or coroutine is the appropriate unit of concurrency.

## Prerequisites
Functions, exceptions, iterables and basic operating-system process concepts.

## Build the example
```python
from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)
```

## Walkthrough
1. Run the example with a bounded thread pool and inspect the returned values.
2. Replace the executor with a process pool for a CPU-oriented workload and protect process entry points in an application module.
3. Describe which values must cross a process boundary and why serialization matters.
4. Sketch an async alternative using an awaitable I/O API rather than a blocking call.
5. Add a shutdown and failure test; record runtime build details before comparing performance.

## Observed output
```text
[1, 4, 9, 16]
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- In common GIL-enabled CPython builds, Python bytecode threads do not provide general CPU parallelism; optional free-threaded builds alter this but are not the default.
- Process-pool functions and arguments generally need to be serializable under the selected start method; code should be protected from unintended re-execution on import.
- A coroutine that blocks the event-loop thread prevents other tasks on that loop from progressing.

## Project exercise
Build a bounded document-processing pipeline and compare a thread pool, process pool and async I/O client using representative workloads. Record Python build, CPU, input size, warm-up, repetitions and memory; do not report a speedup without reproducible measurements.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Library Reference — threading](https://docs.python.org/3.15/library/threading.html) — Introduction; GIL and performance considerations; free-threaded builds.
- [Python Library Reference — multiprocessing](https://docs.python.org/3.15/library/multiprocessing.html) — Process pools; start methods; process communication.
- [Python Library Reference — asyncio](https://docs.python.org/3.15/library/asyncio.html) — Coroutines and Tasks; event loop.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='from concurrent.futures import ThreadPoolExecutor


def square(value: int) -> int:
    return value * value


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(square, [1, 2, 3, 4]))

print(results)',
    x.expected_output='[1, 4, 9, 16]
', x.walkthrough='Run the example with a bounded thread pool and inspect the returned values.
Replace the executor with a process pool for a CPU-oriented workload and protect process entry points in an application module.
Describe which values must cross a process boundary and why serialization matters.
Sketch an async alternative using an awaitable I/O API rather than a blocking call.
Add a shutdown and failure test; record runtime build details before comparing performance.', x.project_exercise='Build a bounded document-processing pipeline and compare a thread pool, process pool and async I/O client using representative workloads. Record Python build, CPU, input size, warm-up, repetitions and memory; do not report a speedup without reproducible measurements.',
    x.official_source_url='https://docs.python.org/3.15/library/threading.html', x.code_sha256='efaffec6db8c0cbf22d4186b8774658160e3bc1c551a959220361e16f47cb285'
WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND x.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='When would you choose threads, processes or asyncio in Python, and how does the CPython GIL affect that choice?', x.short_answer='Threads share memory and suit blocking I/O; processes isolate memory and can parallelize CPU work; asyncio multiplexes cooperative coroutines on an event loop. Common GIL-enabled CPython builds limit Python-bytecode thread parallelism, while optional free-threaded builds change that assumption.', x.detailed_answer='The concurrency model should follow the workload and its libraries. Threads can overlap blocking I/O and share objects directly, so synchronization is required for shared mutable state. Processes have independent address spaces and may use multiple cores, but values must cross a process boundary and worker lifecycle/serialization costs matter. `asyncio` schedules coroutines cooperatively; every task must reach an awaitable suspension point for other tasks to run. Blocking work on the event-loop thread stalls the loop. In common GIL-enabled CPython builds, only one thread executes Python bytecode at a time; optional free-threaded builds have existed since Python 3.13 but are not the default and require attention to extension compatibility and thread safety. Benchmarks must record the exact interpreter build and workload. In all models, bound concurrency and test failures, cancellation and shutdown.',
    x.difficulty='ADVANCED', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why can a thread pool improve I/O throughput without speeding up CPU-bound Python loops?
What data must be serialized for a process pool?
What happens if a blocking function runs inside an asyncio event-loop callback?
Which assumptions change in a free-threaded CPython build?', x.interviewer_intent='Tests the candidate''s ability to select a concurrency model from workload constraints instead of relying on blanket claims about threads, cores or async code.',
    x.official_source_url='https://docs.python.org/3.15/library/threading.html'
WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND x.slug='concurrency-threads-processes-and-asyncio-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Library Reference — threading', s.source_url='https://docs.python.org/3.15/library/threading.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Introduction; GIL and performance considerations; free-threaded builds',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — multiprocessing','https://docs.python.org/3.15/library/multiprocessing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Process pools; start methods; process communication','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/multiprocessing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Library Reference — threading', s.source_url='https://docs.python.org/3.15/library/threading.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Introduction; GIL and performance considerations; free-threaded builds',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — multiprocessing','https://docs.python.org/3.15/library/multiprocessing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Process pools; start methods; process communication','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/multiprocessing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Library Reference — threading', s.source_url='https://docs.python.org/3.15/library/threading.html',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Introduction; GIL and performance considerations; free-threaded builds',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — multiprocessing','https://docs.python.org/3.15/library/multiprocessing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Process pools; start methods; process communication','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/multiprocessing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — asyncio','https://docs.python.org/3.15/library/asyncio.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Coroutines and Tasks; event loop','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='concurrency-threads-processes-and-asyncio' AND c.slug='concurrency-threads-processes-and-asyncio-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/asyncio.html');

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A source-reviewed Python reference for Packaging, testing, profiling and performance, with detailed semantics, examples, edge cases and engineering guidance.',
    x.content_markdown='# Packaging, testing, profiling and performance in Python

## Core concept
Packaging defines how a project is described, built, installed and distributed. Modern Python projects should declare build-system and project metadata in `pyproject.toml`, specify supported Python versions and runtime dependencies, and keep development/test dependencies distinct from runtime requirements. A source tree, a built distribution and an installed environment are different artifacts; test the wheel or source distribution that users will actually install. Reproducibility also requires controlled dependency resolution and a documented build toolchain.

Testing turns behavioral expectations into repeatable checks. Unit tests should isolate a behavior and cover normal, boundary and failure cases. Fixtures create and clean up resources, and test suites organize cases. A passing unit suite does not replace integration, compatibility, security or deployment tests. Avoid tests coupled to private implementation details when a stable public contract is available.

Performance work should begin with a representative workload and a measurement hypothesis. Use profiling to identify where time or memory is spent, then change one factor and repeat the measurement. The Python 3.15 documentation introduces `profiling.tracing` for deterministic profiling and `profiling.sampling` for statistical sampling; the legacy `profile` module is documented as deprecated since 3.15 and scheduled for removal in 3.17. This is version-sensitive: do not recommend a profiler based on an older tutorial without checking the target runtime''s current documentation. Avoid micro-optimizing without repeatable evidence.

## Example
```python
import io
import unittest


def active_names(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value.strip()]


class ActiveNamesTests(unittest.TestCase):
    def test_trims_and_filters_blank_values(self) -> None:
        self.assertEqual(active_names([" Ada ", "", "Grace"]), ["Ada", "Grace"])

    def test_empty_input(self) -> None:
        self.assertEqual(active_names([]), [])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"tests_passed={result.testsRun}; successful={result.wasSuccessful()}")
if not result.wasSuccessful():
    raise SystemExit(1)
```

The sample defines an observable contract and checks both a normal transformation and empty input. The test runner writes to an in-memory stream so the summary is stable; real projects should also preserve full test diagnostics and use CI exit codes.

## Observed output
```text
tests_passed=2; successful=True
```

The output above was captured from the exact sample in this file using CPython 3.13.5 with `-I -S` in a fresh temporary working directory. This is a local subprocess check, not an operating-system security sandbox or trusted-runner execution; publication still requires approved trusted-runner evidence and a pinned target runtime.

## Edge cases and boundaries
- A source checkout can pass tests while the built wheel omits required package data or dependencies.
- Tests that share mutable global state can pass alone and fail in a suite due to order dependence.
- Timing results vary with interpreter build, operating system, CPU load, warm-up and input distribution.
- Python 3.15''s profiler module names differ from older versions: `profile` is deprecated there, while `profiling.tracing` and `profiling.sampling` are the new documented modules.

## Common misconceptions
- Treating `pip install -e .` as proof that a built wheel is correct.
- Testing only the happy path and ignoring validation or cleanup failures.
- Using benchmarks with tiny synthetic inputs and no repeatability controls.
- Recommending `profile` as the current profiler for Python 3.15 without noting its deprecation.

## Engineering guidance
- Declare build and project metadata in `pyproject.toml` and pin toolchain/dependency constraints intentionally.
- Build and test distribution artifacts in a clean environment.
- Keep unit, integration, compatibility and security tests distinct.
- Profile representative workloads, record environment and use the profiler supported by the target Python version.

## Sources reviewed
- [Python Packaging User Guide](https://packaging.python.org/en/latest/) — Overview and Flow; Tutorials; Specifications.
- [Python Library Reference — unittest](https://docs.python.org/3.15/library/unittest.html) — Test fixture; test case; test suite; test runner.
- [Python Library Reference — profiling.tracing](https://docs.python.org/3.15/library/profiling.tracing.html) — Deterministic profiling.
- [Python Library Reference — profiling.sampling](https://docs.python.org/3.15/library/profiling.sampling.html) — Statistical profiling.

The cited Python 3.15.2 documentation sections were opened and checked on 2026-11-15. This records source mapping review, not independent editorial approval. The explanation is original Codivara material; verify the exact supported runtime and reviewer policy before publication.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import io
import unittest


def active_names(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value.strip()]


class ActiveNamesTests(unittest.TestCase):
    def test_trims_and_filters_blank_values(self) -> None:
        self.assertEqual(active_names([" Ada ", "", "Grace"]), ["Ada", "Grace"])

    def test_empty_input(self) -> None:
        self.assertEqual(active_names([]), [])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"tests_passed={result.testsRun}; successful={result.wasSuccessful()}")
if not result.wasSuccessful():
    raise SystemExit(1)',
    x.expected_output='tests_passed=2; successful=True
', x.explanation='The sample defines an observable contract and checks both a normal transformation and empty input. The test runner writes to an in-memory stream so the summary is stable; real projects should also preserve full test diagnostics and use CI exit codes.',
    x.common_mistakes='Treating `pip install -e .` as proof that a built wheel is correct.
Testing only the happy path and ignoring validation or cleanup failures.
Using benchmarks with tiny synthetic inputs and no repeatability controls.
Recommending `profile` as the current profiler for Python 3.15 without noting its deprecation.', x.best_practices='Declare build and project metadata in `pyproject.toml` and pin toolchain/dependency constraints intentionally.
Build and test distribution artifacts in a clean environment.
Keep unit, integration, compatibility and security tests distinct.
Profile representative workloads, record environment and use the profiler supported by the target Python version.',
    x.official_source_url='https://packaging.python.org/en/latest/', x.code_sha256='4d226d0a9f289d7bda70ea749ace1052fb98374621d5b350a433d61b3e44d996'
WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND x.slug='packaging-testing-profiling-and-performance-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.summary='A guided Python lab for Packaging, testing, profiling and performance, including a runnable example, walkthrough and targeted exercise.',
    x.difficulty='EXPERT', x.estimated_minutes=35, x.prerequisites='Functions, lists, exceptions, imports and basic terminal usage.',
    x.content_markdown='# Practical lab: Packaging, testing, profiling and performance in Python

## Measurable learning outcome
Write focused unit tests for a small transformation and explain how to package and measure a real project reproducibly.

## Prerequisites
Functions, lists, exceptions, imports and basic terminal usage.

## Build the example
```python
import io
import unittest


def active_names(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value.strip()]


class ActiveNamesTests(unittest.TestCase):
    def test_trims_and_filters_blank_values(self) -> None:
        self.assertEqual(active_names([" Ada ", "", "Grace"]), ["Ada", "Grace"])

    def test_empty_input(self) -> None:
        self.assertEqual(active_names([]), [])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"tests_passed={result.testsRun}; successful={result.wasSuccessful()}")
if not result.wasSuccessful():
    raise SystemExit(1)
```

## Walkthrough
1. Define a small deterministic function with an explicit input/output contract.
2. Write one normal test and one boundary test using `unittest.TestCase`.
3. Run the test suite and fail the process when any test fails.
4. Inspect the project''s `pyproject.toml` build-system and project metadata, then build a wheel in a clean environment.
5. Profile a representative workload using a profiler supported by the exact Python version; record the command and runtime details.

## Observed output
```text
tests_passed=2; successful=True
```

Captured locally with CPython 3.13.5 using `-I -S` on 2026-11-15, from a fresh temporary working directory. This subprocess is not an operating-system security sandbox. Timing/platform-dependent data is not used as a fixed expected result; this is not trusted-runner evidence and does not authorize publication.

## Test and failure cases
- A source checkout can pass tests while the built wheel omits required package data or dependencies.
- Tests that share mutable global state can pass alone and fail in a suite due to order dependence.
- Timing results vary with interpreter build, operating system, CPU load, warm-up and input distribution.
- Python 3.15''s profiler module names differ from older versions: `profile` is deprecated there, while `profiling.tracing` and `profiling.sampling` are the new documented modules.

## Project exercise
Package a small reusable library with `pyproject.toml`, add unit and integration tests, build a wheel and install it into a clean virtual environment. Capture dependency versions and compare a baseline/profiled run before and after one justified optimization.

## Review checklist
- [ ] Run the exact sample in the approved clean, constrained trusted runner.
- [ ] Confirm stdout, stderr, exit code, toolchain identity and exact code hash.
- [ ] Review the stated boundary and failure cases.
- [ ] Rebuild and install the distribution or package in a clean environment when the topic requires packaging.
- [ ] Complete independent source and editorial review.

## Sources
- [Python Packaging User Guide](https://packaging.python.org/en/latest/) — Overview and Flow; Tutorials; Specifications.
- [Python Library Reference — unittest](https://docs.python.org/3.15/library/unittest.html) — Test fixture; test case; test suite; test runner.
- [Python Library Reference — profiling.tracing](https://docs.python.org/3.15/library/profiling.tracing.html) — Deterministic profiling.
- [Python Library Reference — profiling.sampling](https://docs.python.org/3.15/library/profiling.sampling.html) — Statistical profiling.

Reviewed on 2026-11-15 against the Python 3.15.2 documentation snapshot. This source review does not change the record''s DRAFT status.

---
Status: DRAFT
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER
', x.language_version='CPython 3.13.5 local execution; target runtime pin pending', x.code_example='import io
import unittest


def active_names(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value.strip()]


class ActiveNamesTests(unittest.TestCase):
    def test_trims_and_filters_blank_values(self) -> None:
        self.assertEqual(active_names([" Ada ", "", "Grace"]), ["Ada", "Grace"])

    def test_empty_input(self) -> None:
        self.assertEqual(active_names([]), [])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(ActiveNamesTests)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"tests_passed={result.testsRun}; successful={result.wasSuccessful()}")
if not result.wasSuccessful():
    raise SystemExit(1)',
    x.expected_output='tests_passed=2; successful=True
', x.walkthrough='Define a small deterministic function with an explicit input/output contract.
Write one normal test and one boundary test using `unittest.TestCase`.
Run the test suite and fail the process when any test fails.
Inspect the project''s `pyproject.toml` build-system and project metadata, then build a wheel in a clean environment.
Profile a representative workload using a profiler supported by the exact Python version; record the command and runtime details.', x.project_exercise='Package a small reusable library with `pyproject.toml`, add unit and integration tests, build a wheel and install it into a clean virtual environment. Capture dependency versions and compare a baseline/profiled run before and after one justified optimization.',
    x.official_source_url='https://packaging.python.org/en/latest/', x.code_sha256='4d226d0a9f289d7bda70ea749ace1052fb98374621d5b350a433d61b3e44d996'
WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND x.slug='packaging-testing-profiling-and-performance-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='How do you make a Python package reproducible and how do you decide whether a performance optimization is justified?', x.short_answer='Declare project/build metadata and dependencies, test the built distribution in a clean environment, cover normal/boundary/failure behavior, and profile representative workloads before optimizing. Pin the toolchain and verify the profiler supported by the target Python version.', x.detailed_answer='A reliable package is more than a directory that imports on a developer''s machine. `pyproject.toml` describes build-system requirements and project metadata; the source distribution and wheel should be built and installed in a clean environment to catch missing files and dependencies. Unit tests verify focused contracts, while integration and compatibility tests validate interactions and supported environments. Fixtures must clean up resources, and tests should be independent of execution order. For performance, first measure a representative workload and profile the hot path rather than guessing. Record interpreter implementation/version/build, operating system, workload size, warm-up, repetitions and relevant dependencies. The current Python 3.15 docs describe `profiling.tracing` and `profiling.sampling`; the legacy `profile` module is deprecated since 3.15 and scheduled for removal in 3.17. Verify this against the actual deployment runtime before selecting tooling.',
    x.difficulty='EXPERT', x.experience_level='FRESHER', x.language_version='Python 3.15.2 documentation snapshot',
    x.follow_up_questions='Why should a wheel be tested separately from a source checkout?
What is the difference between unit and integration tests?
How can fixture leakage create order-dependent failures?
What changed in the Python 3.15 profiling documentation compared with older guidance?', x.interviewer_intent='Evaluates professional delivery practices: reproducible packaging, layered testing and evidence-driven performance work that respects version changes.',
    x.official_source_url='https://packaging.python.org/en/latest/'
WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND x.slug='packaging-testing-profiling-and-performance-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s JOIN language_reference_articles c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Packaging User Guide', s.source_url='https://packaging.python.org/en/latest/',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Overview and Flow; Tutorials; Specifications',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='REFERENCE' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — unittest','https://docs.python.org/3.15/library/unittest.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Test fixture; test case; test suite; test runner','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/unittest.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.tracing','https://docs.python.org/3.15/library/profiling.tracing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Deterministic profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.tracing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'REFERENCE',(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.sampling','https://docs.python.org/3.15/library/profiling.sampling.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Statistical profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='REFERENCE' AND z.content_id=(SELECT c.id FROM language_reference_articles c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-reference' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.sampling.html');

UPDATE learning_content_sources s JOIN tutorials c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Packaging User Guide', s.source_url='https://packaging.python.org/en/latest/',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Overview and Flow; Tutorials; Specifications',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='TUTORIAL' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — unittest','https://docs.python.org/3.15/library/unittest.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Test fixture; test case; test suite; test runner','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/unittest.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.tracing','https://docs.python.org/3.15/library/profiling.tracing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Deterministic profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.tracing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'TUTORIAL',(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.sampling','https://docs.python.org/3.15/library/profiling.sampling.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Statistical profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='TUTORIAL' AND z.content_id=(SELECT c.id FROM tutorials c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-practical-lab' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.sampling.html');

UPDATE learning_content_sources s JOIN interview_questions c ON c.id=s.content_id
JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id
SET s.source_title='Python Packaging User Guide', s.source_url='https://packaging.python.org/en/latest/',
    s.source_kind='OFFICIAL_DOCUMENTATION', s.source_section_hint='Overview and Flow; Tutorials; Specifications',
    s.source_version='Python 3.15.2 documentation snapshot', s.accessed_on='2026-11-15',
    s.licence_notes='Original Codivara explanation. Exact official section checked; do not reproduce source text. Independent editorial review remains pending.'
WHERE s.content_type='INTERVIEW' AND s.source_url='https://docs.python.org/3/reference/index.html' AND l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT';

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — unittest','https://docs.python.org/3.15/library/unittest.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Test fixture; test case; test suite; test runner','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/unittest.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.tracing','https://docs.python.org/3.15/library/profiling.tracing.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Deterministic profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.tracing.html');

INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,accessed_on,notes,source_section_hint,source_version,licence_notes)
SELECT 'INTERVIEW',(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT'),'Python Library Reference — profiling.sampling','https://docs.python.org/3.15/library/profiling.sampling.html','OFFICIAL_DOCUMENTATION','2026-11-15',
'Supporting source for the Python topic; section checked on 2026-11-15; independent editorial review remains pending.','Statistical profiling','Python 3.15.2 documentation snapshot',
'Use as technical support; original wording only; verify compatibility with the selected runtime before publication.'
WHERE (SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') IS NOT NULL AND NOT EXISTS (SELECT 1 FROM learning_content_sources z WHERE z.content_type='INTERVIEW' AND z.content_id=(SELECT c.id FROM interview_questions c JOIN languages l ON l.id=c.language_id JOIN language_topics t ON t.id=c.topic_id WHERE l.slug='python' AND t.slug='packaging-testing-profiling-and-performance' AND c.slug='packaging-testing-profiling-and-performance-interview' AND c.status='DRAFT' AND c.review_status='DRAFT') AND z.source_url='https://docs.python.org/3.15/library/profiling.sampling.html');
