# Ruby classes, modules and mixins — Ruby reference

## Learning objective
Classes create instances and define instance behavior. Modules group methods and constants and can be mixed into classes. include, extend and prepend affect lookup differently. Mixins are behavior reuse, not multiple inheritance or automatic dependency injection.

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
1. What is the difference between include, extend and prepend?
2. When is composition better than a mixin?
3. How do you inspect method lookup order?

## Model explanation
include adds module instance methods to instances; extend adds methods to one object; prepend places a module before the target in lookup. Mixins should represent cohesive behavior.
