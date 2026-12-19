-- Supports per-account rolling-window submission limits without scanning every
-- exercise submission for that user. The existing user/exercise/timestamp index
-- remains useful for exercise history; this index serves the account-wide limiter.
CREATE INDEX idx_dsa_submission_user_time
    ON dsa_code_submissions (user_id, submitted_at);
