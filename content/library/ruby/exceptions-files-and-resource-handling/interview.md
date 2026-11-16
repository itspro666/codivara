# Ruby exceptions, files and resource handling — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Ruby exceptions support begin, rescue, else, ensure and raise. Block forms of resource APIs provide cleanup when a block exits. File and IO code should specify encoding and define behavior for missing, malformed, oversized or partially read input.

## Example to explain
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

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. Why should rescue clauses be narrow?
**Strong answer:** Explain why rescuing StandardError at a narrow boundary preserves unexpected failures; distinguish recoverable domain errors from process-level exceptions and avoid swallowing interrupts.
### 2. How does File.open block form improve resource safety?
**Strong answer:** Describe how File.open with a block ensures closure when the block exits normally or exceptionally; compare it with manual close and identify resource-leak risks.
### 3. When should an exception be translated or re-raised?
**Strong answer:** Explain when to translate an exception at an abstraction boundary, when to re-raise with context and how to preserve the original cause without leaking secrets.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- Rescuing Exception or StandardError around an entire program hides defects.
- Reading unbounded files fully into memory is unsafe for large inputs.
- Public responses should not reveal internal paths or stack traces.

## Model explanation
Rescue only failures the caller can handle and preserve diagnostic context. Block-based File.open closes the resource even on exceptional exits. Untrusted files need size limits and streaming where appropriate.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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

