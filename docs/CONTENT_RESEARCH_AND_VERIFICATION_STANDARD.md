# Content research and verification standard

This standard applies to Programming Language Reference, Tutorials and Interview Preparation. These are separate content domains connected by explicit relationships.

## Research record

Every item must identify its language/technology, topic, target level, applicable language/runtime/framework version, primary source URL, exact chapter/section/clause/API entry, source edition/version, accessed date and any licensing/attribution restrictions. Source links alone are insufficient; the reviewer must check that the cited passage actually supports the statement.

## Writing standard

A finished reference topic should explain the concept, motivation, semantics, rules and constraints, a useful mental model, language-specific examples, edge cases, common misconceptions, security/performance considerations where relevant, and links to related concepts. It must separate normative language behavior from implementation, platform and library behavior.

A finished tutorial should state prerequisites and a concrete outcome; build a complete example in logical steps; explain each significant code decision; include normal, boundary and failure cases; provide observed output only when verified; and finish with exercises or a small real-world extension.

A finished interview item should contain a precise question, concise interview-ready response, detailed technically correct answer, relevant code or scenario where useful, why the interviewer asks it, common misconceptions, and progressive follow-up questions. Do not claim an employer asks a question unless there is credible evidence for that attribution.

## Code verification

1. Save the exact code and expected-output bytes.
2. Run in a clean, constrained environment with network disabled unless the example specifically teaches networking.
3. Record compiler/interpreter/database name and exact version, language mode/edition, flags, command, environment, stdout, stderr, exit code and time.
4. Compute SHA-256 over the exact code and output bytes.
5. Have a reviewer inspect the result and check that the test demonstrates the stated concept.
6. Re-run whenever code, dependencies, toolchain, flags, runtime target or expected output changes.

A nonzero exit, compile error, timeout or output mismatch is not a pass. For nondeterministic examples, store a test strategy and accepted invariant rather than pretending one output is universal.

## Execution-evidence provenance

- `MANUAL_ATTESTED` records a human-reported observation. It may help an editor document what was observed, but it is not a compiler- or runtime-verified pass.
- `TRUSTED_RUNNER` is reserved for a controlled execution service that records the actual runner identity and a passing run for the exact current code hash. The existing manual admin endpoint must never be used to impersonate this origin.
- Publication of any record containing code requires a current matching `PASSED` result, exit code 0, `TRUSTED_RUNNER` origin, non-empty runner identity and a pinned toolchain/runtime version. Manual evidence alone is insufficient.
- The current milestone does not include the isolated runner. Code-bearing records must remain unpublished until that integration is implemented and verified.

## Publication gates

- **DRAFT**: authoring is in progress.
- **IN_REVIEW**: source and technical review have started.
- **VERIFIED**: a named reviewer has checked the exact source location and complete explanation. This does not imply code execution passed.
- **Code VERIFIED**: separate passing execution evidence matches the current code hash and approved expected output/invariants.
- **PUBLISHED**: all applicable editorial/source/code gates are complete.

Never promote a record merely because the content file exists or because a generic source URL has been attached.

## Copyright and attribution

Use source material to establish facts and terminology, then write original explanations and examples. Do not copy proprietary interview banks, paid course content, textbook passages, diagrams or large chunks of documentation. Respect the source's licence and attribution requirements. A public URL does not automatically grant reuse rights.
