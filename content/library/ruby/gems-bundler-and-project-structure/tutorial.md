# Ruby gems, Bundler and project structure — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
A gem packages a Ruby library or application. Bundler resolves declared dependencies and uses Gemfile.lock to reproduce the selected graph. require loads features through the load path. Version constraints, native extensions, executable bins and deployment groups must be handled deliberately.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
require "json"
payload = { "service" => "codivara", "runtime" => RUBY_VERSION, "status" => "ready" }
puts JSON.generate(payload)
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Run bundle check and bundle exec ruby app.rb after a clean dependency install.
2. Change a Gemfile constraint in a disposable branch and review the lockfile diff.
3. Run from a clean checkout without relying on undeclared global gems.

## Step 5 — Diagnose failure modes
- Omitting Gemfile.lock for an application allows dependency drift. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Running outside bundle exec may use globally installed gems. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- A version constraint does not guarantee future behavioral compatibility. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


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

