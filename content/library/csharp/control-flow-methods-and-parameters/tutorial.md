# Practical lab: Control flow, methods and parameters

## Measurable outcome
Design a method contract with defined return behavior, parameter semantics and threshold boundaries.

## Prerequisites
Boolean expressions, methods, local variables and conditional statements.

## Starting code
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

## Guided investigation
1. Write a method signature before writing its body; state input range and output meaning.
2. Implement a success/failure return with an `out` result.
3. Add branches for normal values and invalid input.
4. Test values immediately below, equal to and immediately above every threshold.
5. Review whether a tuple or record return would be clearer than an `out` parameter.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a shipping-cost calculator with a validated weight range and an explicit result type for either a quote or a validation error. Include exact threshold tests and avoid mutating caller state.

## Evidence to attach before publication
- Exact code SHA-256: `2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Methods (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods) — Method declarations, invocation, parameters and return values.
- [Selection statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements) — if, if-else and switch statements.
- [Iteration statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements) — for, foreach, do and while statements.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
