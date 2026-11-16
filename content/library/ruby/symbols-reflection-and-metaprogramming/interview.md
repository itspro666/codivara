# Ruby symbols, reflection and metaprogramming — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Symbols are immutable identifiers commonly used for method names and Hash keys. Reflection inspects classes, methods and constants. define_method creates behavior dynamically. Dynamic dispatch increases the need for input validation, allowlists and understandable contracts.

## Example to explain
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

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. Why are Symbols common Hash keys?
**Strong answer:** Explain Symbol identity/immutability and its use as a name-like key; avoid outdated claims about symbol garbage collection and account for version differences.
### 2. What is the difference between send and public_send?
**Strong answer:** Distinguish send, which can invoke non-public methods, from public_send, which respects public visibility; explain why neither is safe with untrusted method names without allowlisting.
### 3. When is metaprogramming justified?
**Strong answer:** Justify metaprogramming only when it reduces meaningful duplication without hiding contracts; discuss debugging, static analysis, API discoverability and a simpler alternative.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- send can invoke private methods using untrusted method names.
- eval is unnecessary when define_method or explicit dispatch suffices.
- Symbol is not a secret or trusted-input marker.

## Model explanation
Symbols are immutable identifiers, not secrets. send can invoke private methods; public_send respects public visibility. Prefer allowlists and direct APIs over unrestricted dispatch or eval.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Method](https://docs.ruby-lang.org/en/3.3/Method.html) — Bound/unbound method reflection and invocation..

## Source research

## Official source research
- [Symbol](https://docs.ruby-lang.org/en/3.3/Symbol.html) — Official documentation.
- [Module reflection](https://docs.ruby-lang.org/en/3.3/Module.html) — Official documentation.
- [Object dispatch](https://docs.ruby-lang.org/en/3.3/Object.html) — Official documentation.
- [Kernel eval](https://docs.ruby-lang.org/en/3.3/Kernel.html) — Official documentation.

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

