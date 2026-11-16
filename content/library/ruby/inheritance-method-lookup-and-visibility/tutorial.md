# Ruby inheritance, method lookup and visibility — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Ruby supports single class inheritance and module mixins. Method lookup searches a chain of prepended modules, class, included modules, superclasses and ancestors. super continues lookup. Public, protected and private affect call syntax and encapsulation, but are not security boundaries.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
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

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Define same method in class and included module; inspect ancestors and winning implementation.
2. Test super with explicit and implicit arguments.
3. Test explicit receiver calls for private and protected methods.

## Step 5 — Diagnose failure modes
- Visibility is not an authorization boundary. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Overriding methods without preserving argument and return contracts breaks substitutability. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Deep inheritance is often harder to maintain than composition. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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

