CREATE TABLE quiz_sessions (
    id BIGINT NOT NULL AUTO_INCREMENT,
    public_id VARCHAR(36) NOT NULL,
    user_id BIGINT NOT NULL,
    topic_id BIGINT NULL,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    expires_at DATETIME(6) NOT NULL,
    submitted_at DATETIME(6) NULL,
    PRIMARY KEY (id),
    CONSTRAINT uk_quiz_session_public_id UNIQUE (public_id),
    KEY idx_quiz_session_user_expiry (user_id, expires_at),
    CONSTRAINT fk_quiz_session_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT fk_quiz_session_topic FOREIGN KEY (topic_id) REFERENCES topics(id)
) ENGINE=InnoDB;

CREATE TABLE quiz_session_questions (
    session_id BIGINT NOT NULL,
    question_order INT NOT NULL,
    question_id BIGINT NOT NULL,
    PRIMARY KEY (session_id, question_order),
    CONSTRAINT uk_quiz_session_question UNIQUE (session_id, question_id),
    CONSTRAINT fk_quiz_session_question_session FOREIGN KEY (session_id) REFERENCES quiz_sessions(id) ON DELETE CASCADE,
    CONSTRAINT fk_quiz_session_question_question FOREIGN KEY (question_id) REFERENCES questions(id)
) ENGINE=InnoDB;
