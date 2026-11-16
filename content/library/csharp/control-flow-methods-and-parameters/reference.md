# Control flow, methods and parameters

## Core contract
Control flow selects and repeats statements; methods create named units with parameter and return contracts. C# passes arguments by value by default, including reference values. `ref`, `out` and `in` change how a parameter aliases the caller's storage and impose additional call-site and definite-assignment rules. Prefer a return value or small result type for ordinary outputs; use ref-style parameters only when their semantics are required.

## Worked example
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

The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter. The method assigns the out parameter on every return path, satisfying definite assignment.

## Boundary and failure analysis
A negative score is rejected; a score exactly at 500 or 1000 must be covered by tests because threshold inclusivity is part of the method contract. Avoid deeply nested conditional operators when a switch or ordinary if blocks are clearer.

## Common misconceptions
- Forgetting that ordinary parameter passing is by value, even for object references.
- Failing to assign an `out` parameter on every exit path.
- Writing boundary comparisons without defining whether the threshold itself belongs to the lower or upper interval.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Methods (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods) — Method declarations, invocation, parameters and return values.
- [Selection statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements) — if, if-else and switch statements.
- [Iteration statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements) — for, foreach, do and while statements.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
