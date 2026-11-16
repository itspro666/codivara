# Ruby arrays, hashes, ranges and Enumerable — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Array and Hash are mutable collection types; Range represents inclusive or exclusive intervals. Enumerable supplies traversal and transformations when each is implemented. Collection pipelines are expressive, but key lookup, ordering, mutation and eager intermediate arrays still matter.

## Example to explain
```ruby
orders = [{id: 101, cents: 1_250, paid: true}, {id: 102, cents: 2_400, paid: false}, {id: 103, cents: 3_100, paid: true}]
paid_total = orders.select { |o| o[:paid] }.sum { |o| o[:cents] }
puts "paid=#{orders.count { |o| o[:paid] }} total=#{paid_total}"
puts((1...5).to_a.inspect)
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. How does Enumerable work with a custom collection?
**Strong answer:** Explain that Enumerable consumes each and yields values to the selected operation; describe the required each contract and show a minimal custom collection implementation.
### 2. What is the difference between .. and ...?
**Strong answer:** Distinguish endpoint inclusion for .. and ... and explain how that affects iteration and membership, including descending or non-numeric range limitations.
### 3. When should Hash#fetch be used instead of []?
**Strong answer:** Explain that [] returns nil for a missing key unless a default is configured, while fetch supports explicit defaults or KeyError; distinguish a missing key from a present nil value.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Hash [] returns nil for an absent key by default.
- Mutating a collection while iterating can invalidate assumptions.
- Materializing huge intermediate arrays may waste memory.

## Model explanation
Enumerable expects each and provides higher-level traversal. .. includes the endpoint while ... excludes it. Hash#fetch can distinguish an absent key and can raise or use an explicit default.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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

