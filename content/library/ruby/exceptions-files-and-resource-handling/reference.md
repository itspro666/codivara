# Ruby exceptions, files and resource handling — Ruby reference

## Learning objective
Ruby exceptions support begin, rescue, else, ensure and raise. Block forms of resource APIs provide cleanup when a block exits. File and IO code should specify encoding and define behavior for missing, malformed, oversized or partially read input.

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
1. Why should rescue clauses be narrow?
2. How does File.open block form improve resource safety?
3. When should an exception be translated or re-raised?

## Model explanation
Rescue only failures the caller can handle and preserve diagnostic context. Block-based File.open closes the resource even on exceptional exits. Untrusted files need size limits and streaming where appropriate.
