# Learner workflow audit — publication visibility

**Status:** SOURCE FIX IMPLEMENTED — LOCAL VERIFICATION PENDING  
**Branch:** `production/readiness-hardening`

## Finding

The learner progress and bookmark surfaces were not consistently applying the question publication state:

- Due-review queries could return progress records whose question had since been unpublished.
- Bookmark lists could still return unpublished questions.
- Dashboard and progress summary totals counted progress for unpublished questions.
- The per-question progress-status endpoint could reveal whether a learner had progress for an unpublished question.

This created an inconsistent publication boundary: public question/catalog surfaces filtered to published records, but some authenticated learner-owned views did not.

## Changes made

- Added Spring Data repository methods that require `question.published = true` for due-review lists, bookmark lists and progress status counts.
- Updated dashboard and progress summary due counts and totals to exclude unpublished questions.
- The per-question progress-status endpoint now returns the existing not-found error for unpublished or missing questions.
- Existing bookmark/progress records are retained in the database. They are not deleted when content is unpublished; they simply stop appearing in learner-facing views. If the content is republished, its learner state becomes visible again.
- Added `LearningServicePublicationVisibilityTest` regression coverage for due-review, bookmarks, unpublished progress status and dashboard/summary filtering.

## Account isolation review

Source review of the learner services found user scoping on progress, bookmarks, quiz history, quiz sessions, study plans, project records and interview journal queries. Quiz sessions are looked up by both public session ID and authenticated user ID; the repository uses a pessimistic write lock during submission, helping serialize concurrent submissions for the same session. Project and interview-journal update/delete queries include the current user's ID.

This is source-level review only. It does not replace integration tests with two real accounts or database-backed concurrency tests.

## Not run

Per user instruction, no Maven tests, frontend tests, build, database migration or runtime check was executed for this change batch.


## Progress update concurrency finding — 2026-11-28

`LearningService.updateProgress` previously performed a read-then-insert for a missing `(user_id, question_id)` progress row. The database's unique constraint prevents duplicates but, without serialization, simultaneous first updates could surface a duplicate-key failure. The service now locks the authenticated account row with `PESSIMISTIC_WRITE` by primary key before reading or creating progress. This serializes updates for the same account and also handles the absent-child-row case. Existing review-count progression and status-specific scheduling intervals are retained; the lookup is performed once and the next due time is based on one captured timestamp. A service regression test was added. This is source-level only; MySQL-backed concurrency verification remains pending.

## Study-plan date semantics — static observation

Migration V34 explicitly documents daily activity as aggregated by server-local date. `StudyPlanService` uses `LocalDate.now()` for both recording quiz activity and computing the summary's current day, and derives practice minutes by flooring accumulated seconds to whole minutes. The query excludes future activity dates and the response builds a 30-day calendar window. No timezone change was made because the existing contract is server-local; a future change should be an explicit product decision with a consistent configured zone and migration/data-boundary review.
