-- Require a separately reviewed exact source location before learning content can be published.
-- This does not change or publish any existing learning record.
ALTER TABLE learning_content_sources
  ADD COLUMN source_review_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
  ADD COLUMN source_reviewed_by VARCHAR(120) NULL,
  ADD COLUMN source_reviewed_at DATETIME(6) NULL,
  ADD COLUMN source_review_notes TEXT NULL;

CREATE INDEX idx_learning_source_review
  ON learning_content_sources(content_type, content_id, source_review_status);
