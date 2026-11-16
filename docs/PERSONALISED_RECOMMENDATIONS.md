# Personalised Learning Recommendations

## Overview

The **Recommended next** workspace ranks a learner's next useful topics using existing Codivara learning history. The feature is account-scoped and explainable: each card names the signal that caused the topic to be recommended and provides a direct action.

No new database migration is required. Recommendations are derived from the existing published topic/question catalogue, `question_progress`, and topic-scoped `quiz_attempts` data.

## Recommendation signals and order

The service considers active topics that have at least one published question and whose technology is active. Progress from unpublished questions is ignored. The deterministic ranking prioritises:

1. **Review due** — one or more published questions in the topic have a `nextReviewAt` at or before the current server time.
2. **Needs practice** — at least three topic-scoped quiz questions have been attempted and the weighted accuracy is below 70%.
3. **Continue learning** — the learner has questions marked `LEARNING` or `REVIEW` in the topic.
4. **Build confidence** — a smaller or developing quiz sample has accuracy below 75%; the copy asks for another round rather than declaring the topic a weakness.
5. **Continue or start** — partially mastered or already-practised topics are presented as continued learning; untouched topics are presented as a new start.

Completed topics with no overdue reviews and quiz accuracy at or above the relevant thresholds are omitted. Ties are resolved by topic title, so ordering is deterministic.

## Accuracy and attribution

- Topic accuracy is `sum(correctAnswers) / sum(totalQuestions) * 100` across that account's topic-scoped quiz attempts.
- `attemptedQuestions` is an attempt-weighted count, not a unique-question count; repeating a question contributes another observation.
- Mixed-topic attempts have a null topic and are not attributed to any individual topic.
- Only the current authenticated account's progress and attempts are considered.
- The service filters stale progress rows whose question is no longer published.

## API

`GET /api/learning/recommendations?limit=6`

- Requires authentication.
- `limit` defaults to 6 and is clamped to 1–12.
- Returns a JSON array with topic identity, published question count, mastered count, due-review count, attempt-weighted quiz accuracy (nullable before a topic quiz), focus code, explanatory headline/reason, and action label.
- Does not mutate learning progress or quiz history.

## Frontend

- `/recommendations` provides the full ranked list and explains the ranking rules.
- The dashboard previews up to three recommendations.
- Review cards open the revision queue filtered to the recommended topic; practice cards open the quiz studio with the topic preselected; new/unfinished topics open their filtered question bank.
- The page, cards and dashboard preview support responsive layouts and dark mode.

## Verification and release status

The deterministic ranking policy has six JUnit cases. A Python static contract validator checks account scoping, published-content filtering, prioritisation, API wiring, routes, navigation, dashboard preview, targeted practice and CI integration.

The full Maven/JUnit suite and live MySQL-backed application verification remain part of the existing release gates; passing the static contracts is not a production-readiness claim.
