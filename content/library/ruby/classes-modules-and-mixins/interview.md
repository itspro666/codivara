# Ruby classes, modules and mixins — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Classes create instances and define instance behavior. Modules group methods and constants and can be mixed into classes. include, extend and prepend affect lookup differently. Mixins are behavior reuse, not multiple inheritance or automatic dependency injection.

## Example to explain
```ruby
module Auditable
  def audit_label = "#{self.class.name}:#{id}"
end
class Invoice
  include Auditable
  attr_reader :id
  def initialize(id:)
    raise ArgumentError, "id must be positive" unless id.positive?
    @id = id
  end
end
puts Invoice.new(id: 42).audit_label
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What is the difference between include, extend and prepend?
**Strong answer:** Explain include as instance-method insertion, extend as methods on a particular object and prepend as lookup-chain insertion before the receiver; show a method override example.
### 2. When is composition better than a mixin?
**Strong answer:** Compare a mixin for shared behavior with composition for explicit dependencies; discuss coupling, method-name collisions, test seams and when inheritance obscures ownership.
### 3. How do you inspect method lookup order?
**Strong answer:** Use ancestors and method(:name).owner to inspect lookup order; explain how prepend, include, superclass lookup and singleton methods affect the observed chain.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Mixins with unrelated mutable state create hidden coupling.
- extend changes one object rather than all instances.
- Module inclusion does not wire constructor dependencies.

## Model explanation
include adds module instance methods to instances; extend adds methods to one object; prepend places a module before the target in lookup. Mixins should represent cohesive behavior.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


## Learning model and scope
Classes create instances and define instance behavior. Modules group methods and constants and can be mixed into classes. include, extend and prepend affect lookup differently. Mixins are behavior reuse, not multiple inheritance or automatic dependency injection.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
module Auditable
  def audit_label = "#{self.class.name}:#{id}"
end
class Invoice
  include Auditable
  attr_reader :id
  def initialize(id:)
    raise ArgumentError, "id must be positive" unless id.positive?
    @id = id
  end
end
puts Invoice.new(id: 42).audit_label
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Include one module in unrelated classes and test the behavior contract.
- Compare include with extending a single object.
- Prepend a wrapper and inspect ancestors for lookup order.

## Common failure modes
- Mixins with unrelated mutable state create hidden coupling.
- extend changes one object rather than all instances.
- Module inclusion does not wire constructor dependencies.

## Source research

## Official source research
- [Class and module syntax](https://docs.ruby-lang.org/en/3.3/syntax/modules_and_classes_rdoc.html) — Official documentation.
- [Module](https://docs.ruby-lang.org/en/3.3/Module.html) — Official documentation.
- [Class](https://docs.ruby-lang.org/en/3.3/Class.html) — Official documentation.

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

