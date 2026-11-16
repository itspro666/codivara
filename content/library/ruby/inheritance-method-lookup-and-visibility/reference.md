# Ruby inheritance, method lookup and visibility — Ruby reference

## Learning objective
Ruby supports single class inheritance and module mixins. Method lookup searches a chain of prepended modules, class, included modules, superclasses and ancestors. super continues lookup. Public, protected and private affect call syntax and encapsulation, but are not security boundaries.

## Learning model and scope
Ruby supports single class inheritance and module mixins. Method lookup searches a chain of prepended modules, class, included modules, superclasses and ancestors. super continues lookup. Public, protected and private affect call syntax and encapsulation, but are not security boundaries.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
class BaseReport
  def render = "base"
end
class CsvReport < BaseReport
  def render = "#{super},csv"
  private
  def normalize(value) = value.to_s.strip
  public
  def header(value) = normalize(value).upcase
end
r = CsvReport.new
puts r.render
puts r.header(" total ")
puts CsvReport.ancestors.inspect
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Define same method in class and included module; inspect ancestors and winning implementation.
- Test super with explicit and implicit arguments.
- Test explicit receiver calls for private and protected methods.

## Common failure modes
- Visibility is not an authorization boundary.
- Overriding methods without preserving argument and return contracts breaks substitutability.
- Deep inheritance is often harder to maintain than composition.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Class](https://docs.ruby-lang.org/en/3.3/Class.html) — Class objects and inheritance..

## Source research

## Official source research
- [Method calls and super](https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html) — Official documentation.
- [Module ancestors](https://docs.ruby-lang.org/en/3.3/Module.html#method-i-ancestors) — Official documentation.
- [Modules and classes](https://docs.ruby-lang.org/en/3.3/syntax/modules_and_classes_rdoc.html) — Official documentation.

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
1. How does Ruby resolve method lookup?
2. What does super do when arguments are omitted?
3. Why is private not a security boundary?

## Model explanation
Ruby searches the receiver lookup chain; super continues after the current implementation. Visibility governs ordinary call syntax, not authorization. Enforce access rules separately.
