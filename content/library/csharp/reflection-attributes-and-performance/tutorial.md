# Practical lab: Reflection, attributes and performance

## Measurable outcome
Define an attribute, inspect it through reflection and identify deployment constraints for metadata-dependent code.

## Prerequisites
Classes, attributes, generic collections and basic runtime deployment concepts.

## Starting code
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

## Guided investigation
1. Declare an Attribute-derived class with explicit AttributeUsage.
2. Apply it to a known type and retrieve it through reflection.
3. Test a type without the attribute and define the intended behavior.
4. Review whether the application will use trimming or AOT and what metadata must be preserved.
5. Benchmark a realistic reflection path against a direct interface/lookup only after profiling identifies it as material.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Create a plugin-discovery prototype based on attributes, then add explicit validation for missing/duplicate plugin keys and document what changes under trimmed publishing. Keep the prototype draft-only until tested in the actual publish mode.

## Evidence to attach before publication
- Exact code SHA-256: `363a2a14c750afd6a9cbff1117e0156ed60967bf82dce49db8baec09cf128b57`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Attributes and reflection](https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes) — Custom attributes, metadata and reflection APIs.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Language version and compiler feature configuration.
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Allocation behavior and GC performance context.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
