from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "frontend/src/pages/InterviewReadinessPage.tsx").read_text(encoding="utf-8")
API = (ROOT / "frontend/src/lib/api.ts").read_text(encoding="utf-8")
APP = (ROOT / "frontend/src/App.tsx").read_text(encoding="utf-8")
NAV = (ROOT / "frontend/src/components/AppLayout.tsx").read_text(encoding="utf-8")
CSS = (ROOT / "frontend/src/styles.css").read_text(encoding="utf-8")
DASH = (ROOT / "frontend/src/pages/DashboardPage.tsx").read_text(encoding="utf-8")
LEARNING = (ROOT / "backend/src/main/java/com/backendatlas/learning/LearningController.java").read_text(encoding="utf-8")
INTERVIEW = (ROOT / "backend/src/main/java/com/backendatlas/learning/InterviewJournalController.java").read_text(encoding="utf-8")
DSA = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaController.java").read_text(encoding="utf-8")
CI = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

checks = [
    ("readiness page exists", (ROOT / "frontend/src/pages/InterviewReadinessPage.tsx").exists()),
    ("authenticated route registered", 'path="interview-readiness"' in APP),
    ("route imports readiness page", "InterviewReadinessPage" in APP),
    ("navigation item exists", "'/interview-readiness'" in NAV),
    ("navigation title exists", "'/interview-readiness': 'Interview readiness'" in NAV),
    ("dashboard shortcut exists", "/interview-readiness" in DASH),
    ("dashboard endpoint used", "'/learning/dashboard'" in PAGE),
    ("progress summary endpoint used", "'/learning/progress/summary'" in PAGE),
    ("recommendations endpoint used", "'/learning/recommendations?limit=5'" in PAGE),
    ("interview summary endpoint used", "'/learning/interview-journal/summary'" in PAGE),
    ("DSA progress endpoint used", "'/dsa/progress'" in PAGE),
    ("quiz history endpoint used", "'/learning/quiz-history'" in PAGE),
    ("dashboard endpoint exists in backend", '@GetMapping("/dashboard")' in LEARNING),
    ("progress summary endpoint exists in backend", '@GetMapping("/progress/summary")' in LEARNING),
    ("quiz history endpoint exists in backend", '@GetMapping("/quiz-history")' in LEARNING),
    ("interview summary endpoint exists in backend", '@GetMapping("/summary")' in INTERVIEW),
    ("DSA progress endpoint exists in backend", '@GetMapping("/progress")' in DSA),
    ("partial failures handled", "Promise.allSettled" in PAGE),
    ("no-data dimensions excluded from average", "filter((score): score is number => score !== null)" in PAGE),
    ("mastery denominator uses tracked statuses", "progress?.gotIt" in PAGE and "progress?.learning" in PAGE and "progress?.review" in PAGE),
    ("quiz baseline guarded by attempt count", "dashboard.quizAttempts > 0" in PAGE),
    ("DSA follow-through explicitly labelled", "DSA follow-through" in PAGE),
    ("confidence scaled from 1–5", "averageConfidence / 5 * 100" in PAGE),
    ("readiness disclaimer present", "not a hiring prediction" in PAGE),
    ("recommendation next actions linked", "/recommendations" in PAGE),
    ("interview journal linked", "/interview-journal" in PAGE),
    ("responsive readiness styling exists", "readiness-metric-grid" in CSS),
    ("CI invokes readiness validator", "validate_interview_readiness.py" in CI),
]
failed = [label for label, ok in checks if not ok]
for label, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {label}")
print(f"Interview readiness checks: {len(checks)-len(failed)}/{len(checks)} passed")
if failed:
    raise SystemExit(1)
