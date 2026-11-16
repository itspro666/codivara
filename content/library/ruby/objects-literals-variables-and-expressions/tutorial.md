# Ruby objects, literals, variables and expressions — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Ruby values are objects and variables hold references to them. Assignment binds another name to the same object rather than cloning it. Local, instance, class, global and constant names have distinct scope. Only false and nil are falsey; zero, empty strings and empty arrays are truthy.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
name = "codivara"
alias_name = name
alias_name << "-ruby"
puts name
puts({ nil_value: nil, false_value: false, zero_truthy: !!0, empty_string_truthy: !!"" })
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Assign a mutable String to two names, mutate through one, then compare with dup.
2. Test conditionals using nil, false, zero, empty string and empty array.
3. Run ruby -w and review constant reassignment and ambiguous syntax warnings.

## Step 5 — Diagnose failure modes
- Assignment does not copy a mutable object. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Importing truthiness assumptions from Python, JavaScript or C causes branch bugs. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Global and class variables create hidden shared state. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Literals](https://docs.ruby-lang.org/en/3.3/syntax/literals_rdoc.html) — Numeric, string, array, hash and other literal forms..

## Source research

## Official source research
- [Ruby syntax](https://docs.ruby-lang.org/en/3.3/syntax.html) — Official documentation.
- [Object](https://docs.ruby-lang.org/en/3.3/Object.html) — Official documentation.
- [String](https://docs.ruby-lang.org/en/3.3/String.html) — Official documentation.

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

