#!/usr/bin/env python3
"""Static contract checks for Codivara's account-scoped study goals and streaks."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks = []

def require(label: str, condition: bool) -> None:
    checks.append((label, bool(condition)))

migration = ROOT / "backend/src/main/resources/db/migration/V34__add_learning_goals_and_daily_activity.sql"
service = ROOT / "backend/src/main/java/com/backendatlas/learning/StudyPlanService.java"
controller = ROOT / "backend/src/main/java/com/backendatlas/learning/StudyPlanController.java"
learning = ROOT / "backend/src/main/java/com/backendatlas/learning/LearningService.java"
page = ROOT / "frontend/src/pages/StudyPlanPage.tsx"
app = ROOT / "frontend/src/App.tsx"
nav = ROOT / "frontend/src/components/AppLayout.tsx"
test = ROOT / "backend/src/test/java/com/backendatlas/learning/StudyPlanServiceStreakTest.java"
ci = ROOT / ".github/workflows/ci.yml"

for label, path in [("V34 migration exists", migration), ("Study plan service exists", service),
                    ("Study plan controller exists", controller), ("Study plan frontend exists", page),
                    ("Streak unit tests exist", test)]:
    require(label, path.is_file())

if migration.exists():
    sql = migration.read_text(encoding="utf-8")
    require("Activity data is account-owned and cascades on account deletion", "user_id BIGINT NOT NULL" in sql and "ON DELETE CASCADE" in sql)
    require("Daily activity has one row per user and date", "PRIMARY KEY (user_id, activity_date)" in sql)
    require("Practice duration is stored in bounded seconds", "seconds_practiced" in sql and "86400" in sql)
    require("Question goal has a database constraint", "daily_question_target BETWEEN 1 AND 100" in sql)
    require("Minute goal has a database constraint", "daily_minute_target BETWEEN 5 AND 360" in sql)
if service.exists():
    src = service.read_text(encoding="utf-8")
    require("Concurrent same-day activity uses atomic upsert", "ON DUPLICATE KEY UPDATE" in src)
    require("Streak supports an activity-free current day", "calculateStreaks" in src and "today.minusDays(1)" in src)
    require("Longest streak calculation sorts unique activity dates", "new TreeSet<>(dates)" in src)
    require("Study-plan reads are scoped to the authenticated account", "currentUser.requireUser()" in src)
    require("Question goal is validated at the API boundary", "@Min(1) @Max(100)" in (ROOT / "backend/src/main/java/com/backendatlas/learning/StudyPlanDtos.java").read_text(encoding="utf-8"))
if learning.exists():
    src = learning.read_text(encoding="utf-8")
    require("Quiz completion updates daily activity", "studyPlanService.recordQuiz" in src)
if controller.exists():
    src = controller.read_text(encoding="utf-8")
    require("Summary and goal update endpoints are exposed", "@GetMapping" in src and "@PutMapping(\"/goal\")" in src)
if page.exists():
    src = page.read_text(encoding="utf-8")
    require("Frontend loads and saves study plan", "/learning/study-plan" in src and "/learning/study-plan/goal" in src)
    require("Frontend renders activity heatmap and streak", "recentActivity.map" in src and "currentStreak" in src)
if app.exists():
    require("Study plan route is registered", "path=\"study-plan\"" in app.read_text(encoding="utf-8"))
if nav.exists():
    require("Study plan is in primary navigation", "Study plan & streaks" in nav.read_text(encoding="utf-8"))
if test.exists():
    src = test.read_text(encoding="utf-8")
    require("Streak logic has four deterministic unit cases", src.count("@Test") >= 4)
if ci.exists():
    require("Study plan contract validation runs in CI", "validate_study_plan.py" in ci.read_text(encoding="utf-8"))

failed = [label for label, ok in checks if not ok]
for label, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'} {label}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} study-plan checks passed")
if failed:
    raise SystemExit(1)
