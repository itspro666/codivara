# API request-boundary hardening

**Status:** SOURCE CHANGES IMPLEMENTED — LOCAL VERIFICATION PENDING  
**Branch:** `production/readiness-hardening`

## Changes

- Bounded admin catalog descriptions and question content fields with Bean Validation size constraints.
- Limited a question's option list to 10 entries; option text already has a 700-character bound.
- Required positive topic IDs for question creation and positive optional topic IDs for quiz start.
- Bounded quiz submissions to 3–30 answer entries, matching the supported quiz session size.
- Required positive question IDs as quiz-answer map keys. Null answer values remain allowed because the quiz workflow uses them to represent unanswered questions and score them as incorrect.
- Normalized question experience-level metadata with `Locale.ROOT` to avoid default-locale casing differences.
- Rejected MCQ options attached to TEXT questions, preventing inconsistent question records.
- Added a regression test for rejecting options on TEXT questions.

## Validation behavior intentionally preserved

- A quiz submission must still contain the exact question ID set issued in its session; `LearningService.submitQuiz` enforces that server-side.
- Null values for answer selections remain valid for unanswered questions.
- Quiz mode is still normalized against the existing allow-list in the service.
- The existing BCrypt UTF-8 byte-length guard remains the authoritative password bound; the DTO's character-count bound is not treated as a substitute.

## Not run

No Maven tests, frontend tests, build, migration or runtime request checks were executed for this change batch, per user instruction.
