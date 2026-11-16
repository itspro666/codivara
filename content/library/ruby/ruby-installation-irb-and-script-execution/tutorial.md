# Ruby installation, IRB and script execution — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Interpreter selection, executable path, load path, gem environment, process arguments and working directory determine how Ruby code runs. IRB is an interactive process; a script starts with a fresh process state.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
require "rbconfig"
puts "Ruby: #{RUBY_VERSION}"
puts "Platform: #{RUBY_PLATFORM}"
puts "Executable: #{RbConfig.ruby}"
puts "Working directory: #{Dir.pwd}"
puts "Arguments: #{ARGV.inspect}"
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Record ruby -v, executable path, gem env and $LOAD_PATH.
2. Run from two working directories and compare relative path resolution.
3. Compare a fresh script process with state retained inside IRB.

## Step 5 — Diagnose failure modes
- Multiple Ruby installations can direct gem installation to a different interpreter. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- The working directory is not necessarily the script directory. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- IRB variables and loaded features do not persist into a new process. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


## Learning model and scope
Interpreter selection, executable path, load path, gem environment, process arguments and working directory determine how Ruby code runs. IRB is an interactive process; a script starts with a fresh process state.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
require "rbconfig"
puts "Ruby: #{RUBY_VERSION}"
puts "Platform: #{RUBY_PLATFORM}"
puts "Executable: #{RbConfig.ruby}"
puts "Working directory: #{Dir.pwd}"
puts "Arguments: #{ARGV.inspect}"
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Record ruby -v, executable path, gem env and $LOAD_PATH.
- Run from two working directories and compare relative path resolution.
- Compare a fresh script process with state retained inside IRB.

## Common failure modes
- Multiple Ruby installations can direct gem installation to a different interpreter.
- The working directory is not necessarily the script directory.
- IRB variables and loaded features do not persist into a new process.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Ruby syntax guide and language-reference navigation..

## Source research

## Official source research
- [Ruby releases](https://www.ruby-lang.org/en/downloads/) — Official documentation.
- [Ruby options](https://docs.ruby-lang.org/en/3.3/ruby/options_md.html) — Official documentation.
- [IRB](https://docs.ruby-lang.org/en/3.3/IRB.html) — Official documentation.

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



## V75 source traceability additions (claim review scope: reference only)

The following topic source links are mirrored from the reference record to preserve catalogue-to-record traceability. Their presence does not mean the tutorial/interview claim prose was claim-reviewed in V75.

- [Ruby 3.3 — Documentation and getting started index](https://docs.ruby-lang.org/en/3.3/) — Official documentation entry point; Getting Started, language syntax and implementation/toolchain links..
