-- Add explicit semantic identity for algorithmic intent, I/O behavior, constraints and solution pattern.
-- Existing exercise content is not read, rewritten, fingerprinted or published by this migration.
ALTER TABLE dsa_problem_duplicate_reviews
  ADD COLUMN candidate_algorithmic_intent VARCHAR(300) NULL AFTER candidate_permission_reference,
  ADD COLUMN candidate_input_output_signature VARCHAR(300) NULL AFTER candidate_algorithmic_intent,
  ADD COLUMN candidate_constraints_signature VARCHAR(300) NULL AFTER candidate_input_output_signature,
  ADD COLUMN candidate_solution_pattern VARCHAR(120) NULL AFTER candidate_constraints_signature,
  ADD COLUMN candidate_semantic_sha256 CHAR(64) NULL AFTER candidate_solution_pattern;

CREATE TABLE dsa_problem_semantic_signatures (
  id BIGINT NOT NULL AUTO_INCREMENT,
  exercise_id BIGINT NOT NULL,
  algorithmic_intent VARCHAR(300) NOT NULL,
  input_output_signature VARCHAR(300) NOT NULL,
  constraints_signature VARCHAR(300) NOT NULL,
  solution_pattern VARCHAR(120) NOT NULL,
  semantic_sha256 CHAR(64) NOT NULL,
  normalization_version VARCHAR(32) NOT NULL DEFAULT 'semantic-v1',
  reviewed_by BIGINT NOT NULL,
  reviewed_at DATETIME(6) NOT NULL,
  review_notes TEXT NOT NULL,
  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id),
  UNIQUE KEY uk_dsa_problem_semantic_sha256 (semantic_sha256),
  UNIQUE KEY uk_dsa_problem_semantic_exercise (exercise_id),
  CONSTRAINT fk_dsa_problem_semantic_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id) ON DELETE CASCADE,
  CONSTRAINT fk_dsa_problem_semantic_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id)
) ENGINE=InnoDB;
