-- Account-scoped fixed-window quotas for the standalone code playground.
-- Submitted source and stdin are intentionally never persisted.
CREATE TABLE code_playground_usage (
    user_id BIGINT NOT NULL,
    minute_bucket CHAR(12) NOT NULL,
    minute_count SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    day_bucket CHAR(8) NOT NULL,
    day_count SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
        ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (user_id),
    CONSTRAINT fk_code_playground_usage_user
        FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT chk_code_playground_minute_count CHECK (minute_count <= 100),
    CONSTRAINT chk_code_playground_day_count CHECK (day_count <= 1000)
) ENGINE=InnoDB;
