# Ruby curriculum/source version reconciliation — V72

## Decision

Keep the existing Ruby track as a **Ruby 3.3-compatible curriculum baseline**. V67 authored and smoke-tested its reference specimens with Ruby 3.3.8; the track's explanatory text also states that 3.3 compatibility target. V71's source mapping metadata and topic links, however, labelled most versioned source pages Ruby 4.0. V72 corrects the mapping metadata and versioned documentation URLs to Ruby 3.3.

## Current release context checked 2026-11-16

- Ruby 4.0.9 is the current stable release on the official Ruby downloads page.
- Ruby 3.3.13 is the current 3.3 patch release and is in security maintenance. The official branch page gives an expected EOL of 2027-03-31.
- Ruby 3.3.8 remains the runtime used for the recorded V67 local syntax/runtime smoke tests. V72 did not run 3.3.13 or 4.0.9.

## Consequences

- The track is not presented as targeting the newest stable Ruby. It is a conservative compatibility curriculum, not a production recommendation to deploy an outdated patch.
- All versioned Ruby API/language references in `content/ruby-track-source-mapping-v1.json` now use `/en/3.3/`; unversioned RubyGems/Bundler guides remain unchanged.
- The local 3.3.8 evidence is preserved as historical test evidence. It is not silently upgraded to 3.3.13 or 4.0.9.
- Ruby 4.0/4.1 features are out of scope unless separately labelled, authored and tested.

## Evidence and remaining work

Official release catalogue: https://www.ruby-lang.org/en/downloads/releases/
Official branch lifecycle: https://www.ruby-lang.org/en/downloads/branches/
Versioned Ruby 3.3 documentation: https://docs.ruby-lang.org/en/3.3/

This reconciliation fixes the metadata mismatch; it does not constitute full claim-to-source review, independent editorial approval, licensing clearance or current-patch runtime validation.
