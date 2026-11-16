# Reflection, attributes and performance — C# interview

## Interview question
What trade-offs does reflection introduce in a production .NET application?

## Short answer
Reflection enables metadata inspection and dynamic member access, but moves some errors to runtime, can add overhead and may conflict with trimming/AOT unless required metadata is preserved. Attributes provide declarative metadata; they do not themselves execute behavior.

## Detailed answer
Attributes store metadata on program elements, and reflection APIs such as Type and MemberInfo retrieve that information at runtime. This is useful for serializers, plugin discovery and frameworks, but dynamic access can be harder for compilers and linkers to analyze. A trimmed or AOT application may need explicit preservation annotations or generated alternatives. Performance should be measured with representative inputs, warm-up and the actual runtime/publish configuration; do not claim reflection is always slow or that caching always solves the problem without evidence.

## Follow-up questions
1. How do AttributeUsage settings affect inheritance and multiplicity?
2. Why can trimming affect reflection-based discovery?
3. When is source generation preferable to reflection?
4. What makes a microbenchmark representative?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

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

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [Attributes and reflection](https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes) — Custom attributes, metadata and reflection APIs.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Language version and compiler feature configuration.
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Allocation behavior and GC performance context.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
