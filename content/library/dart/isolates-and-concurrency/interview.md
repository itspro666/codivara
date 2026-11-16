# Isolates and concurrency — Dart interview guide

## Core question
Why does Dart use isolates instead of shared-memory threads, and what problems remain?

## Interview-ready answer
Each isolate owns its memory and processes events on its own event loop; messages are the communication boundary. This removes ordinary shared-memory data races between isolates, but it does not eliminate logical race conditions such as stale responses, duplicated work, ordering mistakes or incorrect lifecycle management. Async/await is useful for non-blocking waits; isolates are for independent execution, especially CPU-heavy work on supported native targets. Web concurrency needs a separate design.

## Detailed discussion
Dart asynchronous APIs and isolates solve different problems. A single isolate runs Dart code on one event loop; asynchronous I/O can yield while waiting, allowing other events to be processed. An isolate has its own memory and event loop, so isolates communicate through messages rather than shared mutable state. This avoids shared-memory data races between isolates, but application-level ordering, duplicate messages, stale results and lifecycle races can still occur. `Isolate.run` is useful for a one-off computation on supported native platforms; `Isolate.spawn` is appropriate for a longer-lived worker that exchanges multiple messages. Dart web has different concurrency capabilities and does not support the native isolate model.

A strong candidate should connect the language feature to API design, correctness, maintainability and observable behavior. They should distinguish what the language guarantees from what depends on a library, runtime, target or framework.

## Code scenario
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

Ask the candidate to explain the code, identify assumptions and propose at least one invalid-input or boundary test. Ask them to describe which claims would require a compiler run or target-specific integration test.

## Follow-up questions
1. What problem does the central construct solve, and what alternative would you consider?
2. Which invariants should the public API guarantee?
3. What happens for an empty, invalid or boundary input?
4. Which failures should be handled locally and which should propagate?
5. What tests would detect a regression in this example?
6. Which behavior is guaranteed by Dart and which depends on the selected SDK, package or target?
7. How would you make the example reproducible in CI?

## Evaluation rubric
| Dimension | Strong evidence | Weak evidence |
|---|---|---|
| Language understanding | Explains the relevant contract accurately | Repeats syntax without semantics |
| API design | Identifies invariants and clear boundaries | Exposes accidental implementation details |
| Failure handling | Defines invalid and exceptional paths | Ignores errors or swallows them |
| Testing | Covers normal, boundary and negative cases | Tests only the happy path |
| Reproducibility | Pins SDK, dependencies and target | Claims universal behavior from one run |

## Interviewer intent
Each isolate owns its memory and processes events on its own event loop; messages are the communication boundary. This removes ordinary shared-memory data races between isolates, but it does not eliminate logical race conditions such as stale responses, duplicated work, ordering mistakes or incorrect lifecycle management. Async/await is useful for non-blocking waits; isolates are for independent execution, especially CPU-heavy work on supported native targets. Web concurrency needs a separate design.

Do not attribute this original practice prompt to a named employer or claim it was asked in a real interview.

## Source basis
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
