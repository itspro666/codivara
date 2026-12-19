-- Additive session-revocation marker. Existing accounts start at version zero.
-- Never edit historical migrations; the application validates this column through Hibernate.
ALTER TABLE app_users
    ADD COLUMN token_version BIGINT NOT NULL DEFAULT 0;
