# Ruby blocks, Procs, lambdas and closures — Ruby reference

## Learning objective
A block is code passed to a method; the method can yield to it or capture it with &. Proc and lambda are callable objects with different argument checking and return behavior. Closures retain access to their lexical environment, including mutable captured variables.

## Learning model and scope
A block is code passed to a method; the method can yield to it or capture it with &. Proc and lambda are callable objects with different argument checking and return behavior. Closures retain access to their lexical environment, including mutable captured variables.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
def apply_discount(cents)
  raise ArgumentError, "negative amount" if cents.negative?
  yield(cents)
end
rate = 15
discount = ->(amount) { amount - (amount * rate / 100) }
puts apply_discount(2_000, &discount)
strict = ->(a, b) { a + b }
puts strict.call(4, 6)
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Compare lambda and non-lambda Proc with missing and extra arguments.
- Test lambda return and Proc non-local return behavior.
- Capture a local variable, mutate it and observe the closure result.

## Common failure modes
- Blocks, Procs and lambdas are not identical.
- A non-local return from a Proc can fail after its defining method has returned.
- Long-lived callbacks may retain mutable captured state.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Block argument and method-call syntax..

## Source research

## Official source research
- [Proc](https://docs.ruby-lang.org/en/3.3/Proc.html) — Official documentation.
- [Method](https://docs.ruby-lang.org/en/3.3/Method.html) — Official documentation.
- [Calling methods](https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html) — Official documentation.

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
1. What is the difference between a block, Proc and lambda?
2. How do lambda arity and return semantics differ?
3. What is a closure and how can captured state cause bugs?

## Model explanation
A block is passed to a method call; Proc wraps callable code. Lambdas have method-like argument checking and return behavior. Closures access lexical variables, so captured state lifetime and mutation matter.
