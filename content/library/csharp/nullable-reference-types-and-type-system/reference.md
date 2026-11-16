# Nullable reference types and type system

## Core contract
Nullable reference types add compile-time annotations and flow analysis to express whether a reference is expected to be null. `string` and `string?` communicate different contracts when nullable analysis is enabled, but they are not distinct runtime CLR types. The compiler reports possible null dereferences and contract mismatches; external data, reflection, oblivious assemblies and suppressed warnings can still produce null at runtime.

## Worked example
```csharp
static string NormalizeName(string? name)
{
    if (string.IsNullOrWhiteSpace(name))
        return "(unknown)";

    return name.Trim();
}

Console.WriteLine(NormalizeName(null));
Console.WriteLine(NormalizeName("  Ada  "));
```

The guard narrows the maybe-null parameter before Trim is called. The function makes its null policy explicit instead of using the null-forgiving operator to silence analysis.

## Boundary and failure analysis
Nullable analysis is a compile-time feature and does not validate JSON, database values or arbitrary runtime inputs. `!` changes compiler analysis, not the runtime value. A nullability annotation mismatch can cross assembly boundaries when one side was compiled with nullable analysis disabled.

## Common misconceptions
- Assuming nullable reference types create a runtime wrapper type.
- Using `!` to suppress a warning without proving the invariant.
- Treating a non-nullable annotation as runtime validation for untrusted input.
- Ignoring nullable warnings when integrating older or oblivious libraries.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Nullable reference types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types) — Nullable annotations, null-state analysis and compiler diagnostics.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Nullable compiler option and warning context.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `08563e38f0bc101df12df3a93d5046f867a7b31a0891e63db4f2a6c3ec24eb81`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
