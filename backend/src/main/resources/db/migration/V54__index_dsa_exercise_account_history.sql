-- Supports topic-scoped DSA exercise history aggregation. The query first
-- narrows the published exercises by topic, then joins submissions by exercise
-- and authenticated account. Keep V12's user-first indexes for account-wide
-- rate limiting and user/exercise history access.
CREATE INDEX idx_dsa_submission_exercise_user_time
    ON dsa_code_submissions (exercise_id, user_id, submitted_at);
