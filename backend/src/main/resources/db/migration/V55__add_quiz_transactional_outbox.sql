-- Save quiz completion events atomically with the quiz attempt; Kafka delivery is asynchronous.
CREATE TABLE quiz_event_outbox (
    id BIGINT NOT NULL AUTO_INCREMENT,
    event_id CHAR(36) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    aggregate_id BIGINT NOT NULL,
    payload JSON NOT NULL,
    attempts INT NOT NULL DEFAULT 0,
    next_attempt_at DATETIME(6) NOT NULL,
    created_at DATETIME(6) NOT NULL,
    published_at DATETIME(6) NULL,
    last_error VARCHAR(1000) NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uk_quiz_event_outbox_event_id (event_id),
    KEY idx_quiz_event_outbox_pending (published_at, next_attempt_at, id)
) ENGINE=InnoDB;
