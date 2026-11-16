# V45 — DSA Practice Feedback Enhancements

Starting baseline: Codivara V44.

V45 enhances the existing DSA topic and exercise experience; it does not add a new DSA module, exercise tracker, progress table, or judge endpoint.

## Changes
- Replaced all-at-once hint toggling with progressive hint disclosure. Learners reveal one hint at a time, see how many remain, and cannot accidentally reveal the entire hint list with a single click.
- Exercise cards display the learner's recorded attempt count instead of a generic `Attempted` label.
- After an attempt is recorded, the UI explicitly distinguishes self-reported IDE practice from an automated judge result. A recorded IDE attempt is never presented as a passed submission.
- Preserves the existing requirement to record an attempt before revealing the guided solution.
- Adds responsive-friendly, theme-token-based hint and feedback styling.
- Uses existing `/dsa/topics/{slug}/exercise-attempts`, `/dsa/exercises/{id}/attempt`, solution and judge APIs. No migration or new API was needed.

## Verification boundary
Static validation checks progressive hint semantics, attempt count rendering, honest feedback language, existing attempt-before-solution gating, and that no new DSA endpoint/migration was added. Full browser interaction, frontend dependency-aware typecheck/build, Maven/JUnit and infrastructure release gates remain separate.
