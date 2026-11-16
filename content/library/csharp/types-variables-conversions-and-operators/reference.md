# Types, variables, conversions and operators

## Core contract
C# variables are statically typed. Value-type assignment copies the value; reference-type assignment copies a reference, so two variables can refer to the same object. Numeric conversions may be implicit or explicit, and checked contexts can detect integral overflow where the selected operation is checked. `decimal` is generally appropriate for decimal financial quantities, while `double` is suited to binary floating-point calculations; neither choice removes the need to define rounding rules.

## Worked example
```csharp
int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");
```

The example keeps the monetary calculation in `decimal`, then makes a narrowing conversion explicit. The checked conversion throws if the value is outside the target integral range or cannot be represented as an integral value under the conversion rules.

## Boundary and failure analysis
A checked context detects overflow for the integral operations/conversions it covers; it does not reject an in-range fractional decimal conversion, which truncates toward zero. It also does not make floating-point arithmetic exact. A numeric representation is not a business rounding policy.

## Common misconceptions
- Assuming all assignments copy objects rather than distinguish values from references.
- Assuming a cast is a validation rule or preserves precision.
- Using binary floating point for currency without an explicit rounding and scale policy.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [The C# type system](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types) — Value types and reference types; type categories and assignment semantics.
- [Built-in types](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types) — Built-in value types and reference types.
- [C# operators and expressions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators) — Arithmetic, comparison, Boolean, equality and conversion-related operators.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `6b16de138a10582921ad93a875ace3c8df56a1bcb5898cdf2be572d928f3508c`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
