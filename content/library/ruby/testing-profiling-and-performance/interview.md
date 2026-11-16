# Ruby testing, profiling and performance — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Tests verify observable behavior at a boundary. Unit tests isolate logic; integration tests exercise real dependencies; system tests cover user workflows. Performance work starts with representative measurements and profiles. Record runtime, warm-up, workload mix and tail latency rather than relying on one timing.

## Example to explain
```ruby
require "minitest/autorun"
class PriceTest < Minitest::Test
  def shipping_cents(subtotal)
    raise ArgumentError, "negative" if subtotal.negative?
    subtotal >= 5_000 ? 0 : 499
  end
  def test_threshold
    assert_equal 499, shipping_cents(4_999)
    assert_equal 0, shipping_cents(5_000)
  end
  def test_negative
    assert_raises(ArgumentError) { shipping_cents(-1) }
  end
end
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What belongs in a unit test versus integration test?
**Strong answer:** Distinguish isolated unit tests from integration tests across real collaborators and boundaries; identify which contract each test proves and what should be stubbed.
### 2. How do you make a benchmark reproducible?
**Strong answer:** Describe warm-up, representative data, repeated measurements, environment/runtime version, variance and profiling before optimization; avoid relying on a single timing.
### 3. Why rerun regression tests after optimization?
**Strong answer:** Explain how an optimization can change edge behavior or concurrency; retain a baseline, run correctness/regression tests and compare measured results under equivalent conditions.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Tests that assert private implementation details are brittle.
- A tiny synthetic loop is not representative production evidence.
- One timing sample is not a reliable performance conclusion.

## Model explanation
Tests should validate observable contracts. Benchmarks need representative input, environment and repeated measurements; profiling identifies costs. Performance changes must preserve correctness.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


## Learning model and scope
Tests verify observable behavior at a boundary. Unit tests isolate logic; integration tests exercise real dependencies; system tests cover user workflows. Performance work starts with representative measurements and profiles. Record runtime, warm-up, workload mix and tail latency rather than relying on one timing.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
require "minitest/autorun"
class PriceTest < Minitest::Test
  def shipping_cents(subtotal)
    raise ArgumentError, "negative" if subtotal.negative?
    subtotal >= 5_000 ? 0 : 499
  end
  def test_threshold
    assert_equal 499, shipping_cents(4_999)
    assert_equal 0, shipping_cents(5_000)
  end
  def test_negative
    assert_raises(ArgumentError) { shipping_cents(-1) }
  end
end
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Run the test in a clean process and assert success and failure paths.
- Benchmark representative input repeatedly and compare medians.
- Profile before optimizing, then rerun correctness tests and the same benchmark.

## Common failure modes
- Tests that assert private implementation details are brittle.
- A tiny synthetic loop is not representative production evidence.
- One timing sample is not a reliable performance conclusion.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — GC](https://docs.ruby-lang.org/en/3.3/GC.html) — Garbage collector diagnostics and tuning interfaces..

## Source research

## Official source research
- [Minitest](https://docs.ruby-lang.org/en/3.3/standard_library_rdoc.html) — Official documentation.
- [Benchmark](https://docs.ruby-lang.org/en/3.3/Benchmark.html) — Official documentation.
- [Ruby profiler](https://docs.ruby-lang.org/en/3.3/GC/Profiler.html) — Official documentation.

These official pages are topic-level source candidates. Their presence does not establish that every claim has been independently checked against the exact section or version. Claim-level verification, licensing and editorial approval remain pending.

---
Status: DRAFT
Language: Ruby
Compatibility target: Ruby 3.3-compatible syntax and standard-library APIs; newer version features must be explicitly version-labelled
Local runtime: Ruby 3.3.8 CLI
Source review: TOPIC_SPECIFIC_OFFICIAL_SOURCE_LOCATIONS_MAPPED; CLAIM_LEVEL_REVIEW_PENDING
Claim-to-source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Editorial review: PENDING_INDEPENDENT_REVIEW
Licensing review: PENDING
Publication: NOT_PUBLISHED



## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [Ruby 3.3 — Documentation index](https://docs.ruby-lang.org/en/3.3/) — Official Ruby documentation index links Testing Ruby and standard-library documentation..
