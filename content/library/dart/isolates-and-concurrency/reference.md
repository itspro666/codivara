# Isolates and concurrency — Dart reference

## Scope and learning outcomes
Dart asynchronous APIs and isolates solve different problems. A single isolate runs Dart code on one event loop; asynchronous I/O can yield while waiting, allowing other events to be processed. An isolate has its own memory and event loop, so isolates communicate through messages rather than shared mutable state. This avoids shared-memory data races between isolates, but application-level ordering, duplicate messages, stale results and lifecycle races can still occur. `Isolate.run` is useful for a one-off computation on supported native platforms; `Isolate.spawn` is appropriate for a longer-lived worker that exchanges multiple messages. Dart web has different concurrency capabilities and does not support the native isolate model.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Dart asynchronous APIs and isolates solve different problems. A single isolate runs Dart code on one event loop; asynchronous I/O can yield while waiting, allowing other events to be processed. An isolate has its own memory and event loop, so isolates communicate through messages rather than shared mutable state. This avoids shared-memory data races between isolates, but application-level ordering, duplicate messages, stale results and lifecycle races can still occur. `Isolate.run` is useful for a one-off computation on supported native platforms; `Isolate.spawn` is appropriate for a longer-lived worker that exchanges multiple messages. Dart web has different concurrency capabilities and does not support the native isolate model.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Move a deterministic CPU-bound calculation into `Isolate.run` on a supported native SDK. Keep the input and return value simple and transferable. Compare it with the same calculation on the main isolate using a repeatable workload, while avoiding claims from a single timing. Then sketch a long-lived worker protocol using request IDs and explicit shutdown messages.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Verify result equivalence, error propagation, worker completion, shutdown and behavior when a result arrives after the caller has abandoned the request. Test the supported platform matrix separately. Include a web-target test that documents the intended alternative rather than assuming native isolates exist there.

Also consider resource limits, invalid external data, cleanup and compatibility when those concerns apply to the API. A successful happy-path run does not prove failure handling or portability.

## Review checklist
1. Does the implementation express the intended type and state contract?
2. Are invalid and boundary cases defined rather than left implicit?
3. Are errors propagated through a deliberate channel?
4. Are resource ownership and cleanup explicit where relevant?
5. Are SDK, language version, dependencies and target recorded?
6. Does each explanatory claim have a supporting official source section?
7. Are expected results labelled as expected until actually executed?

## Source basis
- [Dart — Concurrency](https://dart.dev/language/concurrency) — Event loop, asynchronous APIs, isolates and web limitations.
- [Dart — Isolates](https://dart.dev/language/isolates) — Spawning isolates and message passing.
- [Dart API — Isolate](https://api.dart.dev/dart-isolate/Isolate-class.html) — Isolate lifecycle and control API.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Concurrency](https://dart.dev/language/concurrency) — Event loop, asynchronous APIs, isolates and web limitations.
- [Dart — Isolates](https://dart.dev/language/isolates) — Spawning isolates and message passing.
- [Dart API — Isolate](https://api.dart.dev/dart-isolate/Isolate-class.html) — Isolate lifecycle and control API.

The V75 author-side review has mapped the central factual claims in all 180 reference topics to topic-specific source sections. Exact page-body evidence is tracked per URL in the V75 review register; independent editorial review and final version/edition approval remain pending.

---
Status: DRAFT
Language: Dart
Version baseline: Dart 3.x curriculum; exact stable SDK patch, language version and compilation target must be pinned before release
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Code verification: NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
