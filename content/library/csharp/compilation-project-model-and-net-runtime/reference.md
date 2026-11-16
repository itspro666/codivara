# Compilation, project model and .NET runtime

## Core contract
A C# project is more than a source file: the SDK evaluates project properties and items, Roslyn compiles source into assemblies containing IL and metadata, and a compatible .NET runtime executes the program. The SDK version, target framework (TFM), language version and runtime are related but distinct inputs. A build that succeeds on one workstation may rely on an implicit SDK selection, package cache or environment variable that is absent in CI.

## Worked example
```csharp
// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");
```

The program reports a runtime version and the application base directory. Those values describe the process that actually started; they do not prove which SDK compiled the assembly. Capture `dotnet --info`, the TFM, `LangVersion`, restore inputs and publish command separately.

## Boundary and failure analysis
The target framework selects reference assemblies and runtime compatibility; LangVersion selects accepted language syntax. Pinning only one does not pin the other. `dotnet --version` is evaluated from the current working directory and SDK selection files can affect the result.

## Common misconceptions
- Treating the .NET SDK, target framework, C# language version and runtime as one version number.
- Assuming an SDK installed locally will be selected identically by CI.
- Confusing a successful `dotnet build` with a reproducible, trimmed, self-contained or framework-dependent publish.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [General structure of a C# program](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure) — General structure of a C# program; top-level statements and application entry point.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — LangVersion and language-feature compiler options.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `81f269c2724d8032d71370be28cda173e91c515592bddb8c62fce9a1faaa92fa`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
