# Ruby exceptions, files and resource handling — Ruby practical tutorial

## Outcome
Build and explain an executable specimen that demonstrates the topic. The aim is to understand not only the happy path but also its failure behavior, runtime assumptions and regression tests.

## Step 1 — Establish the runtime
Run `ruby -v`, `ruby -e 'puts RUBY_DESCRIPTION'` and record the executable path, platform and gem environment. If the project uses Bundler, record its version and run project commands through `bundle exec`. Do not assume your shell, IDE and CI use the same interpreter.

## Step 2 — Define the contract
Ruby exceptions support begin, rescue, else, ensure and raise. Block forms of resource APIs provide cleanup when a block exits. File and IO code should specify encoding and define behavior for missing, malformed, oversized or partially read input.

Write down accepted inputs, observable output, mutation, resource ownership, expected errors and version/dependency assumptions.

## Step 3 — Run the specimen
```ruby
require "json"
require "tempfile"
def load_settings(path)
  File.open(path, "r:utf-8") { |f| JSON.parse(f.read) }
rescue Errno::ENOENT => e
  raise ArgumentError, "settings file not found: #{e.message}"
rescue JSON::ParserError => e
  raise ArgumentError, "invalid JSON: #{e.message}"
end
Tempfile.create(["codivara-settings", ".json"]) do |f|
  f.write('{"environment":"test"}'); f.flush
  puts load_settings(f.path).fetch("environment", "development")
end
```

Save it as `topic_smoke.rb`; run `ruby -c topic_smoke.rb` and `ruby topic_smoke.rb`. Record command, runtime, exit code, stdout and stderr. Syntax checking is not runtime testing.

## Step 4 — Boundary cases
1. Test missing files, malformed JSON, invalid encoding, empty input and size limits.
2. Raise inside File.open and verify the file closes.
3. Verify only expected exceptions are translated; preserve unexpected backtraces.

## Step 5 — Diagnose failure modes
- Rescuing Exception or StandardError around an entire program hides defects. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Reading unbounded files fully into memory is unsafe for large inputs. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.
- Public responses should not reveal internal paths or stack traces. Reproduce it with a minimal test, identify the responsible language/runtime/library layer, and record a correction that preserves the contract.

## Step 6 — Explain and review
Answer these questions: What behavior is guaranteed by Ruby? What depends on CRuby, a gem, a version or the operating system? Which minimal test catches a regression? What evidence is needed to diagnose a production failure?


## Learning model and scope
Ruby exceptions support begin, rescue, else, ensure and raise. Block forms of resource APIs provide cleanup when a block exits. File and IO code should specify encoding and define behavior for missing, malformed, oversized or partially read input.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
require "json"
require "tempfile"
def load_settings(path)
  File.open(path, "r:utf-8") { |f| JSON.parse(f.read) }
rescue Errno::ENOENT => e
  raise ArgumentError, "settings file not found: #{e.message}"
rescue JSON::ParserError => e
  raise ArgumentError, "invalid JSON: #{e.message}"
end
Tempfile.create(["codivara-settings", ".json"]) do |f|
  f.write('{"environment":"test"}'); f.flush
  puts load_settings(f.path).fetch("environment", "development")
end
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Test missing files, malformed JSON, invalid encoding, empty input and size limits.
- Raise inside File.open and verify the file closes.
- Verify only expected exceptions are translated; preserve unexpected backtraces.

## Common failure modes
- Rescuing Exception or StandardError around an entire program hides defects.
- Reading unbounded files fully into memory is unsafe for large inputs.
- Public responses should not reveal internal paths or stack traces.

## Source research

## Official source research
- [Exception](https://docs.ruby-lang.org/en/3.3/Exception.html) — Official documentation.
- [Kernel](https://docs.ruby-lang.org/en/3.3/Kernel.html) — Official documentation.
- [File](https://docs.ruby-lang.org/en/3.3/File.html) — Official documentation.
- [IO](https://docs.ruby-lang.org/en/3.3/IO.html) — Official documentation.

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

