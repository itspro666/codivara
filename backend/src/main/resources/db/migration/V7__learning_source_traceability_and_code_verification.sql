-- Source traceability and code-verification evidence for Codivara learning content.
-- Additive only; existing records and migrations are preserved.
ALTER TABLE learning_content_sources
  ADD COLUMN source_section_hint VARCHAR(500) NULL,
  ADD COLUMN source_version VARCHAR(160) NULL,
  ADD COLUMN licence_notes TEXT NULL;

CREATE TABLE learning_code_verifications (
  id BIGINT NOT NULL AUTO_INCREMENT,
  content_type VARCHAR(30) NOT NULL,
  content_id BIGINT NOT NULL,
  code_sha256 CHAR(64) NOT NULL,
  expected_output_sha256 CHAR(64) NULL,
  observed_output_sha256 CHAR(64) NOT NULL,
  toolchain_name VARCHAR(160) NOT NULL,
  toolchain_version VARCHAR(160) NOT NULL,
  execution_command VARCHAR(1000) NOT NULL,
  standard_output LONGTEXT NULL,
  standard_error LONGTEXT NULL,
  exit_code INT NULL,
  execution_status VARCHAR(20) NOT NULL,
  environment_label VARCHAR(240) NULL,
  executed_at DATETIME(6) NOT NULL,
  reviewer_label VARCHAR(120) NULL,
  reviewer_notes TEXT NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  KEY idx_code_verification_content (content_type, content_id, executed_at),
  KEY idx_code_verification_hash (code_sha256)
) ENGINE=InnoDB;

ALTER TABLE language_reference_articles ADD COLUMN code_sha256 CHAR(64) NULL;
ALTER TABLE tutorials ADD COLUMN code_sha256 CHAR(64) NULL;
ALTER TABLE interview_questions ADD COLUMN code_sha256 CHAR(64) NULL;
ALTER TABLE language_reference_articles ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;
ALTER TABLE tutorials ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;
ALTER TABLE interview_questions ADD COLUMN reviewed_by VARCHAR(120) NULL, ADD COLUMN reviewed_at DATETIME(6) NULL, ADD COLUMN review_notes TEXT NULL;
