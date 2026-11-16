# Interop, performance and testing — Dart reference

## Scope and learning outcomes
Interop crosses a language/runtime boundary and must make ownership, representation, lifetime and error behavior explicit. Dart FFI is for calling native C APIs on supported native targets; it is not a general-purpose mechanism for every platform, and pointer/resource lifetime must follow the native API contract. Performance work should begin with a reproducible measurement and a profile, not an intuition-driven rewrite. Unit tests isolate behavior; integration tests exercise collaborating components and platform boundaries. DevTools can help inspect runtime behavior and performance, but profiling data is meaningful only with a defined workload, target and build mode.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Interop crosses a language/runtime boundary and must make ownership, representation, lifetime and error behavior explicit. Dart FFI is for calling native C APIs on supported native targets; it is not a general-purpose mechanism for every platform, and pointer/resource lifetime must follow the native API contract. Performance work should begin with a reproducible measurement and a profile, not an intuition-driven rewrite. Unit tests isolate behavior; integration tests exercise collaborating components and platform boundaries. DevTools can help inspect runtime behavior and performance, but profiling data is meaningful only with a defined workload, target and build mode.

## Worked example
```dart
int percentileIndex(int sampleCount, double percentile) {
  if (sampleCount <= 0 || percentile < 0 || percentile > 1) {
    throw ArgumentError('sampleCount must be positive and percentile in [0, 1]');
  }
  return ((sampleCount - 1) * percentile).round();
}

void main() {
  print(percentileIndex(5, 0.5));
}
```

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Add the `test` package as a development dependency and write unit tests for a pure function. Then add an integration test for the component that consumes it. If the project uses FFI, create a separate native integration fixture and document the target, native library version, ABI, allocation/free ownership and supported platform matrix. Capture a baseline profile before optimizing.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Run formatter, analyzer, unit tests and integration tests separately and record each command. Test invalid inputs and native error/ownership paths. For performance, pin device/OS, SDK, build mode, workload, warm-up, repetitions and measurement method; compare distributions rather than one timing. Confirm native resources are released on success and failure. A local test is not a substitute for a supported-target CI run.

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
- [Dart — C interop](https://dart.dev/interop/c-interop) — Foreign-function interface and native interop boundaries.
- [Dart — Testing](https://dart.dev/tools/testing) — Unit and integration test workflows.
- [Dart — DevTools](https://dart.dev/tools/dart-devtools) — Profiling, diagnostics and performance investigation.
- [Dart — Performance](https://dart.dev/tools/dart-devtools/performance) — Runtime performance profiling.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — C interop](https://dart.dev/interop/c-interop) — Foreign-function interface and native interop boundaries.
- [Dart — Testing](https://dart.dev/tools/testing) — Unit and integration test workflows.
- [Dart — DevTools](https://dart.dev/tools/dart-devtools) — Profiling, diagnostics and performance investigation.
- [Dart — Performance](https://dart.dev/tools/dart-devtools/performance) — Runtime performance profiling.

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
