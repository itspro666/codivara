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
