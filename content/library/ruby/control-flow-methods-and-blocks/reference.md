# Ruby control flow, methods and blocks — Ruby reference

## Learning objective
Control flow includes conditional expressions, case, loops and iterator methods. Methods define reusable behavior with positional, keyword and optional arguments; blocks let callers supply behavior. Ruby methods normally return their final evaluated expression, so each branch must return the intended value.

## Learning model and scope
Control flow includes conditional expressions, case, loops and iterator methods. Methods define reusable behavior with positional, keyword and optional arguments; blocks let callers supply behavior. Ruby methods normally return their final evaluated expression, so each branch must return the intended value.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
def shipping_cost(subtotal_cents:, express: false)
  raise ArgumentError, "negative subtotal" if subtotal_cents.negative?
  base = subtotal_cents >= 5_000 ? 0 : 499
  express ? base + 799 : base
end
[4_000, 7_000].each { |amount| puts shipping_cost(subtotal_cents: amount, express: true) }
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Test threshold boundaries 4,999 and 5,000 plus negative input.
- Check return values for final-expression returns and early returns.
- Compare loop control with collection iteration on empty and populated collections.

## Common failure modes
- Relying on an implicit return without checking each branch.
- Using positional arguments for many unrelated optional settings.
- Confusing break, next, redo and return.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Methods and calling methods syntax..

## Source research

## Official source research
- [Control expressions](https://docs.ruby-lang.org/en/3.3/syntax/control_expressions_rdoc.html) — Official documentation.
- [Method definitions](https://docs.ruby-lang.org/en/3.3/syntax/methods_rdoc.html) — Official documentation.
- [Kernel](https://docs.ruby-lang.org/en/3.3/Kernel.html) — Official documentation.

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
1. How do Ruby methods return values without explicit return?
2. When are keyword arguments clearer than positional arguments?
3. How do break, next, redo and return differ?

## Model explanation
A Ruby method normally returns its last evaluated expression. Keyword arguments communicate meaning at the call site. break exits iteration, next advances, redo repeats the current iteration and return exits the method.
