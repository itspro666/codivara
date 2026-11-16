# Ruby arrays, hashes, ranges and Enumerable — Ruby reference

## Learning objective
Array and Hash are mutable collection types; Range represents inclusive or exclusive intervals. Enumerable supplies traversal and transformations when each is implemented. Collection pipelines are expressive, but key lookup, ordering, mutation and eager intermediate arrays still matter.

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
1. How does Enumerable work with a custom collection?
2. What is the difference between .. and ...?
3. When should Hash#fetch be used instead of []?

## Model explanation
Enumerable expects each and provides higher-level traversal. .. includes the endpoint while ... excludes it. Hash#fetch can distinguish an absent key and can raise or use an explicit default.
