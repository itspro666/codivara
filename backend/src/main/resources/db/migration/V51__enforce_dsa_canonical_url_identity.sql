-- Enforce canonical URL identity uniqueness while allowing NULL for link-free original content.
ALTER TABLE dsa_problem_identities
  ADD UNIQUE KEY uk_dsa_problem_canonical_url (canonical_url);
