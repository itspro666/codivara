# Ruby testing, profiling and performance — Ruby reference

## Learning objective
Tests verify observable behavior at a boundary. Unit tests isolate logic; integration tests exercise real dependencies; system tests cover user workflows. Performance work starts with representative measurements and profiles. Record runtime, warm-up, workload mix and tail latency rather than relying on one timing.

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


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — GC](https://docs.ruby-lang.org/en/3.3/GC.html) — Garbage collector diagnostics and tuning interfaces..

## Source research

## Official source research
- [Minitest](https://docs.ruby-lang.org/en/3.3/standard_library_rdoc.html) — Official documentation.
- [Benchmark](https://docs.ruby-lang.org/en/3.3/Benchmark.html) — Official documentation.
- [Ruby profiler](https://docs.ruby-lang.org/en/3.3/GC/Profiler.html) — Official documentation.

The V75 author-side review has mapped the central factual claims in all 180 reference topics to topic-specific source sections. Page-body evidence and version/edition caveats are recorded in the V75 review register; independent editorial review, licensing review and final approval remain pending.

---
Status: DRAFT
Language: Ruby
Compatibility target: Ruby 3.3-compatible syntax and standard-library APIs; newer version features must be explicitly version-labelled
Local runtime: Ruby 3.3.8 CLI
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Editorial review: PENDING_INDEPENDENT_REVIEW
Licensing review: PENDING
Publication: NOT_PUBLISHED

## Review questions
1. What belongs in a unit test versus integration test?
2. How do you make a benchmark reproducible?
3. Why rerun regression tests after optimization?

## Model explanation
Tests should validate observable contracts. Benchmarks need representative input, environment and repeated measurements; profiling identifies costs. Performance changes must preserve correctness.
