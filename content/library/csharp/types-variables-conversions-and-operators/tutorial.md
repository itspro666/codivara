# Practical lab: Types, variables, conversions and operators

## Measurable outcome
Trace C# value and reference assignment and make numeric conversions explicit and testable.

## Prerequisites
Basic variables, literals, arithmetic and conditional expressions.

## Starting code
```csharp
int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");
```

## Guided investigation
1. Declare one value type and one reference type, then assign each to a second variable.
2. Mutate the second variable and observe which original variable sees the change.
3. Compute a decimal amount and convert it to an integer inside a checked context.
4. Test an in-range whole value, a fractional value (and observe truncation), and an out-of-range value (and observe checked overflow).
5. Explain which behavior is a type-system rule and which is an application rounding decision.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a quantity-and-price calculation with explicit currency scale, a checked quantity conversion and tests for zero, maximum supported quantity and overflow. Reject values outside the domain before persisting them.

## Evidence to attach before publication
- Exact code SHA-256: `6b16de138a10582921ad93a875ace3c8df56a1bcb5898cdf2be572d928f3508c`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [The C# type system](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types) — Value types and reference types; type categories and assignment semantics.
- [Built-in types](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types) — Built-in value types and reference types.
- [C# operators and expressions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators) — Arithmetic, comparison, Boolean, equality and conversion-related operators.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
