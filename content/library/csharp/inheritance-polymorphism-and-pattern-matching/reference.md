# Inheritance, polymorphism and pattern matching

## Core contract
Inheritance expresses an is-a relationship and allows derived types to specialize a base contract. Virtual dispatch selects an override based on the runtime type. Pattern matching tests a value against type, constant, relational or property shapes and can bind matched values. Prefer composition or interfaces when shared behavior does not form a stable substitutable base-type contract.

## Worked example
```csharp
public abstract record Message;
public sealed record TextMessage(string Text) : Message;
public sealed record RetryMessage(int Attempt) : Message;

static string Describe(Message message) => message switch
{
    TextMessage { Text.Length: > 0 } text => $"text:{text.Text.Length}",
    TextMessage => "text:empty",
    RetryMessage { Attempt: >= 3 } => "retry:limit",
    RetryMessage retry when retry.Attempt >= 0 => $"retry:{retry.Attempt}",
    _ => throw new ArgumentOutOfRangeException(nameof(message))
};
```

The switch expression selects a branch from the runtime record type and property shape. The final discard branch makes the failure/unsupported case explicit instead of silently returning a default value.

## Boundary and failure analysis
Pattern order matters: a broader pattern placed before a narrower one can make the narrower case unreachable. Exhaustiveness depends on the type hierarchy and compiler analysis; adding a new derived case may require updating the switch.

## Common misconceptions
- Creating deep inheritance hierarchies for code reuse without a substitutability contract.
- Forgetting that virtual dispatch is based on the runtime object type.
- Ordering broad patterns before specific patterns.
- Assuming a switch expression will automatically cover future derived types.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara's trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Base classes, derived classes and virtual members.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface implementation and polymorphic contracts.
- [Pattern matching](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns) — Type, declaration, property, relational, logical and list patterns.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `736602dced622a9b110e7cd44a77eedcd98b7ed429d15f82034b5ac7ba278893`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
