CREATE TABLE app_users (
    id BIGINT NOT NULL AUTO_INCREMENT,
    display_name VARCHAR(80) NOT NULL,
    email VARCHAR(190) NOT NULL,
    password_hash VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'USER',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    enabled BIT(1) NOT NULL DEFAULT TRUE,
    PRIMARY KEY (id),
    CONSTRAINT uk_app_users_email UNIQUE (email)
) ENGINE=InnoDB;

CREATE TABLE languages (
    id BIGINT NOT NULL AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(110) NOT NULL,
    description TEXT,
    active BIT(1) NOT NULL DEFAULT TRUE,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_languages_name UNIQUE (name),
    CONSTRAINT uk_languages_slug UNIQUE (slug)
) ENGINE=InnoDB;

CREATE TABLE technologies (
    id BIGINT NOT NULL AUTO_INCREMENT,
    language_id BIGINT NOT NULL,
    name VARCHAR(120) NOT NULL,
    slug VARCHAR(140) NOT NULL,
    description TEXT,
    active BIT(1) NOT NULL DEFAULT TRUE,
    PRIMARY KEY (id),
    CONSTRAINT uk_technology_language_slug UNIQUE (language_id, slug),
    CONSTRAINT fk_technology_language FOREIGN KEY (language_id) REFERENCES languages(id)
) ENGINE=InnoDB;

CREATE TABLE topics (
    id BIGINT NOT NULL AUTO_INCREMENT,
    technology_id BIGINT NOT NULL,
    title VARCHAR(160) NOT NULL,
    slug VARCHAR(180) NOT NULL,
    description TEXT,
    sort_order INT NOT NULL DEFAULT 0,
    active BIT(1) NOT NULL DEFAULT TRUE,
    PRIMARY KEY (id),
    CONSTRAINT uk_topic_technology_slug UNIQUE (technology_id, slug),
    CONSTRAINT fk_topic_technology FOREIGN KEY (technology_id) REFERENCES technologies(id)
) ENGINE=InnoDB;

CREATE TABLE questions (
    id BIGINT NOT NULL AUTO_INCREMENT,
    topic_id BIGINT NOT NULL,
    title VARCHAR(500) NOT NULL,
    difficulty VARCHAR(20) NOT NULL,
    experience_level VARCHAR(30) NOT NULL DEFAULT 'FRESHER',
    question_type VARCHAR(30) NOT NULL DEFAULT 'TEXT',
    short_answer TEXT NOT NULL,
    detailed_answer LONGTEXT NOT NULL,
    code_example LONGTEXT,
    code_language VARCHAR(80),
    real_world_example TEXT,
    common_mistakes TEXT,
    follow_up_questions TEXT,
    official_resources TEXT,
    tags TEXT,
    published BIT(1) NOT NULL DEFAULT TRUE,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    KEY idx_questions_topic_published (topic_id, published),
    KEY idx_questions_difficulty (difficulty),
    CONSTRAINT fk_question_topic FOREIGN KEY (topic_id) REFERENCES topics(id)
) ENGINE=InnoDB;

CREATE TABLE question_options (
    id BIGINT NOT NULL AUTO_INCREMENT,
    question_id BIGINT NOT NULL,
    option_text VARCHAR(700) NOT NULL,
    correct BIT(1) NOT NULL DEFAULT FALSE,
    sort_order INT NOT NULL DEFAULT 0,
    PRIMARY KEY (id),
    KEY idx_options_question (question_id),
    CONSTRAINT fk_option_question FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE question_progress (
    id BIGINT NOT NULL AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    question_id BIGINT NOT NULL,
    status VARCHAR(20) NOT NULL,
    review_count INT NOT NULL DEFAULT 0,
    last_reviewed_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    next_review_at DATETIME(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_progress_user_question UNIQUE (user_id, question_id),
    KEY idx_progress_due (user_id, next_review_at),
    CONSTRAINT fk_progress_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT fk_progress_question FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE bookmarks (
    id BIGINT NOT NULL AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    question_id BIGINT NOT NULL,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    CONSTRAINT uk_bookmark_user_question UNIQUE (user_id, question_id),
    CONSTRAINT fk_bookmark_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT fk_bookmark_question FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE quiz_attempts (
    id BIGINT NOT NULL AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    topic_id BIGINT,
    mode VARCHAR(30) NOT NULL DEFAULT 'QUIZ',
    total_questions INT NOT NULL,
    correct_answers INT NOT NULL,
    score_percent DOUBLE NOT NULL,
    duration_seconds INT NOT NULL DEFAULT 0,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    KEY idx_attempt_user_created (user_id, created_at),
    CONSTRAINT fk_attempt_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT fk_attempt_topic FOREIGN KEY (topic_id) REFERENCES topics(id)
) ENGINE=InnoDB;

CREATE TABLE quiz_attempt_answers (
    id BIGINT NOT NULL AUTO_INCREMENT,
    attempt_id BIGINT NOT NULL,
    question_id BIGINT NOT NULL,
    selected_option_id BIGINT,
    correct BIT(1) NOT NULL DEFAULT FALSE,
    PRIMARY KEY (id),
    KEY idx_attempt_answers_attempt (attempt_id),
    CONSTRAINT fk_attempt_answer_attempt FOREIGN KEY (attempt_id) REFERENCES quiz_attempts(id) ON DELETE CASCADE,
    CONSTRAINT fk_attempt_answer_question FOREIGN KEY (question_id) REFERENCES questions(id),
    CONSTRAINT fk_attempt_answer_option FOREIGN KEY (selected_option_id) REFERENCES question_options(id)
) ENGINE=InnoDB;
