# Ruby testing, profiling and performance — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Tests verify observable behavior at a boundary. Unit tests isolate logic; integration tests exercise real dependencies; system tests cover user workflows. Performance work starts with representative measurements and profiles. Record runtime, warm-up, workload mix and tail latency rather than relying on one timing.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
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

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Run the test in a clean process and assert success and failure paths.
2. Benchmark representative input repeatedly and compare medians.
3. Profile before optimizing, then rerun correctness tests and the same benchmark.

## Step 5 — Diagnose failure modes
- Tests that assert private implementation details are brittle. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- A tiny synthetic loop is not representative production evidence. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- One timing sample is not a reliable performance conclusion. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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
