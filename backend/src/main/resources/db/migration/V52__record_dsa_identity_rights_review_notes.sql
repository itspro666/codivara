-- Keep the human rights-review rationale with every registered external identity.
ALTER TABLE dsa_problem_identities
  ADD COLUMN rights_review_notes TEXT NULL AFTER reviewed_at;
