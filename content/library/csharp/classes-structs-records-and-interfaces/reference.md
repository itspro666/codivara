# Classes, structs, records and interfaces

## Core contract
A class defines a reference type; a struct defines a value type. A record adds compiler-generated data-oriented behavior such as value equality and `with` support, but `record class` remains a reference type and `record struct` remains a value type. An interface defines a contract that unrelated types can implement. Select the construct from identity, mutability, copying and abstraction requirements—not from a rule that records are always better for DTOs or structs are always faster.

## Worked example
```csharp
public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);
```

The interface exposes a small capability; the record class models an entity-like reference with value-based generated equality; the readonly record struct models a small value. The example intentionally distinguishes reference/value behavior rather than asserting performance.

## Boundary and failure analysis
Generated record equality includes the record's value components; that may not match domain identity. Struct copying duplicates the struct's fields and can be expensive or surprising when it contains mutable references. An interface does not guarantee immutability of implementations.

## Common misconceptions
- Assuming every record is a value type.
- Using record value equality when entity identity is the domain rule.
- Making a large or mutable struct and ignoring copying semantics.
- Treating an interface as a guarantee of thread safety or immutability.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Class declarations, constructors, members and object initializers.
- [C# structs](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/structs) — Structs as value types; copying and readonly structs.
- [C# record types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Record class, record struct, value equality and with expressions.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface contracts and implementation.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `d1093d633647d275aa12098fe98bc637654226db76fe3252db03204688f500ab`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
