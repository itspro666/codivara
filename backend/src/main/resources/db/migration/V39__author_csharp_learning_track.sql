-- Codivara V39: complete C# 14 / .NET 10 topic-specific draft authoring and source mapping.

-- UPDATE-only. Stable language/topic/content IDs, relationships and publication state are preserved.

-- All content remains DRAFT and PENDING trusted-runner / independent editorial review.

-- Apply only after a verified MySQL 8.4 backup and clean/existing-schema rehearsal.

SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Compilation, project model and .NET runtime — C# reference',
    x.summary='Compilation, project model and .NET runtime in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Compilation, project model and .NET runtime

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
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");',
    x.expected_output=NULL,
    x.explanation='The program reports a runtime version and the application base directory. Those values describe the process that actually started; they do not prove which SDK compiled the assembly. Capture `dotnet --info`, the TFM, `LangVersion`, restore inputs and publish command separately.',
    x.common_mistakes='- Treating the .NET SDK, target framework, C# language version and runtime as one version number.
- Assuming an SDK installed locally will be selected identically by CI.
- Confusing a successful `dotnet build` with a reproducible, trimmed, self-contained or framework-dependent publish.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure',
    x.code_sha256='81f269c2724d8032d71370be28cda173e91c515592bddb8c62fce9a1faaa92fa',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='compilation-project-model-and-net-runtime' AND x.slug='compilation-project-model-and-net-runtime-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Compilation, project model and .NET runtime — practical C# lab',
    x.summary='Compilation, project model and .NET runtime in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='50',
    x.prerequisites='A terminal, a .NET SDK and basic familiarity with source files and command-line tools.',
    x.content_markdown='# Practical lab: Compilation, project model and .NET runtime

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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");',
    x.expected_output=NULL,
    x.walkthrough='The program reports a runtime version and the application base directory. Those values describe the process that actually started; they do not prove which SDK compiled the assembly. Capture `dotnet --info`, the TFM, `LangVersion`, restore inputs and publish command separately.',
    x.project_exercise='Add a CI job that builds the same project from a clean checkout with an SDK pinned by `global.json`. Record the TFM and compiler language version in the build artifact metadata; make the job fail if an unexpected SDK is selected.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='81f269c2724d8032d71370be28cda173e91c515592bddb8c62fce9a1faaa92fa'
WHERE l.slug='csharp' AND t.slug='compilation-project-model-and-net-runtime' AND x.slug='compilation-project-model-and-net-runtime-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Compilation, project model and .NET runtime — C# interview',
    x.question_text='Why is pinning only the .NET runtime insufficient to make a C# build reproducible?',
    x.short_answer='The SDK and Roslyn compiler perform restore/build and determine available language features; the TFM determines reference assemblies and runtime compatibility; the installed runtime executes the output. Each must be specified and verified for the intended deployment.',
    x.detailed_answer='A reproducible build records the SDK selection, compiler language version, target framework, package graph, build configuration and publish mode. `global.json` can constrain SDK selection, while `TargetFramework` and `LangVersion` control different compatibility surfaces. The runtime version observed by a program is execution evidence, not proof of the compiler used. CI should use a clean checkout, deterministic dependency restore and the same pinned build command as release packaging.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='// Run inside a .NET 10 console project.
Console.WriteLine($"Runtime: {Environment.Version}");
Console.WriteLine($"Base directory: {AppContext.BaseDirectory}");',
    x.expected_output=NULL,
    x.follow_up_questions='1. What does `global.json` pin and what does it not pin?
2. Why can `LangVersion` differ from the target framework default?
3. How do framework-dependent and self-contained deployment differ?
4. Which build metadata should be retained for incident reproduction?',
    x.interviewer_intent='Assess topic-specific reasoning about Compilation, project model and .NET runtime, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='compilation-project-model-and-net-runtime' AND x.slug='compilation-project-model-and-net-runtime-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='General structure of a C# program', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure', s.source_section_hint='General structure of a C# program; top-level statements and application entry point',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='compilation-project-model-and-net-runtime-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='General structure of a C# program', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure', s.source_section_hint='General structure of a C# program; top-level statements and application entry point',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='compilation-project-model-and-net-runtime-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='General structure of a C# program', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure', s.source_section_hint='General structure of a C# program; top-level statements and application entry point',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='compilation-project-model-and-net-runtime-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Types, variables, conversions and operators — C# reference',
    x.summary='Types, variables, conversions and operators in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Types, variables, conversions and operators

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
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");',
    x.expected_output=NULL,
    x.explanation='The example keeps the monetary calculation in `decimal`, then makes a narrowing conversion explicit. The checked conversion throws if the value is outside the target integral range or cannot be represented as an integral value under the conversion rules.',
    x.common_mistakes='- Assuming all assignments copy objects rather than distinguish values from references.
- Assuming a cast is a validation rule or preserves precision.
- Using binary floating point for currency without an explicit rounding and scale policy.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types',
    x.code_sha256='6b16de138a10582921ad93a875ace3c8df56a1bcb5898cdf2be572d928f3508c',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='types-variables-conversions-and-operators' AND x.slug='types-variables-conversions-and-operators-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Types, variables, conversions and operators — practical C# lab',
    x.summary='Types, variables, conversions and operators in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='50',
    x.prerequisites='Basic variables, literals, arithmetic and conditional expressions.',
    x.content_markdown='# Practical lab: Types, variables, conversions and operators

## Measurable outcome
Trace C# value and reference assignment and make numeric conversions explicit and testable.

## Prerequisites
Basic variables, literals, arithmetic and conditional expressions.

## Starting code
```csharp
int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");
```

## Guided investigation
1. Declare one value type and one reference type, then assign each to a second variable.
2. Mutate the second variable and observe which original variable sees the change.
3. Compute a decimal amount and convert it to an integer inside a checked context.
4. Test an in-range whole value, a fractional value (and observe truncation), and an out-of-range value (and observe checked overflow).
5. Explain which behavior is a type-system rule and which is an application rounding decision.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a quantity-and-price calculation with explicit currency scale, a checked quantity conversion and tests for zero, maximum supported quantity and overflow. Reject values outside the domain before persisting them.

## Evidence to attach before publication
- Exact code SHA-256: `6b16de138a10582921ad93a875ace3c8df56a1bcb5898cdf2be572d928f3508c`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [The C# type system](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types) — Value types and reference types; type categories and assignment semantics.
- [Built-in types](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/built-in-types) — Built-in value types and reference types.
- [C# operators and expressions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators) — Arithmetic, comparison, Boolean, equality and conversion-related operators.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");',
    x.expected_output=NULL,
    x.walkthrough='The example keeps the monetary calculation in `decimal`, then makes a narrowing conversion explicit. The checked conversion throws if the value is outside the target integral range or cannot be represented as an integral value under the conversion rules.',
    x.project_exercise='Implement a quantity-and-price calculation with explicit currency scale, a checked quantity conversion and tests for zero, maximum supported quantity and overflow. Reject values outside the domain before persisting them.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='6b16de138a10582921ad93a875ace3c8df56a1bcb5898cdf2be572d928f3508c'
WHERE l.slug='csharp' AND t.slug='types-variables-conversions-and-operators' AND x.slug='types-variables-conversions-and-operators-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Types, variables, conversions and operators — C# interview',
    x.question_text='What is the difference between copying a value type and copying a reference-type variable in C#?',
    x.short_answer='A value-type assignment copies the value. A reference-type assignment copies the reference, so both variables may refer to the same object. This distinction affects observable mutation, not simply where a variable is stored.',
    x.detailed_answer='For a value type such as `int` or a user-defined struct, assignment produces an independent value copy. For a class instance, assignment copies the object reference; both variables can then observe mutations to the same instance. Numeric conversions are separately governed by conversion rules and may narrow or lose information. A robust answer identifies the actual declared type, uses explicit conversions where intent is important, and tests boundary behavior rather than assuming a cast validates data.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='int units = 3;
decimal unitPrice = 12.50m;
decimal subtotal = units * unitPrice;
int whole = checked((int)subtotal);
Console.WriteLine($"{subtotal:0.00} / {whole}");',
    x.expected_output=NULL,
    x.follow_up_questions='1. Does a reference-type local variable contain the object itself?
2. When can boxing occur?
3. What does a checked context cover?
4. Why is decimal often selected for currency values?',
    x.interviewer_intent='Assess topic-specific reasoning about Types, variables, conversions and operators, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='types-variables-conversions-and-operators' AND x.slug='types-variables-conversions-and-operators-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The C# type system', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types', s.source_section_hint='Value types and reference types; type categories and assignment semantics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='types-variables-conversions-and-operators-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='The C# type system', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types', s.source_section_hint='Value types and reference types; type categories and assignment semantics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='types-variables-conversions-and-operators-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='The C# type system', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types', s.source_section_hint='Value types and reference types; type categories and assignment semantics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='types-variables-conversions-and-operators-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, methods and parameters — C# reference',
    x.summary='Control flow, methods and parameters in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Control flow, methods and parameters

## Core contract
Control flow selects and repeats statements; methods create named units with parameter and return contracts. C# passes arguments by value by default, including reference values. `ref`, `out` and `in` change how a parameter aliases the caller''s storage and impose additional call-site and definite-assignment rules. Prefer a return value or small result type for ordinary outputs; use ref-style parameters only when their semantics are required.

## Worked example
```csharp
static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);
```

The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter. The method assigns the out parameter on every return path, satisfying definite assignment.

## Boundary and failure analysis
A negative score is rejected; a score exactly at 500 or 1000 must be covered by tests because threshold inclusivity is part of the method contract. Avoid deeply nested conditional operators when a switch or ordinary if blocks are clearer.

## Common misconceptions
- Forgetting that ordinary parameter passing is by value, even for object references.
- Failing to assign an `out` parameter on every exit path.
- Writing boundary comparisons without defining whether the threshold itself belongs to the lower or upper interval.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Methods (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods) — Method declarations, invocation, parameters and return values.
- [Selection statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements) — if, if-else and switch statements.
- [Iteration statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements) — for, foreach, do and while statements.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);',
    x.expected_output=NULL,
    x.explanation='The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter. The method assigns the out parameter on every return path, satisfying definite assignment.',
    x.common_mistakes='- Forgetting that ordinary parameter passing is by value, even for object references.
- Failing to assign an `out` parameter on every exit path.
- Writing boundary comparisons without defining whether the threshold itself belongs to the lower or upper interval.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods',
    x.code_sha256='2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='control-flow-methods-and-parameters' AND x.slug='control-flow-methods-and-parameters-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, methods and parameters — practical C# lab',
    x.summary='Control flow, methods and parameters in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='BEGINNER',
    x.estimated_minutes='50',
    x.prerequisites='Boolean expressions, methods, local variables and conditional statements.',
    x.content_markdown='# Practical lab: Control flow, methods and parameters

## Measurable outcome
Design a method contract with defined return behavior, parameter semantics and threshold boundaries.

## Prerequisites
Boolean expressions, methods, local variables and conditional statements.

## Starting code
```csharp
static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);
```

## Guided investigation
1. Write a method signature before writing its body; state input range and output meaning.
2. Implement a success/failure return with an `out` result.
3. Add branches for normal values and invalid input.
4. Test values immediately below, equal to and immediately above every threshold.
5. Review whether a tuple or record return would be clearer than an `out` parameter.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a shipping-cost calculator with a validated weight range and an explicit result type for either a quote or a validation error. Include exact threshold tests and avoid mutating caller state.

## Evidence to attach before publication
- Exact code SHA-256: `2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Methods (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods) — Method declarations, invocation, parameters and return values.
- [Selection statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/selection-statements) — if, if-else and switch statements.
- [Iteration statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/iteration-statements) — for, foreach, do and while statements.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);',
    x.expected_output=NULL,
    x.walkthrough='The `Try...` method returns success as a Boolean and places the computed output in an `out` parameter. The method assigns the out parameter on every return path, satisfying definite assignment.',
    x.project_exercise='Build a shipping-cost calculator with a validated weight range and an explicit result type for either a quote or a validation error. Include exact threshold tests and avoid mutating caller state.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='2c796aa149bb40a515f85739d81230800894f50991f3f966835497d7fd148a8f'
WHERE l.slug='csharp' AND t.slug='control-flow-methods-and-parameters' AND x.slug='control-flow-methods-and-parameters-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, methods and parameters — C# interview',
    x.question_text='When should a C# method use `out`, and how does it differ from a normal parameter?',
    x.short_answer='Use `out` for a value the method must assign for the caller. A normal parameter is passed by value; an `out` parameter is an output alias to the caller''s variable and must be definitely assigned before the method returns.',
    x.detailed_answer='C# passes ordinary arguments by value. For a reference type, the copied value is the object reference, which means a method can mutate the referenced object but cannot replace the caller''s variable without a ref-style parameter. An `out` parameter explicitly communicates that the callee provides a value and the compiler enforces assignment on every returning path. `TryParse`-style APIs commonly pair a Boolean success result with an out value. For larger results, a named result type can be more readable and easier to extend.',
    x.difficulty='BEGINNER',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static bool TryGetDiscount(int points, out decimal discount)
{
    if (points < 0)
    {
        discount = 0m;
        return false;
    }

    discount = points >= 1000 ? 0.15m : points >= 500 ? 0.05m : 0m;
    return true;
}

if (TryGetDiscount(650, out var discount))
    Console.WriteLine(discount);',
    x.expected_output=NULL,
    x.follow_up_questions='1. How does `ref` differ from `out`?
2. What restrictions apply to `in` parameters?
3. Why are exact threshold tests important?
4. When would a result record be clearer than multiple out parameters?',
    x.interviewer_intent='Assess topic-specific reasoning about Control flow, methods and parameters, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='control-flow-methods-and-parameters' AND x.slug='control-flow-methods-and-parameters-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Methods (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods', s.source_section_hint='Method declarations, invocation, parameters and return values',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='control-flow-methods-and-parameters-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Methods (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods', s.source_section_hint='Method declarations, invocation, parameters and return values',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='control-flow-methods-and-parameters-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Methods (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/methods', s.source_section_hint='Method declarations, invocation, parameters and return values',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='control-flow-methods-and-parameters-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, structs, records and interfaces — C# reference',
    x.summary='Classes, structs, records and interfaces in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Classes, structs, records and interfaces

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
Generated record equality includes the record''s value components; that may not match domain identity. Struct copying duplicates the struct''s fields and can be expensive or surprising when it contains mutable references. An interface does not guarantee immutability of implementations.

## Common misconceptions
- Assuming every record is a value type.
- Using record value equality when entity identity is the domain rule.
- Making a large or mutable struct and ignoring copying semantics.
- Treating an interface as a guarantee of thread safety or immutability.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);',
    x.expected_output=NULL,
    x.explanation='The interface exposes a small capability; the record class models an entity-like reference with value-based generated equality; the readonly record struct models a small value. The example intentionally distinguishes reference/value behavior rather than asserting performance.',
    x.common_mistakes='- Assuming every record is a value type.
- Using record value equality when entity identity is the domain rule.
- Making a large or mutable struct and ignoring copying semantics.
- Treating an interface as a guarantee of thread safety or immutability.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.code_sha256='d1093d633647d275aa12098fe98bc637654226db76fe3252db03204688f500ab',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='classes-structs-records-and-interfaces' AND x.slug='classes-structs-records-and-interfaces-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, structs, records and interfaces — practical C# lab',
    x.summary='Classes, structs, records and interfaces in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='50',
    x.prerequisites='Types, constructors, properties, assignment and basic object-oriented design.',
    x.content_markdown='# Practical lab: Classes, structs, records and interfaces

## Measurable outcome
Choose and implement a class, struct, record and interface based on explicit domain semantics.

## Prerequisites
Types, constructors, properties, assignment and basic object-oriented design.

## Starting code
```csharp
public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);
```

## Guided investigation
1. Model an entity with a class or record class and write down its identity rule.
2. Model a small coordinate or measurement as a readonly struct.
3. Extract a capability into an interface and implement it in two distinct types.
4. Test record equality, reference equality and struct copying separately.
5. Document when changing a type from class to struct would be a breaking semantic change.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Model a payment-method abstraction with two implementations and a separate immutable value type for currency amount. Write tests that distinguish identity from value equality.

## Evidence to attach before publication
- Exact code SHA-256: `d1093d633647d275aa12098fe98bc637654226db76fe3252db03204688f500ab`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Class declarations, constructors, members and object initializers.
- [C# structs](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/structs) — Structs as value types; copying and readonly structs.
- [C# record types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Record class, record struct, value equality and with expressions.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface contracts and implementation.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);',
    x.expected_output=NULL,
    x.walkthrough='The interface exposes a small capability; the record class models an entity-like reference with value-based generated equality; the readonly record struct models a small value. The example intentionally distinguishes reference/value behavior rather than asserting performance.',
    x.project_exercise='Model a payment-method abstraction with two implementations and a separate immutable value type for currency amount. Write tests that distinguish identity from value equality.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='d1093d633647d275aa12098fe98bc637654226db76fe3252db03204688f500ab'
WHERE l.slug='csharp' AND t.slug='classes-structs-records-and-interfaces' AND x.slug='classes-structs-records-and-interfaces-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Classes, structs, records and interfaces — C# interview',
    x.question_text='How do class, struct, record class and record struct differ in C#?',
    x.short_answer='Classes and record classes are reference types; structs and record structs are value types. The record modifier adds data-oriented generated behavior such as value equality and `with` expressions, but it does not change the underlying class-versus-struct category.',
    x.detailed_answer='Choose a class when object identity, shared mutable state or inheritance is central. Choose a struct for a small value with clear copy semantics; prefer readonly structs when immutability is appropriate. Records are useful when value equality and data-centric operations are desired. `record class` still uses reference-type assignment, while `record struct` copies its value. Interfaces describe a contract and allow multiple implementations, but they do not impose immutability, ownership or performance properties.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public interface IHasId { Guid Id { get; } }
public sealed record Customer(Guid Id, string Email) : IHasId;
public readonly record struct Point(int X, int Y);

IHasId customer = new Customer(Guid.NewGuid(), "reader@example.test");
Point origin = new(0, 0);
Console.WriteLine(customer.Id != Guid.Empty && origin.X == 0);',
    x.expected_output=NULL,
    x.follow_up_questions='1. Why can record equality be wrong for an entity with database identity?
2. What happens when a struct is copied?
3. When should a struct be readonly?
4. Can an interface guarantee that an implementation is thread-safe?',
    x.interviewer_intent='Assess topic-specific reasoning about Classes, structs, records and interfaces, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='classes-structs-records-and-interfaces' AND x.slug='classes-structs-records-and-interfaces-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Class declarations, constructors, members and object initializers',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='classes-structs-records-and-interfaces-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Class declarations, constructors, members and object initializers',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='classes-structs-records-and-interfaces-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Class declarations, constructors, members and object initializers',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='classes-structs-records-and-interfaces-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, polymorphism and pattern matching — C# reference',
    x.summary='Inheritance, polymorphism and pattern matching in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Inheritance, polymorphism and pattern matching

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
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public abstract record Message;
public sealed record TextMessage(string Text) : Message;
public sealed record RetryMessage(int Attempt) : Message;

static string Describe(Message message) => message switch
{
    TextMessage { Text.Length: > 0 } text => $"text:{text.Text.Length}",
    TextMessage => "text:empty",
    RetryMessage { Attempt: >= 3 } => "retry:limit",
    RetryMessage retry when retry.Attempt >= 0 => $"retry:{retry.Attempt}",
    _ => throw new ArgumentOutOfRangeException(nameof(message))
};',
    x.expected_output=NULL,
    x.explanation='The switch expression selects a branch from the runtime record type and property shape. The final discard branch makes the failure/unsupported case explicit instead of silently returning a default value.',
    x.common_mistakes='- Creating deep inheritance hierarchies for code reuse without a substitutability contract.
- Forgetting that virtual dispatch is based on the runtime object type.
- Ordering broad patterns before specific patterns.
- Assuming a switch expression will automatically cover future derived types.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.code_sha256='736602dced622a9b110e7cd44a77eedcd98b7ed429d15f82034b5ac7ba278893',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='inheritance-polymorphism-and-pattern-matching' AND x.slug='inheritance-polymorphism-and-pattern-matching-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, polymorphism and pattern matching — practical C# lab',
    x.summary='Inheritance, polymorphism and pattern matching in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='50',
    x.prerequisites='Classes, records, interfaces, properties and switch expressions.',
    x.content_markdown='# Practical lab: Inheritance, polymorphism and pattern matching

## Measurable outcome
Use polymorphic contracts and ordered patterns to model a closed set of message variants safely.

## Prerequisites
Classes, records, interfaces, properties and switch expressions.

## Starting code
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

## Guided investigation
1. Define a base abstraction and two sealed derived record types.
2. Write a switch expression using type and property patterns.
3. Add a threshold branch and a fallback failure branch.
4. Test each record variant, empty text and values at the threshold.
5. Add a third derived type and inspect which compiler diagnostics or tests identify missing behavior.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Model order-payment events as a closed hierarchy and build a reducer that handles every event variant. Keep state transition behavior explicit and test all variants.

## Evidence to attach before publication
- Exact code SHA-256: `736602dced622a9b110e7cd44a77eedcd98b7ed429d15f82034b5ac7ba278893`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [C# classes](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes) — Base classes, derived classes and virtual members.
- [Interfaces](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces) — Interface implementation and polymorphic contracts.
- [Pattern matching](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns) — Type, declaration, property, relational, logical and list patterns.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public abstract record Message;
public sealed record TextMessage(string Text) : Message;
public sealed record RetryMessage(int Attempt) : Message;

static string Describe(Message message) => message switch
{
    TextMessage { Text.Length: > 0 } text => $"text:{text.Text.Length}",
    TextMessage => "text:empty",
    RetryMessage { Attempt: >= 3 } => "retry:limit",
    RetryMessage retry when retry.Attempt >= 0 => $"retry:{retry.Attempt}",
    _ => throw new ArgumentOutOfRangeException(nameof(message))
};',
    x.expected_output=NULL,
    x.walkthrough='The switch expression selects a branch from the runtime record type and property shape. The final discard branch makes the failure/unsupported case explicit instead of silently returning a default value.',
    x.project_exercise='Model order-payment events as a closed hierarchy and build a reducer that handles every event variant. Keep state transition behavior explicit and test all variants.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='736602dced622a9b110e7cd44a77eedcd98b7ed429d15f82034b5ac7ba278893'
WHERE l.slug='csharp' AND t.slug='inheritance-polymorphism-and-pattern-matching' AND x.slug='inheritance-polymorphism-and-pattern-matching-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Inheritance, polymorphism and pattern matching — C# interview',
    x.question_text='How does virtual dispatch differ from pattern matching in C#?',
    x.short_answer='Virtual dispatch chooses an overridden instance member according to the runtime type. Pattern matching evaluates a value against explicit patterns at a particular expression or statement and can bind data from the matched shape.',
    x.detailed_answer='Use virtual dispatch when behavior belongs to a stable polymorphic contract implemented by each subtype. Use pattern matching when a caller needs to branch over known data variants or inspect properties. Inheritance should preserve substitutability; a derived type that violates the base contract is a design defect even if the compiler accepts it. Pattern order and fallback behavior are part of correctness, particularly as a hierarchy evolves.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public abstract record Message;
public sealed record TextMessage(string Text) : Message;
public sealed record RetryMessage(int Attempt) : Message;

static string Describe(Message message) => message switch
{
    TextMessage { Text.Length: > 0 } text => $"text:{text.Text.Length}",
    TextMessage => "text:empty",
    RetryMessage { Attempt: >= 3 } => "retry:limit",
    RetryMessage retry when retry.Attempt >= 0 => $"retry:{retry.Attempt}",
    _ => throw new ArgumentOutOfRangeException(nameof(message))
};',
    x.expected_output=NULL,
    x.follow_up_questions='1. What does the Liskov substitution principle require?
2. When is an interface preferable to a base class?
3. Why does pattern order matter?
4. How would you detect a new subtype not handled by a switch?',
    x.interviewer_intent='Assess topic-specific reasoning about Inheritance, polymorphism and pattern matching, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='inheritance-polymorphism-and-pattern-matching' AND x.slug='inheritance-polymorphism-and-pattern-matching-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Base classes, derived classes and virtual members',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='inheritance-polymorphism-and-pattern-matching-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Base classes, derived classes and virtual members',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='inheritance-polymorphism-and-pattern-matching-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='C# classes', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/classes', s.source_section_hint='Base classes, derived classes and virtual members',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='inheritance-polymorphism-and-pattern-matching-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics, collections and LINQ — C# reference',
    x.summary='Generics, collections and LINQ in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Generics, collections and LINQ

## Core contract
Generics let a type or method operate over a type parameter while preserving compile-time type safety. Collection interfaces describe capabilities such as enumeration, indexing or mutation; the concrete collection determines performance and behavior. LINQ composes query operators over sequences. Many `IEnumerable<T>` operators use deferred execution, so source changes and side effects can be observed later when enumeration occurs; materialize deliberately when a stable snapshot is required.

## Worked example
```csharp
var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);
```

The query composes filtering, ordering and projection. `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.

## Boundary and failure analysis
An empty source produces an empty array; `First` and `Single` have different empty/multiple-element failure contracts. Re-enumerating a deferred query can repeat work or side effects. Do not confuse `IQueryable<T>` provider translation with in-memory `IEnumerable<T>` execution.

## Common misconceptions
- Assuming LINQ always executes when the query variable is assigned.
- Using `Single` when uniqueness is not enforced by the data contract.
- Assuming every LINQ query runs in memory or translates to SQL identically.
- Choosing a collection without considering lookup, insertion and ordering requirements.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Generic types and methods](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics) — Generic type parameters, constraints, variance and generic methods.
- [Language Integrated Query (LINQ)](https://learn.microsoft.com/en-us/dotnet/csharp/linq) — Query syntax, method syntax and query execution.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);',
    x.expected_output=NULL,
    x.explanation='The query composes filtering, ordering and projection. `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.',
    x.common_mistakes='- Assuming LINQ always executes when the query variable is assigned.
- Using `Single` when uniqueness is not enforced by the data contract.
- Assuming every LINQ query runs in memory or translates to SQL identically.
- Choosing a collection without considering lookup, insertion and ordering requirements.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics',
    x.code_sha256='eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='generics-collections-and-linq' AND x.slug='generics-collections-and-linq-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics, collections and LINQ — practical C# lab',
    x.summary='Generics, collections and LINQ in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='50',
    x.prerequisites='Arrays, generic types, lambda expressions and IEnumerable<T>.',
    x.content_markdown='# Practical lab: Generics, collections and LINQ

## Measurable outcome
Compose a typed LINQ query and demonstrate exactly when it executes and materializes.

## Prerequisites
Arrays, generic types, lambda expressions and IEnumerable<T>.

## Starting code
```csharp
var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);
```

## Guided investigation
1. Create a source sequence and a LINQ query using Where and Select.
2. Change the source before enumeration and observe deferred execution.
3. Materialize the query and verify that the resulting snapshot does not change.
4. Test empty, single-item and duplicate data for the chosen terminal operator.
5. Compare an in-memory IEnumerable query with a provider-backed IQueryable query at a conceptual level.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a product filtering pipeline that validates input criteria, applies deterministic ordering and returns a bounded page. Add tests for empty data, duplicate sort keys and stable pagination ordering.

## Evidence to attach before publication
- Exact code SHA-256: `eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Generic types and methods](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics) — Generic type parameters, constraints, variance and generic methods.
- [Language Integrated Query (LINQ)](https://learn.microsoft.com/en-us/dotnet/csharp/linq) — Query syntax, method syntax and query execution.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);',
    x.expected_output=NULL,
    x.walkthrough='The query composes filtering, ordering and projection. `ToArray` forces enumeration once and stores the resulting snapshot; without materialization, the query would be evaluated when enumerated.',
    x.project_exercise='Build a product filtering pipeline that validates input criteria, applies deterministic ordering and returns a bounded page. Add tests for empty data, duplicate sort keys and stable pagination ordering.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='eadd68d5eb22a157917821ffa6b44480fd58c19496e7c54e2f137b0c746920e6'
WHERE l.slug='csharp' AND t.slug='generics-collections-and-linq' AND x.slug='generics-collections-and-linq-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Generics, collections and LINQ — C# interview',
    x.question_text='What is deferred execution in LINQ, and why can it create surprising behavior?',
    x.short_answer='Many LINQ operators return a query that runs when enumerated, not when defined. Re-enumeration can repeat source access, observe mutations or repeat side effects; materialize when a stable snapshot or single execution is required.',
    x.detailed_answer='Sequence operators such as `Where` and `Select` commonly build an enumerable pipeline. The pipeline is evaluated as the consumer enumerates it. If the underlying collection changes before enumeration, the result can change; enumerating twice can repeat computation or external effects. `ToArray` or `ToList` materializes the sequence at a defined point. `IQueryable<T>` is different because an expression tree may be translated by a provider, such as a database provider, so SQL translation and server execution must be checked independently.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='var prices = new[] { 12.5m, 0m, 8m, 14m };
var positive = prices
    .Where(price => price > 0m)
    .OrderBy(price => price)
    .Select(price => decimal.Round(price, 2));

var snapshot = positive.ToArray();
Console.WriteLine(snapshot.Length);',
    x.expected_output=NULL,
    x.follow_up_questions='1. What is the difference between IEnumerable<T> and IQueryable<T>?
2. When should you use ToArray or ToList?
3. Why can First and Single fail differently?
4. How can ordering affect paging correctness?',
    x.interviewer_intent='Assess topic-specific reasoning about Generics, collections and LINQ, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='generics-collections-and-linq' AND x.slug='generics-collections-and-linq-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Generic types and methods', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics', s.source_section_hint='Generic type parameters, constraints, variance and generic methods',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='generics-collections-and-linq-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Generic types and methods', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics', s.source_section_hint='Generic type parameters, constraints, variance and generic methods',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='generics-collections-and-linq-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Generic types and methods', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics', s.source_section_hint='Generic type parameters, constraints, variance and generic methods',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='generics-collections-and-linq-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Delegates, events and lambda expressions — C# reference',
    x.summary='Delegates, events and lambda expressions in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Delegates, events and lambda expressions

## Core contract
A delegate is a type-safe reference to one or more compatible methods. A lambda expression can create an anonymous function that converts to a compatible delegate (or expression tree in supported contexts). Events provide a publisher-controlled subscription mechanism built on delegates: consumers can subscribe and unsubscribe, while only the declaring type can raise a field-like event. Subscriptions create references and can keep subscribers alive if they are not removed.

## Worked example
```csharp
public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;
```

The lambda is stored as a compatible event handler, then explicitly removed after use. The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.

## Boundary and failure analysis
An event does not automatically manage subscription lifetime. Long-lived publishers can retain short-lived subscribers; unsubscribe or use a lifecycle-safe subscription pattern. Multicast delegate invocation stops if a handler throws unless the publisher isolates handlers deliberately.

## Common misconceptions
- Forgetting to unsubscribe from a long-lived publisher.
- Assuming an event is a queue or guarantees asynchronous delivery.
- Ignoring exceptions thrown by one subscriber in a multicast invocation list.
- Capturing mutable outer variables in a lambda without understanding the captured variable lifetime.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Delegates (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates) — Delegate types, compatible method signatures and invocation.
- [Introduction to events](https://learn.microsoft.com/en-us/dotnet/csharp/events-overview) — Event publishers, subscribers and event invocation.
- [Lambda expressions and anonymous functions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions) — Expression lambdas, statement lambdas and conversions.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;',
    x.expected_output=NULL,
    x.explanation='The lambda is stored as a compatible event handler, then explicitly removed after use. The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.',
    x.common_mistakes='- Forgetting to unsubscribe from a long-lived publisher.
- Assuming an event is a queue or guarantees asynchronous delivery.
- Ignoring exceptions thrown by one subscriber in a multicast invocation list.
- Capturing mutable outer variables in a lambda without understanding the captured variable lifetime.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates',
    x.code_sha256='6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='delegates-events-and-lambda-expressions' AND x.slug='delegates-events-and-lambda-expressions-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Delegates, events and lambda expressions — practical C# lab',
    x.summary='Delegates, events and lambda expressions in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='50',
    x.prerequisites='Methods, method signatures, lambdas and object lifetime.',
    x.content_markdown='# Practical lab: Delegates, events and lambda expressions

## Measurable outcome
Create a type-safe event subscription and manage its lifecycle explicitly.

## Prerequisites
Methods, method signatures, lambdas and object lifetime.

## Starting code
```csharp
public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;
```

## Guided investigation
1. Declare a delegate-backed event on a publisher class.
2. Subscribe a named method and a lambda handler.
3. Raise the event only from the publisher type.
4. Remove subscriptions when the consumer is disposed or no longer interested.
5. Test repeated subscribe/unsubscribe and a throwing subscriber.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a download-progress publisher and a UI/controller subscriber. Ensure the subscriber detaches on disposal and add a test proving it receives no later notifications.

## Evidence to attach before publication
- Exact code SHA-256: `6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Delegates (C# Programming Guide)](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates) — Delegate types, compatible method signatures and invocation.
- [Introduction to events](https://learn.microsoft.com/en-us/dotnet/csharp/events-overview) — Event publishers, subscribers and event invocation.
- [Lambda expressions and anonymous functions](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions) — Expression lambdas, statement lambdas and conversions.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;',
    x.expected_output=NULL,
    x.walkthrough='The lambda is stored as a compatible event handler, then explicitly removed after use. The publisher invokes the event through its own method, while subscribers cannot invoke the event directly outside the declaring type.',
    x.project_exercise='Implement a download-progress publisher and a UI/controller subscriber. Ensure the subscriber detaches on disposal and add a test proving it receives no later notifications.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='6c40dba4fca3170047fdea31f73928e479a432a9c57474e53fd753afe9077941'
WHERE l.slug='csharp' AND t.slug='delegates-events-and-lambda-expressions' AND x.slug='delegates-events-and-lambda-expressions-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Delegates, events and lambda expressions — C# interview',
    x.question_text='How do delegates, lambdas and events relate in C#?',
    x.short_answer='A delegate defines a type-safe callable signature. A lambda creates an anonymous function that can be converted to a compatible delegate. An event exposes controlled subscription to delegate handlers so a publisher can notify interested subscribers.',
    x.detailed_answer='Delegates represent method references with a known parameter and return signature and can be combined into multicast invocation lists. Lambdas provide concise function bodies and may capture variables from their lexical environment. An event wraps delegate subscription and removal while restricting invocation to the declaring type. Correct event design must consider unsubscription, subscriber exceptions, synchronization and the possibility that a publisher outlives its consumers.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='public sealed class ProgressSource
{
    public event EventHandler<int>? ProgressChanged;
    public void Report(int percent) => ProgressChanged?.Invoke(this, percent);
}

var source = new ProgressSource();
EventHandler<int> handler = (_, percent) => Console.WriteLine(percent);
source.ProgressChanged += handler;
source.Report(50);
source.ProgressChanged -= handler;',
    x.expected_output=NULL,
    x.follow_up_questions='1. How does a delegate differ from an event?
2. What is a closure capture?
3. Why can event subscriptions create memory leaks?
4. What happens when a multicast delegate handler throws?',
    x.interviewer_intent='Assess topic-specific reasoning about Delegates, events and lambda expressions, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='delegates-events-and-lambda-expressions' AND x.slug='delegates-events-and-lambda-expressions-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Delegates (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates', s.source_section_hint='Delegate types, compatible method signatures and invocation',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='delegates-events-and-lambda-expressions-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Delegates (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates', s.source_section_hint='Delegate types, compatible method signatures and invocation',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='delegates-events-and-lambda-expressions-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Delegates (C# Programming Guide)', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates', s.source_section_hint='Delegate types, compatible method signatures and invocation',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='delegates-events-and-lambda-expressions-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, resource disposal and using — C# reference',
    x.summary='Exceptions, resource disposal and using in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Exceptions, resource disposal and using

## Core contract
Exceptions represent exceptional control flow; handlers should recover only when the current layer can take a meaningful action. `finally` runs during normal or exceptional exit from the try construct. `using` translates resource lifetime into a disposal scope and calls `Dispose` when control leaves it, including when an exception is thrown. Garbage collection reclaims managed memory but does not provide timely release of file handles, sockets or other external resources.

## Worked example
```csharp
using var reader = new StringReader("alpha\\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}
```

The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope. `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures. A real file or stream operation should handle only exceptions for which the current layer has a recovery action, and should preserve the original stack when rethrowing with `throw;`.

## Boundary and failure analysis
Disposal is deterministic when control exits the using scope, but it does not make a multi-step operation transactional. Cleanup can itself fail. Catching an exception and returning a default value can conceal a failed operation; catching and using `throw error;` resets stack-trace context compared with `throw;`.

## Common misconceptions
- Relying on finalization or garbage collection to promptly close external resources.
- Catching Exception broadly and hiding failures without a recovery policy.
- Confusing deterministic disposal with transaction atomicity.
- Throwing the caught exception variable instead of using `throw;` when rethrowing the same exception.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Exception-handling statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements) — throw, try-catch, try-finally and exception filters.
- [using statement](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using) — using statement and deterministic IDisposable cleanup.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='using var reader = new StringReader("alpha\\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}',
    x.expected_output=NULL,
    x.explanation='The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope. `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures. A real file or stream operation should handle only exceptions for which the current layer has a recovery action, and should preserve the original stack when rethrowing with `throw;`.',
    x.common_mistakes='- Relying on finalization or garbage collection to promptly close external resources.
- Catching Exception broadly and hiding failures without a recovery policy.
- Confusing deterministic disposal with transaction atomicity.
- Throwing the caught exception variable instead of using `throw;` when rethrowing the same exception.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements',
    x.code_sha256='440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='exceptions-resource-disposal-and-using' AND x.slug='exceptions-resource-disposal-and-using-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, resource disposal and using — practical C# lab',
    x.summary='Exceptions, resource disposal and using in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='INTERMEDIATE',
    x.estimated_minutes='50',
    x.prerequisites='Methods, scopes, interfaces and basic exception types.',
    x.content_markdown='# Practical lab: Exceptions, resource disposal and using

## Measurable outcome
Implement structured cleanup and an exception boundary that preserves useful failure information.

## Prerequisites
Methods, scopes, interfaces and basic exception types.

## Starting code
```csharp
using var reader = new StringReader("alpha\\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}
```

## Guided investigation
1. Identify which objects own external resources and implement IDisposable where appropriate.
2. Wrap resource usage in a using declaration or statement.
3. Introduce an exception path and verify disposal still occurs.
4. Catch only an exception the current layer can handle; preserve inner causes when translating errors.
5. Explain why disposal is separate from transaction rollback.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Write a file-import service that opens a stream, parses rows and reports malformed input. Ensure the stream is disposed on success and failure, and do not silently convert I/O failures into empty data.

## Evidence to attach before publication
- Exact code SHA-256: `440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Exception-handling statements](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements) — throw, try-catch, try-finally and exception filters.
- [using statement](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using) — using statement and deterministic IDisposable cleanup.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='using var reader = new StringReader("alpha\\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}',
    x.expected_output=NULL,
    x.walkthrough='The `using` declaration disposes the reader at the end of its scope, including when an exception exits the containing scope. `StringReader` is an in-memory `TextReader`; it does not simulate file-system I/O failures. A real file or stream operation should handle only exceptions for which the current layer has a recovery action, and should preserve the original stack when rethrowing with `throw;`.',
    x.project_exercise='Write a file-import service that opens a stream, parses rows and reports malformed input. Ensure the stream is disposed on success and failure, and do not silently convert I/O failures into empty data.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='440227f662c6afb75bbf20e188f3438a03681102b11387466b354dbd25a16102'
WHERE l.slug='csharp' AND t.slug='exceptions-resource-disposal-and-using' AND x.slug='exceptions-resource-disposal-and-using-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Exceptions, resource disposal and using — C# interview',
    x.question_text='What guarantees does `using` provide, and what does it not guarantee?',
    x.short_answer='`using` ensures `Dispose` is called when execution leaves the scope, including exceptional exit. It does not make the operation atomic, guarantee that Dispose cannot throw, or replace transaction rollback and error handling.',
    x.detailed_answer='The compiler lowers a using statement/declaration to a try/finally-style disposal pattern for an IDisposable resource (with async disposal available for IAsyncDisposable). This gives deterministic release at the scope boundary. A transaction may still have committed earlier statements or require explicit rollback; a resource''s Dispose can also fail. Catch exceptions at boundaries where the application can recover, translate errors with preserved causes, and avoid logging secrets or swallowing unexpected failures.',
    x.difficulty='INTERMEDIATE',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='using var reader = new StringReader("alpha\\nbeta");
try
{
    string? first = reader.ReadLine();
    Console.WriteLine(first);
}
catch (IOException error)
{
    Console.Error.WriteLine(error.GetType().Name);
    throw;
}',
    x.expected_output=NULL,
    x.follow_up_questions='1. How does using differ from a finalizer?
2. When would await using be appropriate?
3. Does Dispose guarantee transaction rollback?
4. What is the difference between `throw;` and `throw error;`?',
    x.interviewer_intent='Assess topic-specific reasoning about Exceptions, resource disposal and using, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='exceptions-resource-disposal-and-using' AND x.slug='exceptions-resource-disposal-and-using-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Exception-handling statements', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements', s.source_section_hint='throw, try-catch, try-finally and exception filters',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='exceptions-resource-disposal-and-using-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Exception-handling statements', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements', s.source_section_hint='throw, try-catch, try-finally and exception filters',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='exceptions-resource-disposal-and-using-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Exception-handling statements', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/exception-handling-statements', s.source_section_hint='throw, try-catch, try-finally and exception filters',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='exceptions-resource-disposal-and-using-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Tasks, async/await and concurrency — C# reference',
    x.summary='Tasks, async/await and concurrency in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Tasks, async/await and concurrency

## Core contract
An async method is compiled into a state machine that coordinates an operation represented by Task/Task<T> or another awaitable. `await` yields control while an incomplete awaitable progresses; it does not imply that the operation runs on a dedicated thread. I/O-bound work should use asynchronous APIs; CPU-bound work may need explicit scheduling or parallelism. Cancellation is cooperative and only works when the operation observes and propagates the token.

## Worked example
```csharp
static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);
```

The method returns a Task<int> and awaits a cancellable timer. The caller awaits the result and supplies a cancellation token. The delay is asynchronous; no claim is made that it uses a dedicated worker thread.

## Boundary and failure analysis
Cancellation requests do not forcibly terminate arbitrary code. A method must pass the token to cancellable dependencies and check it during long-running work. Blocking calls inside an async method still block the executing thread.

## Common misconceptions
- Using async/await around synchronous blocking I/O and assuming it became non-blocking.
- Using async void outside event handlers, making completion and exception observation difficult.
- Ignoring cancellation or failing to pass tokens to child operations.
- Creating unbounded concurrent tasks and exhausting downstream resources.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Asynchronous programming with async and await](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming) — Task-based asynchronous pattern; asynchronous method flow and await.
- [Task asynchronous programming model](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model) — TAP model, responsiveness, task completion and cancellation concepts.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);',
    x.expected_output=NULL,
    x.explanation='The method returns a Task<int> and awaits a cancellable timer. The caller awaits the result and supplies a cancellation token. The delay is asynchronous; no claim is made that it uses a dedicated worker thread.',
    x.common_mistakes='- Using async/await around synchronous blocking I/O and assuming it became non-blocking.
- Using async void outside event handlers, making completion and exception observation difficult.
- Ignoring cancellation or failing to pass tokens to child operations.
- Creating unbounded concurrent tasks and exhausting downstream resources.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming',
    x.code_sha256='05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='tasks-async-await-and-concurrency' AND x.slug='tasks-async-await-and-concurrency-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Tasks, async/await and concurrency — practical C# lab',
    x.summary='Tasks, async/await and concurrency in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='50',
    x.prerequisites='Methods, exceptions, Task and basic resource lifecycle.',
    x.content_markdown='# Practical lab: Tasks, async/await and concurrency

## Measurable outcome
Write a task-based asynchronous method that returns a typed result and cooperates with cancellation.

## Prerequisites
Methods, exceptions, Task and basic resource lifecycle.

## Starting code
```csharp
static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);
```

## Guided investigation
1. Implement a method returning Task<T> and await a naturally asynchronous operation.
2. Pass a CancellationToken through every supported dependency.
3. Await the method and observe the result and exceptions.
4. Test normal completion, cancellation before start and cancellation during the wait.
5. Compare an I/O-bound example with CPU-bound work and select the correct concurrency tool.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Build a bounded fan-out fetch coordinator with a maximum concurrency limit, per-request cancellation and aggregate error handling. Ensure cancellation is propagated and all started tasks are observed.

## Evidence to attach before publication
- Exact code SHA-256: `05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Asynchronous programming with async and await](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming) — Task-based asynchronous pattern; asynchronous method flow and await.
- [Task asynchronous programming model](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/task-asynchronous-programming-model) — TAP model, responsiveness, task completion and cancellation concepts.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);',
    x.expected_output=NULL,
    x.walkthrough='The method returns a Task<int> and awaits a cancellable timer. The caller awaits the result and supplies a cancellation token. The delay is asynchronous; no claim is made that it uses a dedicated worker thread.',
    x.project_exercise='Build a bounded fan-out fetch coordinator with a maximum concurrency limit, per-request cancellation and aggregate error handling. Ensure cancellation is propagated and all started tasks are observed.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='05c8a67acce5ecef741e26f1e1f87e352daaa96eae2e8290bbe306f24220e1be'
WHERE l.slug='csharp' AND t.slug='tasks-async-await-and-concurrency' AND x.slug='tasks-async-await-and-concurrency-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Tasks, async/await and concurrency — C# interview',
    x.question_text='Does `await` create a new thread, and how should cancellation work?',
    x.short_answer='No. `await` suspends the async method when the awaitable is incomplete and arranges continuation when it completes. Cancellation is cooperative: the token must be observed by the operation or passed to APIs that support it.',
    x.detailed_answer='The task-based asynchronous pattern provides a composable representation of completion, result and failure. The compiler lowers async methods into state machines; awaiting an incomplete task returns control to the caller or synchronization context so other work can proceed. An I/O API can complete without dedicating a thread for the whole wait. CPU-bound work may use Task.Run or parallel APIs when that is appropriate, but blindly wrapping everything is not a substitute for async I/O. CancellationToken communicates a request, not forced termination, and must be passed down and handled at safe points.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static async Task<int> CountAfterDelayAsync(CancellationToken cancellationToken)
{
    await Task.Delay(TimeSpan.FromMilliseconds(10), cancellationToken);
    return 3;
}

using var cancellation = new CancellationTokenSource(TimeSpan.FromSeconds(1));
int count = await CountAfterDelayAsync(cancellation.Token);
Console.WriteLine(count);',
    x.expected_output=NULL,
    x.follow_up_questions='1. What happens when an awaited task faults?
2. Why is async void usually discouraged?
3. When is Task.Run appropriate?
4. How do bounded concurrency and cancellation interact?',
    x.interviewer_intent='Assess topic-specific reasoning about Tasks, async/await and concurrency, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='tasks-async-await-and-concurrency' AND x.slug='tasks-async-await-and-concurrency-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Asynchronous programming with async and await', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming', s.source_section_hint='Task-based asynchronous pattern; asynchronous method flow and await',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='tasks-async-await-and-concurrency-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Asynchronous programming with async and await', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming', s.source_section_hint='Task-based asynchronous pattern; asynchronous method flow and await',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='tasks-async-await-and-concurrency-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Asynchronous programming with async and await', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming', s.source_section_hint='Task-based asynchronous pattern; asynchronous method flow and await',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='tasks-async-await-and-concurrency-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Nullable reference types and type system — C# reference',
    x.summary='Nullable reference types and type system in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Nullable reference types and type system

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
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static string NormalizeName(string? name)
{
    if (string.IsNullOrWhiteSpace(name))
        return "(unknown)";

    return name.Trim();
}

Console.WriteLine(NormalizeName(null));
Console.WriteLine(NormalizeName("  Ada  "));',
    x.expected_output=NULL,
    x.explanation='The guard narrows the maybe-null parameter before Trim is called. The function makes its null policy explicit instead of using the null-forgiving operator to silence analysis.',
    x.common_mistakes='- Assuming nullable reference types create a runtime wrapper type.
- Using `!` to suppress a warning without proving the invariant.
- Treating a non-nullable annotation as runtime validation for untrusted input.
- Ignoring nullable warnings when integrating older or oblivious libraries.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types',
    x.code_sha256='08563e38f0bc101df12df3a93d5046f867a7b31a0891e63db4f2a6c3ec24eb81',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='nullable-reference-types-and-type-system' AND x.slug='nullable-reference-types-and-type-system-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Nullable reference types and type system — practical C# lab',
    x.summary='Nullable reference types and type system in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='ADVANCED',
    x.estimated_minutes='50',
    x.prerequisites='Reference types, method contracts, conditional flow and compiler warnings.',
    x.content_markdown='# Practical lab: Nullable reference types and type system

## Measurable outcome
Express nullability in API contracts and handle untrusted nullable values without suppressing analysis.

## Prerequisites
Reference types, method contracts, conditional flow and compiler warnings.

## Starting code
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

## Guided investigation
1. Enable nullable analysis for the project.
2. Annotate inputs and returns according to their actual contract.
3. Add guards to narrow maybe-null values before use.
4. Build with warnings visible and inspect nullability mismatches at API boundaries.
5. Test null from deserialization or external data separately from compile-time analysis.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Design a user-profile parser that accepts nullable external fields and returns a validated domain object or a structured validation error. Do not use null-forgiving operators in the parsing path.

## Evidence to attach before publication
- Exact code SHA-256: `08563e38f0bc101df12df3a93d5046f867a7b31a0891e63db4f2a6c3ec24eb81`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Nullable reference types](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types) — Nullable annotations, null-state analysis and compiler diagnostics.
- [C# compiler options for language feature rules](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-options/language) — Nullable compiler option and warning context.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static string NormalizeName(string? name)
{
    if (string.IsNullOrWhiteSpace(name))
        return "(unknown)";

    return name.Trim();
}

Console.WriteLine(NormalizeName(null));
Console.WriteLine(NormalizeName("  Ada  "));',
    x.expected_output=NULL,
    x.walkthrough='The guard narrows the maybe-null parameter before Trim is called. The function makes its null policy explicit instead of using the null-forgiving operator to silence analysis.',
    x.project_exercise='Design a user-profile parser that accepts nullable external fields and returns a validated domain object or a structured validation error. Do not use null-forgiving operators in the parsing path.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='08563e38f0bc101df12df3a93d5046f867a7b31a0891e63db4f2a6c3ec24eb81'
WHERE l.slug='csharp' AND t.slug='nullable-reference-types-and-type-system' AND x.slug='nullable-reference-types-and-type-system-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Nullable reference types and type system — C# interview',
    x.question_text='Do C# nullable reference types prevent NullReferenceException at runtime?',
    x.short_answer='No. Nullable reference types are compile-time annotations and flow analysis. They help the compiler warn about possible null use, but runtime input, reflection, legacy APIs and suppressed warnings can still supply null.',
    x.detailed_answer='Nullable reference annotations express developer intent and allow Roslyn to track whether a variable is maybe-null or not-null at a point in the program. The compiler emits warnings when code violates the declared contract. These annotations do not change the runtime representation of reference types and do not validate data arriving from a network, database or deserializer. Runtime validation remains necessary at trust boundaries; the null-forgiving operator should only be used when a stronger invariant is established elsewhere.',
    x.difficulty='ADVANCED',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='static string NormalizeName(string? name)
{
    if (string.IsNullOrWhiteSpace(name))
        return "(unknown)";

    return name.Trim();
}

Console.WriteLine(NormalizeName(null));
Console.WriteLine(NormalizeName("  Ada  "));',
    x.expected_output=NULL,
    x.follow_up_questions='1. How does flow analysis learn that a value is not null?
2. What does the null-forgiving operator change?
3. How do nullable annotations interact with older assemblies?
4. Where should runtime validation occur?',
    x.interviewer_intent='Assess topic-specific reasoning about Nullable reference types and type system, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='nullable-reference-types-and-type-system' AND x.slug='nullable-reference-types-and-type-system-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Nullable reference types', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types', s.source_section_hint='Nullable annotations, null-state analysis and compiler diagnostics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='nullable-reference-types-and-type-system-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Nullable reference types', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types', s.source_section_hint='Nullable annotations, null-state analysis and compiler diagnostics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='nullable-reference-types-and-type-system-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Nullable reference types', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types', s.source_section_hint='Nullable annotations, null-state analysis and compiler diagnostics',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='nullable-reference-types-and-type-system-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection, spans and memory — C# reference',
    x.summary='Garbage collection, spans and memory in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Garbage collection, spans and memory

## Core contract
The .NET garbage collector reclaims managed objects that are no longer reachable from roots; collection timing is runtime-controlled and should not be used as a resource-release schedule. `Span<T>` and `ReadOnlySpan<T>` represent contiguous memory regions without copying the underlying data, and span types have ref-safety restrictions so a view cannot outlive the memory it references. `Memory<T>` can represent memory across asynchronous boundaries where a span cannot be stored in a normal heap object.

## Worked example
```csharp
Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);
```

The span provides a bounded view over stack-allocated integers. Updating an element changes the underlying storage; no new array is created by the span assignment itself.

## Boundary and failure analysis
A Span<T> is a ref struct and cannot be boxed or stored in ordinary heap fields or across async suspension points. A span''s validity depends on the lifetime of the referenced storage. `stackalloc` size must be bounded to avoid exhausting the stack.

## Common misconceptions
- Assuming the garbage collector promptly releases file handles or native resources.
- Returning or storing a span whose underlying storage lifetime has ended.
- Allocating an unbounded or very large buffer with stackalloc.
- Assuming Span<T> always improves performance without measurement.

## Verification checklist
- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Add tests for the ordinary case, the boundary described above and at least one invalid/failure path.
- Capture exact source bytes, SHA-256, command, SDK/runtime versions, stdout, stderr and exit code.
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
- Have an independent reviewer confirm that the example demonstrates this exact topic and that all claims match the cited documentation.

## Source sections checked
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Managed heap, roots, generations, collection triggers and unmanaged resources.
- [Memory-related and span types](https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans) — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views.

Source edition: C# 14 / .NET 10; pin SDK, target framework and LangVersion independently. Sources accessed: 2026-11-15. Source-location research is complete for this topic, but independent editorial approval is pending.

---
Status: DRAFT
Language: C#  
Code SHA-256: `340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0`  
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);',
    x.expected_output=NULL,
    x.explanation='The span provides a bounded view over stack-allocated integers. Updating an element changes the underlying storage; no new array is created by the span assignment itself.',
    x.common_mistakes='- Assuming the garbage collector promptly releases file handles or native resources.
- Returning or storing a span whose underlying storage lifetime has ended.
- Allocating an unbounded or very large buffer with stackalloc.
- Assuming Span<T> always improves performance without measurement.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals',
    x.code_sha256='340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='garbage-collection-spans-and-memory' AND x.slug='garbage-collection-spans-and-memory-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection, spans and memory — practical C# lab',
    x.summary='Garbage collection, spans and memory in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='EXPERT',
    x.estimated_minutes='50',
    x.prerequisites='Arrays, value/reference types, method scope and basic runtime memory concepts.',
    x.content_markdown='# Practical lab: Garbage collection, spans and memory

## Measurable outcome
Use a bounded memory view safely and explain its lifetime and allocation trade-offs.

## Prerequisites
Arrays, value/reference types, method scope and basic runtime memory concepts.

## Starting code
```csharp
Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);
```

## Guided investigation
1. Create a small stack-allocated span inside a method.
2. Slice the span and verify that the slice refers to the same underlying region.
3. Attempt to design an API that returns or stores the view and identify ref-safety restrictions.
4. Compare the span approach with an allocated array using a benchmark only after correctness tests pass.
5. Explain why unmanaged resources still require explicit disposal.

## Test matrix
| Case | Suggested input/state | Required evidence |
|---|---|---|
| Normal | A valid representative input | Actual output, exit code and assertion result |
| Boundary | A value at or immediately around the boundary in this topic | Result and explanation of the rule |
| Failure | Invalid input, cancellation, missing resource or unsupported deployment condition as relevant | Failure mode, cleanup and preserved error context |

## Extension exercise
Implement a bounded parser over ReadOnlySpan<char> that returns a parsed value or failure without allocating intermediate substrings. Test empty input, maximum accepted length and malformed delimiters.

## Evidence to attach before publication
- Exact code SHA-256: `340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0`
- Pinned .NET SDK, compiler language version, target framework and runtime
- Trusted-runner identity and execution record
- Independent editorial approval with source-section confirmation

## Source sections checked
- [Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) — Managed heap, roots, generations, collection triggers and unmanaged resources.
- [Memory-related and span types](https://learn.microsoft.com/en-us/dotnet/standard/memory-and-spans) — Span<T>, ReadOnlySpan<T>, Memory<T> and non-copying memory views.

---
Status: DRAFT
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);',
    x.expected_output=NULL,
    x.walkthrough='The span provides a bounded view over stack-allocated integers. Updating an element changes the underlying storage; no new array is created by the span assignment itself.',
    x.project_exercise='Implement a bounded parser over ReadOnlySpan<char> that returns a parsed value or failure without allocating intermediate substrings. Test empty input, maximum accepted length and malformed delimiters.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='340ea6edf6d356d6e50e0e431d160cb6f97775534a0787b201ac10a5449408a0'
WHERE l.slug='csharp' AND t.slug='garbage-collection-spans-and-memory' AND x.slug='garbage-collection-spans-and-memory-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Garbage collection, spans and memory — C# interview',
    x.question_text='How do garbage collection and Span<T> solve different memory-management problems?',
    x.short_answer='The GC automatically reclaims unreachable managed objects. Span<T> is a non-owning view over contiguous memory with lifetime restrictions; it can avoid copies but does not own or extend the underlying memory lifetime.',
    x.detailed_answer='Garbage collection traces managed references from roots and reclaims unreachable heap objects at runtime-controlled times. It does not replace Dispose for operating-system or native resources. Span<T> describes a range of contiguous memory and enables safe slicing and indexing without copying the buffer. Its ref-struct restrictions prevent many lifetime escapes, but the caller must still ensure the underlying storage remains valid. Memory<T> is a different abstraction that can be stored and used across asynchronous boundaries. Performance benefits must be measured on the actual workload.',
    x.difficulty='EXPERT',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='Span<int> values = stackalloc int[] { 2, 4, 6 };
values[1] = 10;
int total = 0;
foreach (int value in values)
    total += value;
Console.WriteLine(total);',
    x.expected_output=NULL,
    x.follow_up_questions='1. What are GC roots and generations?
2. Why is finalization not a substitute for Dispose?
3. Why can''t Span<T> be stored in a normal class field?
4. When is Memory<T> more appropriate than Span<T>?',
    x.interviewer_intent='Assess topic-specific reasoning about Garbage collection, spans and memory, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='garbage-collection-spans-and-memory' AND x.slug='garbage-collection-spans-and-memory-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Fundamentals of garbage collection', s.source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals', s.source_section_hint='Managed heap, roots, generations, collection triggers and unmanaged resources',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='garbage-collection-spans-and-memory-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Fundamentals of garbage collection', s.source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals', s.source_section_hint='Managed heap, roots, generations, collection triggers and unmanaged resources',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='garbage-collection-spans-and-memory-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Fundamentals of garbage collection', s.source_url='https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals', s.source_section_hint='Managed heap, roots, generations, collection triggers and unmanaged resources',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='garbage-collection-spans-and-memory-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, attributes and performance — C# reference',
    x.summary='Reflection, attributes and performance in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.content_markdown='# Reflection, attributes and performance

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
- Execute through Codivara''s trusted runner before publication; local tooling alone is not trusted-runner evidence.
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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='[AttributeUsage(AttributeTargets.Class, Inherited = false)]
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
Console.WriteLine(export.Key);',
    x.expected_output=NULL,
    x.explanation='The custom attribute stores declarative metadata on a type; reflection reads the attribute instance at runtime. The example assumes a console project with the standard LINQ namespace available through implicit usings or an explicit `using System.Linq;`.',
    x.common_mistakes='- Using reflection for behavior that can be expressed with ordinary interfaces or generic constraints.
- Assuming all metadata and members survive trimming or AOT publication.
- Using reflection lookup without handling missing or ambiguous results.
- Optimizing based on intuition instead of a representative benchmark.',
    x.best_practices='- Pin the .NET SDK, target framework, C# language version and runtime separately.
- Test normal, boundary and invalid/failure cases with assertions.
- Record source hash and trusted-runner execution evidence before publication.
- Preserve errors and never infer output or performance without an execution record.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes',
    x.code_sha256='363a2a14c750afd6a9cbff1117e0156ed60967bf82dce49db8baec09cf128b57',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='reflection-attributes-and-performance' AND x.slug='reflection-attributes-and-performance-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, attributes and performance — practical C# lab',
    x.summary='Reflection, attributes and performance in C#: topic-specific explanation, practical boundary analysis, test strategy and a reproducible example.',
    x.difficulty='EXPERT',
    x.estimated_minutes='50',
    x.prerequisites='Classes, attributes, generic collections and basic runtime deployment concepts.',
    x.content_markdown='# Practical lab: Reflection, attributes and performance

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
',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='[AttributeUsage(AttributeTargets.Class, Inherited = false)]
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
Console.WriteLine(export.Key);',
    x.expected_output=NULL,
    x.walkthrough='The custom attribute stores declarative metadata on a type; reflection reads the attribute instance at runtime. The example assumes a console project with the standard LINQ namespace available through implicit usings or an explicit `using System.Linq;`.',
    x.project_exercise='Create a plugin-discovery prototype based on attributes, then add explicit validation for missing/duplicate plugin keys and document what changes under trimmed publishing. Keep the prototype draft-only until tested in the actual publish mode.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes',
    x.review_status='DRAFT',
    x.code_verification_status='PENDING',
    x.status='DRAFT',
    x.code_sha256='363a2a14c750afd6a9cbff1117e0156ed60967bf82dce49db8baec09cf128b57'
WHERE l.slug='csharp' AND t.slug='reflection-attributes-and-performance' AND x.slug='reflection-attributes-and-performance-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Reflection, attributes and performance — C# interview',
    x.question_text='What trade-offs does reflection introduce in a production .NET application?',
    x.short_answer='Reflection enables metadata inspection and dynamic member access, but moves some errors to runtime, can add overhead and may conflict with trimming/AOT unless required metadata is preserved. Attributes provide declarative metadata; they do not themselves execute behavior.',
    x.detailed_answer='Attributes store metadata on program elements, and reflection APIs such as Type and MemberInfo retrieve that information at runtime. This is useful for serializers, plugin discovery and frameworks, but dynamic access can be harder for compilers and linkers to analyze. A trimmed or AOT application may need explicit preservation annotations or generated alternatives. Performance should be measured with representative inputs, warm-up and the actual runtime/publish configuration; do not claim reflection is always slow or that caching always solves the problem without evidence.',
    x.difficulty='EXPERT',
    x.experience_level='FRESHER',
    x.code_language='C#',
    x.language_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently',
    x.code_example='[AttributeUsage(AttributeTargets.Class, Inherited = false)]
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
Console.WriteLine(export.Key);',
    x.expected_output=NULL,
    x.follow_up_questions='1. How do AttributeUsage settings affect inheritance and multiplicity?
2. Why can trimming affect reflection-based discovery?
3. When is source generation preferable to reflection?
4. What makes a microbenchmark representative?',
    x.interviewer_intent='Assess topic-specific reasoning about Reflection, attributes and performance, its boundary cases and evidence-based verification.',
    x.official_source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes',
    x.review_status='DRAFT',
    x.code_verification_status='NOT_APPLICABLE',
    x.status='DRAFT'
WHERE l.slug='csharp' AND t.slug='reflection-attributes-and-performance' AND x.slug='reflection-attributes-and-performance-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Attributes and reflection', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes', s.source_section_hint='Custom attributes, metadata and reflection APIs',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='reflection-attributes-and-performance-reference')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Attributes and reflection', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes', s.source_section_hint='Custom attributes, metadata and reflection APIs',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='reflection-attributes-and-performance-practical-lab')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';

UPDATE learning_content_sources s
SET s.source_title='Attributes and reflection', s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/reflection-and-attributes', s.source_section_hint='Custom attributes, metadata and reflection APIs',
    s.source_version='C# 14 / .NET 10; pin SDK, target framework and LangVersion independently', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='csharp') AND slug='reflection-attributes-and-performance-interview')
  AND s.source_url='https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/';
