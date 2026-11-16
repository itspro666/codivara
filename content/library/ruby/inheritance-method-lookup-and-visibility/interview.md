# Ruby inheritance, method lookup and visibility — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Ruby supports single class inheritance and module mixins. Method lookup searches a chain of prepended modules, class, included modules, superclasses and ancestors. super continues lookup. Public, protected and private affect call syntax and encapsulation, but are not security boundaries.

## Example to explain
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

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. How does Ruby resolve method lookup?
**Strong answer:** Trace lookup through singleton class, prepended/included modules and superclass ancestry as applicable; use ancestors and method owner to support the explanation.
### 2. What does super do when arguments are omitted?
**Strong answer:** Explain that super forwards the current method's arguments and block when no explicit arguments are supplied; distinguish super from super() and explicit forwarding.
### 3. Why is private not a security boundary?
**Strong answer:** Explain that private controls ordinary method-call visibility, not object authorization or data secrecy; identify reflection, public APIs and process boundaries as separate concerns.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Visibility is not an authorization boundary.
- Overriding methods without preserving argument and return contracts breaks substitutability.
- Deep inheritance is often harder to maintain than composition.

## Model explanation
Ruby searches the receiver lookup chain; super continues after the current implementation. Visibility governs ordinary call syntax, not authorization. Enforce access rules separately.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Class](https://docs.ruby-lang.org/en/3.3/Class.html) — Class objects and inheritance..

## Source research

## Official source research
- [Method calls and super](https://docs.ruby-lang.org/en/3.3/syntax/calling_methods_rdoc.html) — Official documentation.
- [Module ancestors](https://docs.ruby-lang.org/en/3.3/Module.html#method-i-ancestors) — Official documentation.
- [Modules and classes](https://docs.ruby-lang.org/en/3.3/syntax/modules_and_classes_rdoc.html) — Official documentation.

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

