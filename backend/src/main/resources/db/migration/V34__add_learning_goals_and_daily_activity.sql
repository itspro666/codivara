-- Per-account learning goals and daily quiz activity. Activity is aggregated by server-local date.
CREATE TABLE learning_study_goals (
    user_id BIGINT NOT NULL,
    daily_question_target SMALLINT UNSIGNED NOT NULL DEFAULT 10,
    daily_minute_target SMALLINT UNSIGNED NOT NULL DEFAULT 20,
    updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
        ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (user_id),
    CONSTRAINT fk_learning_study_goals_user
        FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT chk_learning_question_target CHECK (daily_question_target BETWEEN 1 AND 100),
    CONSTRAINT chk_learning_minute_target CHECK (daily_minute_target BETWEEN 5 AND 360)
) ENGINE=InnoDB;

CREATE TABLE learning_daily_activity (
    user_id BIGINT NOT NULL,
    activity_date DATE NOT NULL,
    questions_completed INT UNSIGNED NOT NULL DEFAULT 0,
    seconds_practiced INT UNSIGNED NOT NULL DEFAULT 0,
    quiz_attempts INT UNSIGNED NOT NULL DEFAULT 0,
    updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
        ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (user_id, activity_date),
    KEY idx_learning_activity_date (activity_date),
    CONSTRAINT fk_learning_daily_activity_user
        FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT chk_learning_activity_questions CHECK (questions_completed <= 100000),
    CONSTRAINT chk_learning_activity_seconds CHECK (seconds_practiced <= 86400)
) ENGINE=InnoDB;
