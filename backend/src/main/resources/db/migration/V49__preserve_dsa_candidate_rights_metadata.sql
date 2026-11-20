-- Preserve candidate rights and attribution evidence during metadata-only intake.
-- No exercise content or publication state is changed.
ALTER TABLE dsa_problem_duplicate_reviews
  ADD COLUMN candidate_rights_status VARCHAR(32) NOT NULL DEFAULT 'PENDING' AFTER candidate_fingerprint,
  ADD COLUMN candidate_license_name VARCHAR(180) NULL AFTER candidate_rights_status,
  ADD COLUMN candidate_license_url VARCHAR(1000) NULL AFTER candidate_license_name,
  ADD COLUMN candidate_copyright_holder VARCHAR(240) NULL AFTER candidate_license_url,
  ADD COLUMN candidate_attribution_text TEXT NULL AFTER candidate_copyright_holder,
  ADD COLUMN candidate_permission_reference VARCHAR(500) NULL AFTER candidate_attribution_text;
