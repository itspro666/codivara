# Ruby objects, literals, variables and expressions — Ruby reference

## Learning objective
Ruby values are objects and variables hold references to them. Assignment binds another name to the same object rather than cloning it. Local, instance, class, global and constant names have distinct scope. Only false and nil are falsey; zero, empty strings and empty arrays are truthy.

## Learning model and scope
Ruby values are objects and variables hold references to them. Assignment binds another name to the same object rather than cloning it. Local, instance, class, global and constant names have distinct scope. Only false and nil are falsey; zero, empty strings and empty arrays are truthy.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
name = "codivara"
alias_name = name
alias_name << "-ruby"
puts name
puts({ nil_value: nil, false_value: false, zero_truthy: !!0, empty_string_truthy: !!"" })
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Assign a mutable String to two names, mutate through one, then compare with dup.
- Test conditionals using nil, false, zero, empty string and empty array.
- Run ruby -w and review constant reassignment and ambiguous syntax warnings.

## Common failure modes
- Assignment does not copy a mutable object.
- Importing truthiness assumptions from Python, JavaScript or C causes branch bugs.
- Global and class variables create hidden shared state.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Literals](https://docs.ruby-lang.org/en/3.3/syntax/literals_rdoc.html) — Numeric, string, array, hash and other literal forms..

## Source research

## Official source research
- [Ruby syntax](https://docs.ruby-lang.org/en/3.3/syntax.html) — Official documentation.
- [Object](https://docs.ruby-lang.org/en/3.3/Object.html) — Official documentation.
- [String](https://docs.ruby-lang.org/en/3.3/String.html) — Official documentation.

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
1. What does it mean that variables hold object references?
2. Which values are falsey in Ruby?
3. How do local, instance, class and global variables differ?

## Model explanation
Assignment binds another variable to the same object. Only false and nil are falsey. Scope markers have different semantics and should be selected deliberately.
