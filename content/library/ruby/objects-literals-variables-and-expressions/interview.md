# Ruby objects, literals, variables and expressions — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Ruby values are objects and variables hold references to them. Assignment binds another name to the same object rather than cloning it. Local, instance, class, global and constant names have distinct scope. Only false and nil are falsey; zero, empty strings and empty arrays are truthy.

## Example to explain
```ruby
name = "codivara"
alias_name = name
alias_name << "-ruby"
puts name
puts({ nil_value: nil, false_value: false, zero_truthy: !!0, empty_string_truthy: !!"" })
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What does it mean that variables hold object references?
**Strong answer:** Explain that variables are references to objects and assignment/rebinding differs from mutating the referenced object; show an aliasing example and a defensive-copy strategy.
### 2. Which values are falsey in Ruby?
**Strong answer:** Name nil and false as the only falsey values; explain why 0, empty strings and empty collections are truthy and how this affects conditional logic.
### 3. How do local, instance, class and global variables differ?
**Strong answer:** Distinguish local, instance, class and global variable scope/lifetime; explain class-variable inheritance/sharing pitfalls and why globals create hidden coupling.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Assignment does not copy a mutable object.
- Importing truthiness assumptions from Python, JavaScript or C causes branch bugs.
- Global and class variables create hidden shared state.

## Model explanation
Assignment binds another variable to the same object. Only false and nil are falsey. Scope markers have different semantics and should be selected deliberately.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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

