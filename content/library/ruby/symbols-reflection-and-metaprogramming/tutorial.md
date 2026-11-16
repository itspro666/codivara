# Ruby symbols, reflection and metaprogramming — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Symbols are immutable identifiers commonly used for method names and Hash keys. Reflection inspects classes, methods and constants. define_method creates behavior dynamically. Dynamic dispatch increases the need for input validation, allowlists and understandable contracts.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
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

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Inspect public/private/singleton methods with the matching reflection API.
2. Replace untrusted send targets with a fixed allowlist and public_send.
3. Define methods from a fixed constant list and assert visibility and behavior.

## Step 5 — Diagnose failure modes
- send can invoke private methods using untrusted method names. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- eval is unnecessary when define_method or explicit dispatch suffices. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Symbol is not a secret or trusted-input marker. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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

