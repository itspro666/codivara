# Control flow, methods and parameters — C# interview

## Interview question
When should a C# method use `out`, and how does it differ from a normal parameter?

## Short answer
Use `out` for a value the method must assign for the caller. A normal parameter is passed by value; an `out` parameter is an output alias to the caller's variable and must be definitely assigned before the method returns.

## Detailed answer
C# passes ordinary arguments by value. For a reference type, the copied value is the object reference, which means a method can mutate the referenced object but cannot replace the caller's variable without a ref-style parameter. An `out` parameter explicitly communicates that the callee provides a value and the compiler enforces assignment on every returning path. `TryParse`-style APIs commonly pair a Boolean success result with an out value. For larger results, a named result type can be more readable and easier to extend.

## Follow-up questions
1. How does `ref` differ from `out`?
2. What restrictions apply to `in` parameters?
3. Why are exact threshold tests important?
4. When would a result record be clearer than multiple out parameters?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Methods (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods) — Method declarations, invocation, parameters and return values.
- [Selection statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements) — if, if-else and switch statements.
- [Iteration statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements) — for, foreach, do and while statements.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
