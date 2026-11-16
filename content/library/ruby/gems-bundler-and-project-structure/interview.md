# Ruby gems, Bundler and project structure — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
A gem packages a Ruby library or application. Bundler resolves declared dependencies and uses Gemfile.lock to reproduce the selected graph. require loads features through the load path. Version constraints, native extensions, executable bins and deployment groups must be handled deliberately.

## Example to explain
```ruby
require "json"
payload = { "service" => "codivara", "runtime" => RUBY_VERSION, "status" => "ready" }
puts JSON.generate(payload)
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What is the role of Gemfile.lock?
**Strong answer:** Explain that Gemfile.lock records the resolved dependency graph and platform details for repeatable installs; distinguish committing it for applications from library-specific policy.
### 2. Why use bundle exec?
**Strong answer:** Explain how bundle exec constrains executable loading to the bundle and prevents accidental use of globally installed gem versions; include a mismatch diagnostic.
### 3. How do require and load differ?
**Strong answer:** Distinguish require's load-once feature behavior from load's repeated file execution; explain path resolution and when reloading is or is not appropriate.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Omitting Gemfile.lock for an application allows dependency drift.
- Running outside bundle exec may use globally installed gems.
- A version constraint does not guarantee future behavioral compatibility.

## Model explanation
Gemfile declares constraints and Gemfile.lock records the resolved graph. bundle exec uses the bundle context. require loads a feature once per process; load evaluates a file again.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


## Learning model and scope
A gem packages a Ruby library or application. Bundler resolves declared dependencies and uses Gemfile.lock to reproduce the selected graph. require loads features through the load path. Version constraints, native extensions, executable bins and deployment groups must be handled deliberately.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
require "json"
payload = { "service" => "codivara", "runtime" => RUBY_VERSION, "status" => "ready" }
puts JSON.generate(payload)
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Run bundle check and bundle exec ruby app.rb after a clean dependency install.
- Change a Gemfile constraint in a disposable branch and review the lockfile diff.
- Run from a clean checkout without relying on undeclared global gems.

## Common failure modes
- Omitting Gemfile.lock for an application allows dependency drift.
- Running outside bundle exec may use globally installed gems.
- A version constraint does not guarantee future behavioral compatibility.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [RubyGems — Command Reference](https://guides.rubygems.org/command-reference/) — gem command-line workflow and gem management..
- [Bundler — Getting Started](https://guides.rubygems.org/getting_started/) — Gemfile, dependency resolution and bundle execution..

## Source research

## Official source research
- [Bundler guide](https://guides.rubygems.org/using_bundler_in_applications/) — Official documentation.
- [Gemfile reference](https://guides.rubygems.org/gemfile/) — Official documentation.
- [RubyGems guides](https://guides.rubygems.org/) — Official documentation.
- [Kernel require](https://docs.ruby-lang.org/en/3.3/Kernel.html#method-i-require) — Official documentation.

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

