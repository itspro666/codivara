-- Supports bounded global retention cleanup; the existing user/expiry index remains
-- optimized for account-scoped quiz-session lookups.
CREATE INDEX idx_quiz_session_retention
    ON quiz_sessions (expires_at, submitted_at, id);
