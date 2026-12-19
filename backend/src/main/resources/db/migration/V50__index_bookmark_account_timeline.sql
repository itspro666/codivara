-- Supports account-scoped bookmark pagination ordered newest-first.
-- The existing unique (user_id, question_id) index remains the idempotency boundary.
CREATE INDEX idx_bookmark_user_created_id
    ON bookmarks (user_id, created_at, id);
