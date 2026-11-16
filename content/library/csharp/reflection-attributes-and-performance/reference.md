# Reflection, attributes and performance

## Core contract
Attributes attach declarative metadata to assemblies, types and members. Reflection reads that metadata and can inspect types or invoke members dynamically, but it introduces runtime coupling and may be constrained by trimming, ahead-of-time compilation or security policy. Performance work must begin with a measured workload and a reproducible benchmark; reflection, allocation counts and GC behavior should be measured rather than guessed.

## Worked example
```csharp
[AttributeUsage(AttributeTargets.Class, Inherited = false)]
sealed class ExportAttribute : Attribute
{
    public ExportAttribute(string key) => Key = key;
    public string Key { get; }
}

[Export("invoice")]
sealed class Invoice { }

var export = typeof(Invoice).GetCustomAttributes(typeof(ExportAttribute), false)
    .Cast<ExportAttribute>()
    .Single();
Console.WriteLine(export.Key);
```

The custom attribute stores declarative metadata on a type; reflection reads the attribute instance at runtime. The example assumes a console project with the standard LINQ namespace available through implicit usings or an explicit `using System.Linq;`.

## Boundary and failure analysis
Reflection lookups can return no attribute or multiple attributes depending on AttributeUsage and inheritance settings. Trimming/AOT can remove metadata or members not statically visible to the linker unless the required members are preserved. Reflection-based activation can fail at runtime where direct calls would be compile-time checked.

## Common misconceptions
- Using reflection for behavior that can be expressed with ordinary interfaces or generic constraints.
- Assuming all metadata and members survive trimming or AOT publication.
- Using reflection lookup without handling missing or ambiguous results.
- Optimizing based on intuition instead of a representative benchmark.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Attributes and reflection](https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes) — Custom attributes, metadata and reflection APIs.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Language version and compiler feature configuration.
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Allocation behavior and GC performance context.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `363a2a14c750afd6a9cbff1117e0156ed60967bf82dce49db8baec09cf128b57`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
