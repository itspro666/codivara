# Ruby control flow, methods and blocks — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Control flow includes conditional expressions, case, loops and iterator methods. Methods define reusable behavior with positional, keyword and optional arguments; blocks let callers supply behavior. Ruby methods normally return their final evaluated expression, so each branch must return the intended value.

## Example to explain
```ruby
def shipping_cost(subtotal_cents:, express: false)
  raise ArgumentError, "negative subtotal" if subtotal_cents.negative?
  base = subtotal_cents >= 5_000 ? 0 : 499
  express ? base + 799 : base
end
[4_000, 7_000].each { |amount| puts shipping_cost(subtotal_cents: amount, express: true) }
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. How do Ruby methods return values without explicit return?
**Strong answer:** Explain that a Ruby method returns its final evaluated expression unless an explicit return changes the path; identify nil and conditional branch cases that can surprise callers.
### 2. When are keyword arguments clearer than positional arguments?
**Strong answer:** Compare positional and keyword parameters as API contracts; explain defaults, required keywords and compatibility/readability trade-offs when arguments are added.
### 3. How do break, next, redo and return differ?
**Strong answer:** Distinguish break (leave an iteration/block context), next (finish the current iteration), redo (repeat it) and return (leave the defining method); demonstrate the control target for each.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Relying on an implicit return without checking each branch.
- Using positional arguments for many unrelated optional settings.
- Confusing break, next, redo and return.

## Model explanation
A Ruby method normally returns its last evaluated expression. Keyword arguments communicate meaning at the call site. break exits iteration, next advances, redo repeats the current iteration and return exits the method.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Methods and calling methods syntax..

## Source research

## Official source research
- [Control expressions](https://docs.ruby-lang.org/en/3.3/syntax/control_expressions_rdoc.html) — Official documentation.
- [Method definitions](https://docs.ruby-lang.org/en/3.3/syntax/methods_rdoc.html) — Official documentation.
- [Kernel](https://docs.ruby-lang.org/en/3.3/Kernel.html) — Official documentation.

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

