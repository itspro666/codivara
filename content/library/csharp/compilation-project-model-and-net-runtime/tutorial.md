# Practical lab: Compilation, project model and .NET runtime

## Measurable outcome
Create a minimal .NET console project and identify each versioned part of its build and execution contract.

## Prerequisites
A terminal, a .NET SDK and basic familiarity with source files and command-line tools.

## Starting code
```csharp
// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");
```

## Guided investigation
1. Run `dotnet --info` and record installed SDKs and runtimes.
2. Create a console project and inspect its target framework and package references.
3. Set or inspect `LangVersion` explicitly; do not use `latest` for a reproducible teaching sample.
4. Build from a clean checkout with restored dependencies and record the exact command.
5. Run the resulting assembly and compare runtime information with the build metadata.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Add a CI job that builds the same project from a clean checkout with an SDK pinned by `global.json`. Record the TFM and compiler language version in the build artifact metadata; make the job fail if an unexpected SDK is selected.

## Evidence to attach before publication
- Exact code SHA-256: `81f269c2724d8032d71370be28cda173e91c515592bddb8c62fce9a1faaa92fa`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [General structure of a C# program](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure) — General structure of a C# program; top-level statements and application entry point.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — LangVersion and language-feature compiler options.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
