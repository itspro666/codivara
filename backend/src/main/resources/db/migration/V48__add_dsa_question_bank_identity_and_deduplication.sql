-- Additive DSA Arena identity, provenance, import-audit and duplicate-review foundation.
-- Existing exercises and user data are preserved. No content is imported or published by this migration.
-- External identities and content fingerprints are unique at the database layer so concurrent/retried imports cannot duplicate them.

CREATE TABLE dsa_problem_identities (
  id BIGINT NOT NULL AUTO_INCREMENT,
  exercise_id BIGINT NOT NULL,
  source_platform VARCHAR(80) NOT NULL,
  external_problem_id VARCHAR(180) NOT NULL,
  canonical_url VARCHAR(1000) NULL,
  rights_status VARCHAR(32) NOT NULL DEFAULT 'PENDING',
  license_name VARCHAR(180) NULL,
  license_url VARCHAR(1000) NULL,
  copyright_holder VARCHAR(240) NULL,
  attribution_text TEXT NULL,
  permission_reference VARCHAR(500) NULL,
  reviewed_by BIGINT NULL,
  reviewed_at DATETIME(6) NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_problem_source_identity (source_platform, external_problem_id),
  KEY idx_dsa_problem_identity_exercise (exercise_id),
  KEY idx_dsa_problem_identity_rights (rights_status),
  CONSTRAINT fk_dsa_problem_identity_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id) ON DELETE CASCADE,
  CONSTRAINT fk_dsa_problem_identity_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE dsa_problem_fingerprints (
  id BIGINT NOT NULL AUTO_INCREMENT,
  exercise_id BIGINT NOT NULL,
  fingerprint_type VARCHAR(32) NOT NULL,
  fingerprint_sha256 CHAR(64) NOT NULL,
  normalization_version VARCHAR(32) NOT NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_problem_fingerprint (fingerprint_type, fingerprint_sha256),
  KEY idx_dsa_problem_fingerprint_exercise (exercise_id),
  CONSTRAINT fk_dsa_problem_fingerprint_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE dsa_problem_duplicate_reviews (
  id BIGINT NOT NULL AUTO_INCREMENT,
  batch_key VARCHAR(120) NULL,
  candidate_key CHAR(64) NOT NULL,
  candidate_title VARCHAR(240) NOT NULL,
  candidate_source VARCHAR(80) NULL,
  candidate_external_id VARCHAR(180) NULL,
  candidate_url VARCHAR(1000) NULL,
  candidate_topic_slug VARCHAR(140) NULL,
  candidate_difficulty VARCHAR(20) NULL,
  candidate_fingerprint CHAR(64) NULL,
  matched_exercise_id BIGINT NULL,
  match_reason VARCHAR(40) NOT NULL,
  review_status VARCHAR(24) NOT NULL DEFAULT 'PENDING',
  review_notes TEXT NULL,
  reviewed_by BIGINT NULL,
  reviewed_at DATETIME(6) NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_duplicate_candidate_key (candidate_key),
  KEY idx_dsa_duplicate_review_status (review_status, created_at),
  KEY idx_dsa_duplicate_matched_exercise (matched_exercise_id),
  CONSTRAINT fk_dsa_duplicate_matched_exercise FOREIGN KEY (matched_exercise_id) REFERENCES dsa_exercises(id) ON DELETE SET NULL,
  CONSTRAINT fk_dsa_duplicate_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE dsa_problem_import_batches (
  id BIGINT NOT NULL AUTO_INCREMENT,
  batch_key VARCHAR(120) NOT NULL,
  source_description VARCHAR(240) NOT NULL,
  batch_status VARCHAR(24) NOT NULL DEFAULT 'DRY_RUN',
  input_count INT NOT NULL DEFAULT 0,
  inserted_count INT NOT NULL DEFAULT 0,
  skipped_count INT NOT NULL DEFAULT 0,
  duplicate_count INT NOT NULL DEFAULT 0,
  rejected_count INT NOT NULL DEFAULT 0,
  summary_json JSON NULL,
  started_by BIGINT NULL,
  started_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  completed_at DATETIME(6) NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_problem_import_batch_key (batch_key),
  KEY idx_dsa_problem_import_batch_status (batch_status, started_at),
  CONSTRAINT fk_dsa_problem_import_batch_user FOREIGN KEY (started_by) REFERENCES app_users(id) ON DELETE SET NULL
) ENGINE=InnoDB;
