# Interview preparation: Functions, scope and closures in Python

## Interview question
What is a closure in Python, and how do `nonlocal` and the default-argument evaluation rule affect it?

## Interview-ready short answer
A closure retains access to bindings from an enclosing function scope. `nonlocal` rebinds an enclosing local name. Default argument expressions are evaluated once when the function is defined, so mutable defaults can be shared unexpectedly.

## Detailed technical answer
A nested function can refer to names in an enclosing function's scope. Python retains the relevant closure cells when the inner function outlives the outer call. Reading a captured value is different from rebinding it: `nonlocal` declares that assignments target the nearest enclosing function binding. Without that declaration, an assignment makes the name local in the current function. Default parameter expressions are evaluated when the `def` statement runs, so `def add(item, items=[])` reuses the same list across calls. Use a `None` sentinel and allocate a new list inside the function when per-call state is intended. Closures are useful for encapsulating small stateful callables, but large or long-lived hidden state may be clearer as an object.

## Misconceptions and probing points
- Assuming closures take an immutable snapshot of a variable's value.
- Using `global` where `nonlocal` is the correct nested-scope operation.
- Using a list or dictionary as a default argument to accumulate per-call state.
- Assuming annotations reject invalid runtime values.

## Follow-up questions
1. Why can reading a name before assignment cause `UnboundLocalError`?
2. When should a closure be replaced by a class?
3. How would you fix a mutable default argument?
4. What does a closure retain after its outer function returns?

## Interviewer intent
Checks practical knowledge of lexical scope, function object behavior and common state-sharing bugs in callbacks and APIs.

## Source basis
- [Python Language Reference — Compound statements](https://docs.python.org/3.15/reference/compound_stmts.html) — §8.7 Function definitions.
- [Python Language Reference — Execution model](https://docs.python.org/3.15/reference/executionmodel.html) — §4.2 Naming and binding; §4.2.2 Resolution of names.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
