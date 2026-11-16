# Session 1 CI source-traceability gate — V92

## Change

The content-validation CI job now executes `scripts/validate_session1_claim_source_review_v75.py`. The workflow contract validator also fails if this step is removed.

## Why this closes a real gap

V91 documented the author-side claim-to-source review, but the main CI workflow did not run its validator. A future content change could therefore drift from the reviewed catalogue or weaken the 540-record draft-only state without that specific CI gate catching it. V92 makes the existing validator part of the normal hosted content-validation job.

## Local verification

- V75 validator: PASS — 15 tracks, 180/180 reference topics, 867 mapped claims, 524 topic-specific source entries, 540/540 learning records DRAFT and NOT_PUBLISHED, zero errors.
- CI workflow contract validator: PASS — 9/9; all 56 referenced Python scripts exist; the V75 gate is required.
- Python syntax compilation for the updated CI contract validator: PASS.

## Limits

This does not claim a GitHub-hosted run has occurred. It does not body-verify the 417 mapped-but-not-body-verified source entries, perform independent editorial/legal review, or authorize publication. All 540 records remain unpublished and all judge candidates remain unapproved.

## Completion discipline

V92 is a targeted CI enforcement correction, not a reopening of Session 1 feature development. Do not create additional checkpoints for cosmetic changes or rerun already-passed checks without a relevant code change or new environment evidence. The remaining work is execution of the explicitly listed external acceptance gates, not further static-check churn.
