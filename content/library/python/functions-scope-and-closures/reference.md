# Functions, scope and closures in Python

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
- Assuming closures take an immutable snapshot of a variable's value.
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
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Execution evidence: CPython 3.13.5 local run; trusted-runner verification pending
Editorial review: PENDING
Code verification status: PENDING_TRUSTED_RUNNER

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
