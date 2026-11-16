# Classes, mixins, extensions and enums — Dart reference

## Scope and learning outcomes
Dart classes define object shape and behavior; constructors establish invariants, while fields and methods expose the intended API. Inheritance models an “is-a” relationship, whereas mixins compose reusable behavior across otherwise unrelated class hierarchies. Extensions add statically resolved members to existing types without changing the original type. Enums model a closed set of alternatives and can carry fields and methods in enhanced declarations.

By the end of this topic, a learner should be able to explain the language contract, choose the appropriate construct for a real API, implement a focused example, and identify invalid or boundary behavior. The examples are teaching fixtures, not proof of cross-platform behavior.

## Core model
Dart classes define object shape and behavior; constructors establish invariants, while fields and methods expose the intended API. Inheritance models an “is-a” relationship, whereas mixins compose reusable behavior across otherwise unrelated class hierarchies. Extensions add statically resolved members to existing types without changing the original type. Enums model a closed set of alternatives and can carry fields and methods in enhanced declarations.

## Worked example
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

Read the example line by line. Identify each public contract, the types involved, the side effects, and the point at which an error can occur. Do not infer a broader guarantee than the snippet demonstrates.

## Engineering guidance
Model a job lifecycle with a `Job` class, a `JobState` enum and a mixin that contributes an audit identifier. Add a transition method that permits queued → running → complete but rejects complete → running. Keep state private and expose a read-only getter. Add an extension getter for a display label; do not use the extension to hide a domain mutation.

Prefer explicit types on public boundaries when they make the contract clearer. Keep implementation details private unless consumers need them. Separate language guarantees from package, runtime, operating-system and framework behavior. Pin the SDK and target before treating a result as reproducible.

## Failure modes and boundaries
Test construction, every permitted transition, every forbidden transition, equality/identity assumptions, enum exhaustiveness and extension output. Add a second class using the mixin to show composition is independent of a shared superclass. Test that callers cannot mutate internal state through an exposed mutable collection.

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
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.



## Topic-specific source basis (V75 claim-to-source review completed; independent editorial review pending)
- [Dart — Classes](https://dart.dev/language/classes) — Class declarations, constructors, inheritance and interfaces.
- [Dart — Mixins](https://dart.dev/language/mixins) — Reusable member implementations and mixin constraints.
- [Dart — Extensions](https://dart.dev/language/extension-methods) — Extension methods and static resolution.
- [Dart — Enums](https://dart.dev/language/enums) — Fixed sets of values and enhanced enums.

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
