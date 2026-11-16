# Ruby arrays, hashes, ranges and Enumerable — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Array and Hash are mutable collection types; Range represents inclusive or exclusive intervals. Enumerable supplies traversal and transformations when each is implemented. Collection pipelines are expressive, but key lookup, ordering, mutation and eager intermediate arrays still matter.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
orders = [{id: 101, cents: 1_250, paid: true}, {id: 102, cents: 2_400, paid: false}, {id: 103, cents: 3_100, paid: true}]
paid_total = orders.select { |o| o[:paid] }.sum { |o| o[:cents] }
puts "paid=#{orders.count { |o| o[:paid] }} total=#{paid_total}"
puts((1...5).to_a.inspect)
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Test empty collections, missing keys, duplicate keys and insertion order.
2. Compare 1..5 with 1...5 for membership and iteration.
3. Compare map, select, reject, reduce, find and sum return values.

## Step 5 — Diagnose failure modes
- Hash [] returns nil for an absent key by default. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Mutating a collection while iterating can invalidate assumptions. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Materializing huge intermediate arrays may waste memory. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


## Learning model and scope
Array and Hash are mutable collection types; Range represents inclusive or exclusive intervals. Enumerable supplies traversal and transformations when each is implemented. Collection pipelines are expressive, but key lookup, ordering, mutation and eager intermediate arrays still matter.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
orders = [{id: 101, cents: 1_250, paid: true}, {id: 102, cents: 2_400, paid: false}, {id: 103, cents: 3_100, paid: true}]
paid_total = orders.select { |o| o[:paid] }.sum { |o| o[:cents] }
puts "paid=#{orders.count { |o| o[:paid] }} total=#{paid_total}"
puts((1...5).to_a.inspect)
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Test empty collections, missing keys, duplicate keys and insertion order.
- Compare 1..5 with 1...5 for membership and iteration.
- Compare map, select, reject, reduce, find and sum return values.

## Common failure modes
- Hash [] returns nil for an absent key by default.
- Mutating a collection while iterating can invalidate assumptions.
- Materializing huge intermediate arrays may waste memory.

## Source research

## Official source research
- [Array](https://docs.ruby-lang.org/en/3.3/Array.html) — Official documentation.
- [Hash](https://docs.ruby-lang.org/en/3.3/Hash.html) — Official documentation.
- [Range](https://docs.ruby-lang.org/en/3.3/Range.html) — Official documentation.
- [Enumerable](https://docs.ruby-lang.org/en/3.3/Enumerable.html) — Official documentation.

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

