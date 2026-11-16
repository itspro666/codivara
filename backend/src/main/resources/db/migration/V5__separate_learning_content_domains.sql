-- Separate learning domains: language reference, tutorials and interview preparation.
-- Existing question-bank tables remain untouched for backward compatibility.
CREATE TABLE language_curricula (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    version_label VARCHAR(80) NOT NULL,
    overview LONGTEXT NOT NULL,
    audience VARCHAR(500),
    official_docs_url VARCHAR(500),
    status VARCHAR(20) NOT NULL DEFAULT 'PUBLISHED',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_curriculum_language UNIQUE (language_id),
    CONSTRAINT fk_curriculum_language FOREIGN KEY (language_id) REFERENCES languages(id)
) ENGINE=InnoDB;

CREATE TABLE language_topics (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    parent_id BIGINT NULL,
    title VARCHAR(180) NOT NULL,
    slug VARCHAR(200) NOT NULL,
    description TEXT,
    learning_level VARCHAR(20) NOT NULL DEFAULT 'BEGINNER',
    sort_order INT NOT NULL DEFAULT 0,
    status VARCHAR(20) NOT NULL DEFAULT 'PUBLISHED',
    PRIMARY KEY (id),
    CONSTRAINT uk_language_topic_slug UNIQUE (language_id, slug),
    CONSTRAINT fk_language_topic_language FOREIGN KEY (language_id) REFERENCES languages(id),
    CONSTRAINT fk_language_topic_parent FOREIGN KEY (parent_id) REFERENCES language_topics(id),
    KEY idx_language_topics_order (language_id, sort_order)
) ENGINE=InnoDB;

CREATE TABLE language_reference_articles (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    topic_id BIGINT NOT NULL,
    title VARCHAR(240) NOT NULL,
    slug VARCHAR(260) NOT NULL,
    summary TEXT,
    content_markdown LONGTEXT NOT NULL,
    code_language VARCHAR(80),
    language_version VARCHAR(80),
    code_example LONGTEXT,
    expected_output LONGTEXT,
    explanation LONGTEXT,
    common_mistakes LONGTEXT,
    best_practices LONGTEXT,
    official_source_url VARCHAR(500),
    review_status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    code_verification_status VARCHAR(20) NOT NULL DEFAULT 'NOT_APPLICABLE',
    status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_reference_slug UNIQUE (language_id, slug),
    CONSTRAINT fk_reference_language FOREIGN KEY (language_id) REFERENCES languages(id),
    CONSTRAINT fk_reference_topic FOREIGN KEY (topic_id) REFERENCES language_topics(id),
    KEY idx_reference_publish (language_id, status)
) ENGINE=InnoDB;

CREATE TABLE tutorials (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    topic_id BIGINT NULL,
    title VARCHAR(240) NOT NULL,
    slug VARCHAR(260) NOT NULL,
    summary TEXT,
    difficulty VARCHAR(20) NOT NULL DEFAULT 'BEGINNER',
    estimated_minutes INT NOT NULL DEFAULT 10,
    prerequisites TEXT,
    content_markdown LONGTEXT NOT NULL,
    code_language VARCHAR(80),
    language_version VARCHAR(80),
    code_example LONGTEXT,
    expected_output LONGTEXT,
    walkthrough LONGTEXT,
    project_exercise LONGTEXT,
    official_source_url VARCHAR(500),
    review_status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    code_verification_status VARCHAR(20) NOT NULL DEFAULT 'NOT_APPLICABLE',
    status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_tutorial_slug UNIQUE (language_id, slug),
    CONSTRAINT fk_tutorial_language FOREIGN KEY (language_id) REFERENCES languages(id),
    CONSTRAINT fk_tutorial_topic FOREIGN KEY (topic_id) REFERENCES language_topics(id),
    KEY idx_tutorial_publish (language_id, status, difficulty)
) ENGINE=InnoDB;

CREATE TABLE interview_questions (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    topic_id BIGINT NULL,
    title VARCHAR(300) NOT NULL,
    slug VARCHAR(320) NOT NULL,
    question_text LONGTEXT NOT NULL,
    short_answer TEXT NOT NULL,
    detailed_answer LONGTEXT NOT NULL,
    difficulty VARCHAR(20) NOT NULL DEFAULT 'INTERMEDIATE',
    experience_level VARCHAR(30) NOT NULL DEFAULT 'FRESHER',
    code_language VARCHAR(80),
    language_version VARCHAR(80),
    code_example LONGTEXT,
    expected_output LONGTEXT,
    follow_up_questions LONGTEXT,
    interviewer_intent TEXT,
    official_source_url VARCHAR(500),
    review_status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    code_verification_status VARCHAR(20) NOT NULL DEFAULT 'NOT_APPLICABLE',
    status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_interview_slug UNIQUE (language_id, slug),
    CONSTRAINT fk_interview_language FOREIGN KEY (language_id) REFERENCES languages(id),
    CONSTRAINT fk_interview_topic FOREIGN KEY (topic_id) REFERENCES language_topics(id),
    KEY idx_interview_filter (language_id, status, difficulty, experience_level)
) ENGINE=InnoDB;

CREATE TABLE learning_content_sources (
    id BIGINT NOT NULL AUTO_INCREMENT,
    content_type VARCHAR(30) NOT NULL,
    content_id BIGINT NOT NULL,
    source_title VARCHAR(240) NOT NULL,
    source_url VARCHAR(1000) NOT NULL,
    source_kind VARCHAR(30) NOT NULL DEFAULT 'OFFICIAL_DOCUMENTATION',
    accessed_on DATE,
    notes TEXT,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    KEY idx_learning_source_content (content_type, content_id)
) ENGINE=InnoDB;

CREATE TABLE learning_content_links (
    id BIGINT NOT NULL AUTO_INCREMENT,
    source_type VARCHAR(30) NOT NULL,
    source_id BIGINT NOT NULL,
    target_type VARCHAR(30) NOT NULL,
    target_id BIGINT NOT NULL,
    relationship VARCHAR(40) NOT NULL DEFAULT 'RELATED',
    PRIMARY KEY (id),
    CONSTRAINT uk_learning_content_link UNIQUE (source_type, source_id, target_type, target_id, relationship),
    KEY idx_content_link_source (source_type, source_id),
    KEY idx_content_link_target (target_type, target_id)
) ENGINE=InnoDB;

