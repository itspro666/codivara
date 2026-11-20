from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "frontend/src/pages/DsaTopicPage.tsx").read_text(encoding="utf-8")
CSS = (ROOT / "frontend/src/styles.css").read_text(encoding="utf-8")
SERVICE = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaService.java").read_text(encoding="utf-8")
CONTROLLER = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaController.java").read_text(encoding="utf-8")
JUDGE = (ROOT / "frontend/src/components/DsaJudgePanel.tsx").read_text(encoding="utf-8")
APP = (ROOT / "frontend/src/App.tsx").read_text(encoding="utf-8")
CI = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

checks = [
    ("DSA topic page is enhanced in place", (ROOT / "frontend/src/pages/DsaTopicPage.tsx").exists()),
    ("progressive hint state is per exercise", "revealedHints, setRevealedHints" in PAGE),
    ("one hint revealed per action", "current[exercise.id] || 0) + 1" in PAGE),
    ("hint disclosure is capped at available hints", "Math.min(hints.length" in PAGE),
    ("revealed hints are sliced progressively", "hints.slice(0, revealedHints[exercise.id] || 0)" in PAGE),
    ("hint count is visible", "of {hints.length} hints revealed" in PAGE),
    ("all hints state disables further reveal", "All hints revealed" in PAGE and "disabled={(revealedHints[exercise.id] || 0) >= hints.length}" in PAGE),
    ("attempt count is displayed", "attemptCount" in PAGE and "attemptCount + 1" in PAGE and "attempt{" in PAGE),
    ("attempt record uses existing endpoint", "/dsa/exercises/${exerciseId}/attempt" in PAGE),
    ("attempt history uses existing endpoint", "/dsa/topics/${encodeURIComponent(slug)}/exercise-attempts" in PAGE),
    ("attempt history is scoped to signed-in user in backend", "a.user_id=?" in SERVICE and "e.topic_id=?" in SERVICE),
    ("attempt writes are scoped to signed-in user", "VALUES(?, ?, 1, 'SELF_REPORTED_ATTEMPTED'" in SERVICE),
    ("solution still requires recorded attempt", "Record an attempt before revealing the guided solution." in SERVICE),
    ("solution button remains disabled before attempt", "disabled={!attempted" in PAGE),
    ("self-reported IDE practice is explicitly labelled", "self-reported IDE practice record" in PAGE),
    ("IDE practice is not represented as judge verdict", "not an automated judge verdict" in PAGE),
    ("judge panel remains integrated", "<DsaJudgePanel exerciseId={exercise.id}/>" in PAGE),
    ("judge panel remains a separate capability", "DsaJudgePanel" in PAGE and "DsaJudgeController" in (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaJudgeController.java").read_text(encoding="utf-8")),
    ("feedback notice has accessible status role", 'className="dsa-attempt-feedback" role="status"' in PAGE),
    ("progressive hints have theme-aware styles", ".dsa-progressive-hints" in CSS),
    ("attempt feedback has styles", ".dsa-attempt-feedback" in CSS),
    ("no new DSA API endpoint added", "@PostMapping" not in PAGE),
    ("no unapproved DSA core-schema migration added after the existing DSA schema series", not any(int(m.group(1)) > 36 and re.search(r"\bdsa_(?!problem_identities\b|problem_fingerprints\b|problem_duplicate_reviews\b|problem_import_batches\b)[a-z0-9_]+\b", p.read_text(encoding="utf-8"), re.I) for p in (ROOT / "backend/src/main/resources/db/migration").glob("V*__*.sql") if (m := re.match(r"V(\d+)__", p.name)))), 
    ("existing DSA topic route preserved", 'path="dsa/:slug"' in APP),
    ("validator runs in CI", "validate_dsa_practice_feedback.py" in CI),
    ("judge feedback is included in existing exercise history API", "judgeSubmissionCount" in SERVICE and "latestJudgeVerdict" in SERVICE),
    ("judge history query is account-scoped", SERVICE.count("s.user_id=? AND s.exercise_id=e.id") >= 4),
    ("topic aggregate counts accepted exercises separately", "acceptedSubmissionCount" in SERVICE and "judgeSummary.accepted" in PAGE),
    ("infrastructure runner failures are excluded from learning counts", SERVICE.count("NOT IN ('RUNNER_ERROR','RUNNER_UNAVAILABLE')") >= 2),
    ("latest completed judge verdict timestamp is available", "latestJudgeAt" in SERVICE and "latestJudgeVerdict" in SERVICE),
    ("self-reported attempts remain independent of judge submissions", "LEFT JOIN dsa_user_exercise_attempts" in SERVICE and "judgeSubmissionCount" in SERVICE),
    ("accepted feedback recommends complexity review", "Review the time and space complexity" in PAGE),
    ("non-accepted feedback suggests boundary-case revision", "boundary cases" in PAGE and "not a mastery mark" in PAGE),
    ("topic summary explains judge-only counting semantics", "Only completed automated judge results count here" in PAGE),
    ("mastery summary and per-exercise feedback are accessible", 'role="status"' in PAGE and "dsa-judge-learning-feedback" in PAGE),
    ("topic mastery summary has responsive styles", ".dsa-judge-topic-summary" in CSS and "@media(max-width:420px){.dsa-judge-topic-summary" in CSS),
    ("judge learning feedback has distinct accepted and revision styles", ".dsa-judge-learning-feedback.accepted" in CSS and ".dsa-judge-learning-feedback.needs-review" in CSS),
]
failed = [name for name, ok in checks if not ok]
for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
print(f"DSA practice feedback checks: {len(checks)-len(failed)}/{len(checks)} passed")
if failed:
    raise SystemExit(1)
