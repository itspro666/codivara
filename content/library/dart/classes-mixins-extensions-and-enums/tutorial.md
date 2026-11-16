# Practical lab — Classes, mixins, extensions and enums (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of classes, mixins, extensions and enums, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
enum JobState { queued, running, complete }

mixin HasTraceId {
  String get traceId => 'trace-42';
}

class Job with HasTraceId {
  final String id;
  Job(this.id);
}

extension JobStateLabel on JobState {
  String get label => name.toUpperCase();
}

void main() {
  final job = Job('job-7');
  print('${job.id}:${job.traceId}');
  print(JobState.complete.label);
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Model a job lifecycle with a `Job` class, a `JobState` enum and a mixin that contributes an audit identifier. Add a transition method that permits queued → running → complete but rejects complete → running. Keep state private and expose a read-only getter. Add an extension getter for a display label; do not use the extension to hide a domain mutation.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Test construction, every permitted transition, every forbidden transition, equality/identity assumptions, enum exhaustiveness and extension output. Add a second class using the mixin to show composition is independent of a shared superclass. Test that callers cannot mutate internal state through an exposed mutable collection.

| Category | Probe | Evidence to capture |
|---|---|---|
| Normal | Representative valid input | Exact input, output and exit code |
| Boundary | Empty, minimum, maximum, duplicate or lifecycle boundary as relevant | Exact case and observed result |
| Invalid | Malformed value or forbidden operation | Error/diagnostic and cleanup result |
| Reproducibility | Clean checkout with pinned SDK and dependencies | Version, command, lockfile and hashes |

## Extension challenge
Add a second implementation that changes one design choice (for example eager versus lazy processing, inheritance versus composition, or a Future versus Stream API). Compare semantics and trade-offs. Do not claim a performance improvement without a repeatable profile.

## Safety and cleanup
Use bounded inputs and a temporary project. Remove only files created by this exercise after evidence capture. Do not disable analyzer, runtime or operating-system protections to make an example pass.

## Sources
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.



## Topic-specific source basis (review pending)
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
