-- Manual execution observations must never be confused with trusted automated runner results.
-- Existing evidence predates runner provenance and is conservatively classified as manual.
ALTER TABLE learning_code_verifications
  ADD COLUMN evidence_origin VARCHAR(24) NOT NULL DEFAULT 'MANUAL_ATTESTED',
  ADD COLUMN runner_id VARCHAR(120) NULL,
  ADD COLUMN observed_result VARCHAR(20) NULL;

ALTER TABLE learning_code_verifications
  ADD CONSTRAINT chk_code_verification_origin
    CHECK (evidence_origin IN ('MANUAL_ATTESTED', 'TRUSTED_RUNNER')),
  ADD CONSTRAINT chk_code_verification_runner
    CHECK (evidence_origin <> 'TRUSTED_RUNNER' OR (runner_id IS NOT NULL AND runner_id <> '')),
  ADD CONSTRAINT chk_code_verification_observed_result
    CHECK (observed_result IS NULL OR observed_result IN ('PASSED', 'FAILED', 'COMPILE_ERROR', 'TIMED_OUT', 'UNKNOWN'));

UPDATE learning_code_verifications
SET observed_result = CASE
      WHEN execution_status IN ('PASSED', 'FAILED', 'COMPILE_ERROR', 'TIMED_OUT') THEN execution_status
      ELSE 'UNKNOWN'
    END,
    execution_status = 'MANUAL_ATTESTED',
    evidence_origin = 'MANUAL_ATTESTED',
    runner_id = NULL;

UPDATE language_reference_articles a
SET a.code_verification_status = 'MANUAL_ATTESTED'
WHERE EXISTS (
  SELECT 1 FROM learning_code_verifications v
  WHERE v.content_type = 'REFERENCE' AND v.content_id = a.id
);

UPDATE tutorials a
SET a.code_verification_status = 'MANUAL_ATTESTED'
WHERE EXISTS (
  SELECT 1 FROM learning_code_verifications v
  WHERE v.content_type = 'TUTORIAL' AND v.content_id = a.id
);

UPDATE interview_questions a
SET a.code_verification_status = 'MANUAL_ATTESTED'
WHERE EXISTS (
  SELECT 1 FROM learning_code_verifications v
  WHERE v.content_type = 'INTERVIEW' AND v.content_id = a.id
);

-- A pre-migration VERIFIED flag without a corresponding evidence row is not proof of execution.
-- Reset such orphaned code flags to PENDING rather than allowing the old label to imply verification.
UPDATE language_reference_articles a
SET a.code_verification_status = 'PENDING'
WHERE a.code_example IS NOT NULL AND TRIM(a.code_example) <> ''
  AND a.code_verification_status = 'VERIFIED'
  AND NOT EXISTS (
    SELECT 1 FROM learning_code_verifications v
    WHERE v.content_type = 'REFERENCE' AND v.content_id = a.id
  );

UPDATE tutorials a
SET a.code_verification_status = 'PENDING'
WHERE a.code_example IS NOT NULL AND TRIM(a.code_example) <> ''
  AND a.code_verification_status = 'VERIFIED'
  AND NOT EXISTS (
    SELECT 1 FROM learning_code_verifications v
    WHERE v.content_type = 'TUTORIAL' AND v.content_id = a.id
  );

UPDATE interview_questions a
SET a.code_verification_status = 'PENDING'
WHERE a.code_example IS NOT NULL AND TRIM(a.code_example) <> ''
  AND a.code_verification_status = 'VERIFIED'
  AND NOT EXISTS (
    SELECT 1 FROM learning_code_verifications v
    WHERE v.content_type = 'INTERVIEW' AND v.content_id = a.id
  );
