-- Supports the periodic cleanup of abandoned online-judge reservations.
CREATE INDEX idx_dsa_submission_verdict_time
    ON dsa_code_submissions (verdict, submitted_at);
