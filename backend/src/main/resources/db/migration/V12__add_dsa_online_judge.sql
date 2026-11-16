-- Additive DSA judge schema. No submitted source code or hidden test output is retained.
-- A judge config is DRAFT until an administrator reviews its input/output contract and approved tests.
CREATE TABLE dsa_exercise_judge_configs (
  id BIGINT NOT NULL AUTO_INCREMENT,
  exercise_id BIGINT NOT NULL,
  input_contract TEXT NOT NULL,
  output_contract TEXT NOT NULL,
  supported_languages JSON NOT NULL,
  time_limit_ms INT NOT NULL DEFAULT 2000,
  memory_limit_mb INT NOT NULL DEFAULT 128,
  status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
  review_notes TEXT,
  reviewed_by BIGINT NULL,
  reviewed_at DATETIME(6) NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_judge_config_exercise (exercise_id),
  KEY idx_dsa_judge_config_status (status),
  CONSTRAINT fk_dsa_judge_config_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id),
  CONSTRAINT fk_dsa_judge_config_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE dsa_exercise_test_cases (
  id BIGINT NOT NULL AUTO_INCREMENT,
  exercise_id BIGINT NOT NULL,
  title VARCHAR(180) NOT NULL,
  stdin_data LONGTEXT NOT NULL,
  expected_stdout LONGTEXT NOT NULL,
  is_hidden BOOLEAN NOT NULL DEFAULT FALSE,
  sort_order INT NOT NULL DEFAULT 0,
  status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
  review_notes TEXT,
  reviewed_by BIGINT NULL,
  reviewed_at DATETIME(6) NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  KEY idx_dsa_test_case_exercise (exercise_id, status, sort_order),
  CONSTRAINT fk_dsa_test_case_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id),
  CONSTRAINT fk_dsa_test_case_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE dsa_code_submissions (
  id BIGINT NOT NULL AUTO_INCREMENT,
  public_id CHAR(36) NOT NULL,
  user_id BIGINT NOT NULL,
  exercise_id BIGINT NOT NULL,
  language_slug VARCHAR(24) NOT NULL,
  code_sha256 CHAR(64) NOT NULL,
  verdict VARCHAR(32) NOT NULL DEFAULT 'RUNNING',
  compiler_message TEXT NULL,
  total_test_cases INT NOT NULL DEFAULT 0,
  passed_test_cases INT NOT NULL DEFAULT 0,
  visible_test_cases INT NOT NULL DEFAULT 0,
  visible_passed_test_cases INT NOT NULL DEFAULT 0,
  total_execution_time_ms INT NOT NULL DEFAULT 0,
  peak_memory_mb DECIMAL(8,2) NULL,
  submitted_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  finished_at DATETIME(6) NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_submission_public_id (public_id),
  KEY idx_dsa_submission_user_exercise (user_id, exercise_id, submitted_at),
  KEY idx_dsa_submission_retention (submitted_at),
  CONSTRAINT fk_dsa_submission_user FOREIGN KEY (user_id) REFERENCES app_users(id),
  CONSTRAINT fk_dsa_submission_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id)
) ENGINE=InnoDB;

CREATE TABLE dsa_code_submission_test_results (
  id BIGINT NOT NULL AUTO_INCREMENT,
  submission_id BIGINT NOT NULL,
  test_case_id BIGINT NOT NULL,
  test_case_title VARCHAR(180) NOT NULL,
  verdict VARCHAR(32) NOT NULL,
  execution_time_ms INT NULL,
  memory_mb DECIMAL(8,2) NULL,
  actual_stdout LONGTEXT NULL,
  failure_message VARCHAR(500) NULL,
  is_hidden BOOLEAN NOT NULL DEFAULT FALSE,
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_submission_test_case (submission_id, test_case_id),
  KEY idx_dsa_submission_result_case (test_case_id),
  CONSTRAINT fk_dsa_result_submission FOREIGN KEY (submission_id) REFERENCES dsa_code_submissions(id) ON DELETE CASCADE,
  CONSTRAINT fk_dsa_result_test_case FOREIGN KEY (test_case_id) REFERENCES dsa_exercise_test_cases(id)
) ENGINE=InnoDB;
