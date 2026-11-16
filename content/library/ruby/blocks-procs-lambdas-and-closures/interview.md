# Ruby blocks, Procs, lambdas and closures — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
A block is code passed to a method; the method can yield to it or capture it with &. Proc and lambda are callable objects with different argument checking and return behavior. Closures retain access to their lexical environment, including mutable captured variables.

## Example to explain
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

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What is the difference between a block, Proc and lambda?
**Strong answer:** Distinguish syntactic blocks from Proc objects and lambdas; explain how each is created, passed and invoked, including the fact that a block is not itself an ordinary local object.
### 2. How do lambda arity and return semantics differ?
**Strong answer:** Compare lambda strict arity and lambda-local return with Proc lenient arity and non-local return behavior; include a safe example of a return from a Proc whose defining method has already exited.
### 3. What is a closure and how can captured state cause bugs?
**Strong answer:** Define lexical capture and show how a closure retains access to surrounding bindings; identify shared mutable state or unexpected lifetime as a bug source and propose an isolation test.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Blocks, Procs and lambdas are not identical.
- A non-local return from a Proc can fail after its defining method has returned.
- Long-lived callbacks may retain mutable captured state.

## Model explanation
A block is passed to a method call; Proc wraps callable code. Lambdas have method-like argument checking and return behavior. Closures access lexical variables, so captured state lifetime and mutation matter.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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

