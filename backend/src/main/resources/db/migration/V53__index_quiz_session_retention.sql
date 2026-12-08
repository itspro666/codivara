-- Supports global bounded cleanup for submitted and abandoned quiz sessions.
CREATE INDEX idx_quiz_session_submitted_retention
    ON quiz_sessions (submitted_at, id);

CREATE INDEX idx_quiz_session_expiry_retention
    ON quiz_sessions (expires_at, id);
