# Ruby installation, IRB and script execution — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Interpreter selection, executable path, load path, gem environment, process arguments and working directory determine how Ruby code runs. IRB is an interactive process; a script starts with a fresh process state.

## Example to explain
```ruby
require "rbconfig"
puts "Ruby: #{RUBY_VERSION}"
puts "Platform: #{RUBY_PLATFORM}"
puts "Executable: #{RbConfig.ruby}"
puts "Working directory: #{Dir.pwd}"
puts "Arguments: #{ARGV.inspect}"
```

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. How do you confirm which Ruby executable a project uses?
**Strong answer:** Use ruby -v, RbConfig.ruby, RUBY_DESCRIPTION and gem env to identify interpreter and gem context; explain why shell, IDE and CI may select different executables.
### 2. Why can code work in IRB but fail in a fresh script process?
**Strong answer:** Compare persistent IRB bindings and loaded features with a fresh process; account for current directory, load path, startup files and process environment.
### 3. What belongs in a reproducible Ruby bug report?
**Strong answer:** Include exact interpreter/version/platform, command, working directory, dependencies/lockfile, sanitized environment details, input, exit code, stdout/stderr and a minimal reproduction.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Multiple Ruby installations can direct gem installation to a different interpreter.
- The working directory is not necessarily the script directory.
- IRB variables and loaded features do not persist into a new process.

## Model explanation
Record Ruby version, platform, executable, gem environment, lockfile, environment, working directory, arguments and command. A new process has no previous IRB local state.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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
