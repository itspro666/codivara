# Practical lab — Isolates and concurrency (Dart)

## Learning outcome
Implement a small component that demonstrates the central contract of isolates and concurrency, then test normal, boundary and failure behavior. Explain the design decisions rather than merely copying syntax.

## Prerequisites and environment
- Basic Dart syntax, functions and command-line use.
- A disposable project with an exact Dart SDK and language version recorded.
- No production data, credentials or external service dependency.

## Starter program
```dart
import 'dart:isolate';

Future<int> sumLargeRange(int limit) {
  return Isolate.run(() {
    var total = 0;
    for (var i = 1; i <= limit; i++) {
      total += i;
    }
    return total;
  });
}

Future<void> main() async {
  final total = await sumLargeRange(1000);
  print(total);
}

```

The code is a proposed learning fixture. It has not been compiled or executed in this authoring environment because the Dart SDK is unavailable. Treat any output you derive manually as expected behavior, not observed test evidence.

## Guided implementation
1. Read the source pages listed at the end and record the exact headings relevant to the APIs used.
2. Run `dart --version` and record the SDK, OS/architecture and target.
3. Place reusable logic in `lib/` and keep the executable driver in `bin/` where appropriate.
4. Extend the starter with the following task: Move a deterministic CPU-bound calculation into `Isolate.run` on a supported native SDK. Keep the input and return value simple and transferable. Compare it with the same calculation on the main isolate using a repeatable workload, while avoiding claims from a single timing. Then sketch a long-lived worker protocol using request IDs and explicit shutdown messages.
5. Add explicit input validation and define the failure channel.
6. Keep a minimal passing example separate from negative examples that are expected not to compile.
7. Run `dart format`, `dart analyze` and the relevant test command; preserve exact output and exit codes.

## Test matrix
Verify result equivalence, error propagation, worker completion, shutdown and behavior when a result arrives after the caller has abandoned the request. Test the supported platform matrix separately. Include a web-target test that documents the intended alternative rather than assuming native isolates exist there.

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
- [Dart — Concurrency](https://dart.dev/language/concurrency) — Event loop, asynchronous APIs, isolates and web limitations.
- [Dart — Isolates](https://dart.dev/language/isolates) — Spawning isolates and message passing.
- [Dart API — Isolate](https://api.dart.dev/dart-isolate/Isolate-class.html) — Isolate lifecycle and control API.



## Topic-specific source basis (review pending)
- [Dart — Concurrency](https://dart.dev/language/concurrency) — Event loop, asynchronous APIs, isolates and web limitations.
- [Dart — Isolates](https://dart.dev/language/isolates) — Spawning isolates and message passing.
- [Dart API — Isolate](https://api.dart.dev/dart-isolate/Isolate-class.html) — Isolate lifecycle and control API.

These sources are official topic locations selected for claim-level review. Their existence or prior mapping is not independent approval. A reviewer must check each normative claim against the exact SDK/language version and record the supporting section and review outcome.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
