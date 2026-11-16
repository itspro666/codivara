# Ruby installation, IRB and script execution — Ruby reference

## Learning objective
Interpreter selection, executable path, load path, gem environment, process arguments and working directory determine how Ruby code runs. IRB is an interactive process; a script starts with a fresh process state.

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


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [Ruby 3.3 — Ruby Syntax](https://docs.ruby-lang.org/en/3.3/syntax_rdoc.html) — Ruby syntax guide and language-reference navigation..

## Source research

## Official source research
- [Ruby releases](https://www.ruby-lang.org/en/downloads/) — Official documentation.
- [Ruby options](https://docs.ruby-lang.org/en/3.3/ruby/options_md.html) — Official documentation.
- [IRB](https://docs.ruby-lang.org/en/3.3/IRB.html) — Official documentation.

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
1. How do you confirm which Ruby executable a project uses?
2. Why can code work in IRB but fail in a fresh script process?
3. What belongs in a reproducible Ruby bug report?

## Model explanation
Record Ruby version, platform, executable, gem environment, lockfile, environment, working directory, arguments and command. A new process has no previous IRB local state.
