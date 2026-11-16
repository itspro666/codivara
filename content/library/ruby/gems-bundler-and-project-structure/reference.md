# Ruby gems, Bundler and project structure — Ruby reference

## Learning objective
A gem packages a Ruby library or application. Bundler resolves declared dependencies and uses Gemfile.lock to reproduce the selected graph. require loads features through the load path. Version constraints, native extensions, executable bins and deployment groups must be handled deliberately.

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


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [RubyGems — Command Reference](https://guides.rubygems.org/command-reference/) — gem command-line workflow and gem management..
- [Bundler — Getting Started](https://guides.rubygems.org/getting_started/) — Gemfile, dependency resolution and bundle execution..

## Source research

## Official source research
- [Bundler guide](https://guides.rubygems.org/using_bundler_in_applications/) — Official documentation.
- [Gemfile reference](https://guides.rubygems.org/gemfile/) — Official documentation.
- [RubyGems guides](https://guides.rubygems.org/) — Official documentation.
- [Kernel require](https://docs.ruby-lang.org/en/3.3/Kernel.html#method-i-require) — Official documentation.

The V75 author-side review has mapped the central factual claims in all 180 reference topics to topic-specific source sections. Page-body evidence and version/edition caveats are recorded in the V75 review register; independent editorial review, licensing review and final approval remain pending.

---
Status: DRAFT
Language: Ruby
Compatibility target: Ruby 3.3-compatible syntax and standard-library APIs; newer version features must be explicitly version-labelled
Local runtime: Ruby 3.3.8 CLI
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Editorial review: PENDING_INDEPENDENT_REVIEW
Licensing review: PENDING
Publication: NOT_PUBLISHED

## Review questions
1. What is the role of Gemfile.lock?
2. Why use bundle exec?
3. How do require and load differ?

## Model explanation
Gemfile declares constraints and Gemfile.lock records the resolved graph. bundle exec uses the bundle context. require loads a feature once per process; load evaluates a file again.
