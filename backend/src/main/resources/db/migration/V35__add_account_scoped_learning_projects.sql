-- Learner-owned portfolio projects and milestones.
CREATE TABLE learning_projects (
    id BIGINT NOT NULL AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    title VARCHAR(120) NOT NULL,
    technology VARCHAR(80) NOT NULL,
    description VARCHAR(1000) NULL,
    repository_url VARCHAR(500) NULL,
    target_date DATE NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PLANNED',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id),
    KEY idx_learning_projects_user_updated (user_id, updated_at),
    CONSTRAINT fk_learning_projects_user FOREIGN KEY (user_id) REFERENCES app_users(id) ON DELETE CASCADE,
    CONSTRAINT chk_learning_projects_status CHECK (status IN ('PLANNED','IN_PROGRESS','COMPLETED','ON_HOLD'))
) ENGINE=InnoDB;

CREATE TABLE learning_project_milestones (
    id BIGINT NOT NULL AUTO_INCREMENT,
    project_id BIGINT NOT NULL,
    title VARCHAR(160) NOT NULL,
    notes VARCHAR(1000) NULL,
    sort_order INT NOT NULL DEFAULT 0,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    completed_at DATETIME(6) NULL,
    PRIMARY KEY (id),
    KEY idx_project_milestones_order (project_id, sort_order, id),
    CONSTRAINT fk_project_milestones_project FOREIGN KEY (project_id) REFERENCES learning_projects(id) ON DELETE CASCADE
) ENGINE=InnoDB;
