# Compilation, project model and .NET runtime — C# interview

## Interview question
Why is pinning only the .NET runtime insufficient to make a C# build reproducible?

## Short answer
The SDK and Roslyn compiler perform restore/build and determine available language features; the TFM determines reference assemblies and runtime compatibility; the installed runtime executes the output. Each must be specified and verified for the intended deployment.

## Detailed answer
A reproducible build records the SDK selection, compiler language version, target framework, package graph, build configuration and publish mode. `global.json` can constrain SDK selection, while `TargetFramework` and `LangVersion` control different compatibility surfaces. The runtime version observed by a program is execution evidence, not proof of the compiler used. CI should use a clean checkout, deterministic dependency restore and the same pinned build command as release packaging.

## Follow-up questions
1. What does `global.json` pin and what does it not pin?
2. Why can `LangVersion` differ from the target framework default?
3. How do framework-dependent and self-contained deployment differ?
4. Which build metadata should be retained for incident reproduction?

## Practical verification prompt
Review this small sample and explain the invariant, one boundary case and one failure case before running it with a pinned C# 14 / .NET 10 toolchain:

```csharp
// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");
```

Do not claim an output or performance characteristic until the exact sample has trusted-runner evidence.

## Source sections checked
- [General structure of a C# program](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure) — General structure of a C# program; top-level statements and application entry point.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — LangVersion and language-feature compiler options.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
