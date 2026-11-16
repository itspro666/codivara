-- Private learner interview planning and reflection journal.
CREATE TABLE personal_interview_sessions (
    id BIGINT NOT NULL AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    role_title VARCHAR(120) NOT NULL,
    company_name VARCHAR(120) NULL,
    scheduled_at DATETIME(6) NOT NULL,
    interview_type VARCHAR(24) NOT NULL,
    status VARCHAR(16) NOT NULL DEFAULT 'PLANNED',
    confidence_rating TINYINT NULL,
    outcome VARCHAR(80) NULL,
    topics_covered VARCHAR(1200) NULL,
    preparation_notes VARCHAR(4000) NULL,
    reflection_notes VARCHAR(4000) NULL,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    KEY idx_interview_journal_user_schedule (user_id, status, scheduled_at),
    KEY idx_interview_journal_user_updated (user_id, updated_at),
    CONSTRAINT fk_interview_journal_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT chk_interview_journal_type CHECK (interview_type IN ('TECHNICAL','DSA','HR','SYSTEM_DESIGN','MIXED')),
    CONSTRAINT chk_interview_journal_status CHECK (status IN ('PLANNED','COMPLETED','CANCELLED')),
    CONSTRAINT chk_interview_journal_confidence CHECK (confidence_rating IS NULL OR confidence_rating BETWEEN 1 AND 5)
) ENGINE=InnoDB;
