# Ruby blocks, Procs, lambdas and closures — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
A block is code passed to a method; the method can yield to it or capture it with &. Proc and lambda are callable objects with different argument checking and return behavior. Closures retain access to their lexical environment, including mutable captured variables.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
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

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Compare lambda and non-lambda Proc with missing and extra arguments.
2. Test lambda return and Proc non-local return behavior.
3. Capture a local variable, mutate it and observe the closure result.

## Step 5 — Diagnose failure modes
- Blocks, Procs and lambdas are not identical. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- A non-local return from a Proc can fail after its defining method has returned. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Long-lived callbacks may retain mutable captured state. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Block argument and method-call syntax..

## Source research

## Official source research
- [Proc](https://docs.ruby-lang.org/en/3.3/Proc.html) — Official documentation.
- [Method](https://docs.ruby-lang.org/en/3.3/Method.html) — Official documentation.
- [Calling methods](https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html) — Official documentation.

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

