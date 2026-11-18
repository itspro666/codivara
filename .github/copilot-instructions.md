# Codivara repository instructions

At the start of every Copilot task, read `docs/PRODUCTION_READINESS_MASTER_CHECKLIST.md` and follow the root `AGENTS.md`. Do not wait for the user to repeat this instruction.

Before finishing work, update the master checklist automatically for every requirement completed, partially changed or blocked. Mark an item complete only with verifiable evidence and include the date plus commit/CI/test/approval reference. Do not leave completed work unmarked or make the user ask.

Fetch current branch/CI state before choosing work; continue the first eligible open checklist item and avoid repeating completed work. Follow all safeguards in `AGENTS.md`, especially the absolute prohibition on accessing any `.env` file, no unauthorized main/PR actions, unpublished draft content, and keeping the code runner/judge disabled until live security certification and explicit administrator approval.
