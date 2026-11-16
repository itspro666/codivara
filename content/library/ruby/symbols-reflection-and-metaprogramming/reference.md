# Ruby symbols, reflection and metaprogramming — Ruby reference

## Learning objective
Symbols are immutable identifiers commonly used for method names and Hash keys. Reflection inspects classes, methods and constants. define_method creates behavior dynamically. Dynamic dispatch increases the need for input validation, allowlists and understandable contracts.

## Learning model and scope
Symbols are immutable identifiers commonly used for method names and Hash keys. Reflection inspects classes, methods and constants. define_method creates behavior dynamically. Dynamic dispatch increases the need for input validation, allowlists and understandable contracts.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
class Metric
  FIELDS = %i[requests errors].freeze
  FIELDS.each { |field| define_method(field) { @values.fetch(field, 0) } }
  def initialize(values = {})
    unknown = values.keys - FIELDS
    raise ArgumentError, "unknown fields: #{unknown.inspect}" unless unknown.empty?
    @values = values.freeze
  end
end
m = Metric.new(requests: 12)
puts m.requests
puts Metric.instance_methods(false).inspect
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Inspect public/private/singleton methods with the matching reflection API.
- Replace untrusted send targets with a fixed allowlist and public_send.
- Define methods from a fixed constant list and assert visibility and behavior.

## Common failure modes
- send can invoke private methods using untrusted method names.
- eval is unnecessary when define_method or explicit dispatch suffices.
- Symbol is not a secret or trusted-input marker.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Method](https://docs.ruby-lang.org/en/3.3/Method.html) — Bound/unbound method reflection and invocation..

## Source research

## Official source research
- [Symbol](https://docs.ruby-lang.org/en/3.3/Symbol.html) — Official documentation.
- [Module reflection](https://docs.ruby-lang.org/en/3.3/Module.html) — Official documentation.
- [Object dispatch](https://docs.ruby-lang.org/en/3.3/Object.html) — Official documentation.
- [Kernel eval](https://docs.ruby-lang.org/en/3.3/Kernel.html) — Official documentation.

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
1. Why are Symbols common Hash keys?
2. What is the difference between send and public_send?
3. When is metaprogramming justified?

## Model explanation
Symbols are immutable identifiers, not secrets. send can invoke private methods; public_send respects public visibility. Prefer allowlists and direct APIs over unrestricted dispatch or eval.
