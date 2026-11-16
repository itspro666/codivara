# Ruby control flow, methods and blocks — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Control flow includes conditional expressions, case, loops and iterator methods. Methods define reusable behavior with positional, keyword and optional arguments; blocks let callers supply behavior. Ruby methods normally return their final evaluated expression, so each branch must return the intended value.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
def shipping_cost(subtotal_cents:, express: false)
  raise ArgumentError, "negative subtotal" if subtotal_cents.negative?
  base = subtotal_cents >= 5_000 ? 0 : 499
  express ? base + 799 : base
end
[4_000, 7_000].each { |amount| puts shipping_cost(subtotal_cents: amount, express: true) }
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Test threshold boundaries 4,999 and 5,000 plus negative input.
2. Check return values for final-expression returns and early returns.
3. Compare loop control with collection iteration on empty and populated collections.

## Step 5 — Diagnose failure modes
- Relying on an implicit return without checking each branch. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Using positional arguments for many unrelated optional settings. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Confusing break, next, redo and return. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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

