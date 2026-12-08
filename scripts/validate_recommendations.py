#!/usr/bin/env python3
"""Static contract checks for account-scoped adaptive learning recommendations."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks: list[tuple[str, bool]] = []

def require(label: str, condition: bool) -> None:
    checks.append((label, bool(condition)))

service = ROOT / "backend/src/main/java/com/backendatlas/learning/AdaptiveRecommendationService.java"
policy = ROOT / "backend/src/main/java/com/backendatlas/learning/RecommendationPolicy.java"
controller = ROOT / "backend/src/main/java/com/backendatlas/learning/RecommendationController.java"
dto = ROOT / "backend/src/main/java/com/backendatlas/learning/AdaptiveRecommendationDtos.java"
progress_repo = ROOT / "backend/src/main/java/com/backendatlas/learning/QuestionProgressRepository.java"
attempt_repo = ROOT / "backend/src/main/java/com/backendatlas/learning/QuizAttemptRepository.java"
question_repo = ROOT / "backend/src/main/java/com/backendatlas/question/QuestionRepository.java"
topic_repo = ROOT / "backend/src/main/java/com/backendatlas/catalog/TopicRepository.java"
test = ROOT / "backend/src/test/java/com/backendatlas/learning/RecommendationPolicyTest.java"
page = ROOT / "frontend/src/pages/RecommendationsPage.tsx"
dashboard = ROOT / "frontend/src/pages/DashboardPage.tsx"
practice = ROOT / "frontend/src/pages/PracticePage.tsx"
revision = ROOT / "frontend/src/pages/RevisionPage.tsx"
api = ROOT / "frontend/src/lib/api.ts"
app = ROOT / "frontend/src/App.tsx"
nav = ROOT / "frontend/src/components/AppLayout.tsx"
css = ROOT / "frontend/src/styles.css"
ci = ROOT / ".github/workflows/ci.yml"

for label, path in [
    ("Adaptive recommendation service exists", service),
    ("Deterministic recommendation policy exists", policy),
    ("Authenticated recommendation API exists", controller),
    ("Recommendation response DTO exists", dto),
    ("Recommendation policy tests exist", test),
    ("Recommendation page exists", page),
]:
    require(label, path.is_file())

if service.exists():
    src = service.read_text(encoding="utf-8")
    require("Recommendations are scoped to the authenticated account", "currentUser.requireUser().getId()" in src)
    require("Recommendation result limit is clamped", "Math.max(1, Math.min(requestedLimit, 12))" in src)
    require("Only active technologies and topics are included", "topics.findAllPublic()" in src and topic_repo.exists() and "t.active = true and tech.active = true and lang.active = true" in topic_repo.read_text(encoding="utf-8"))
    require("Topic technology is fetched with the catalogue query to avoid per-topic lazy-load queries", "@EntityGraph(attributePaths = \"technology\")" in topic_repo.read_text(encoding="utf-8"))
    require("Progress aggregation is bounded to published questions and the authenticated account", "summarizeTopicProgress(userId, now)" in src)
    require("Per-topic quiz performance is included", "summarizeTopicPerformance(userId)" in src)
    require("Recommendation ordering is deterministic", "Comparator.comparingInt" in src and "thenComparing" in src)
if policy.exists():
    src = policy.read_text(encoding="utf-8")
    require("Overdue revision has first priority", src.index('if (due > 0)') < src.index('if (attempted >= 3') and "200 + Math.min(due, 20)" in src)
    require("Low accuracy requires a minimum quiz sample", "attempted >= 3 && accuracy < 70.0" in src)
    require("Unexplored topics receive an explicit starting recommendation", '"START_TOPIC"' in src)
    require("The decision includes an explanation and action", "record Decision(String focus, String headline, String reason, String actionLabel, int priority)" in src)
if controller.exists():
    src = controller.read_text(encoding="utf-8")
    require("Recommendation endpoint exposes a bounded limit parameter", "@GetMapping" in src and 'defaultValue = "6"' in src)
if progress_repo.exists():
    src = progress_repo.read_text(encoding="utf-8")
    require("Progress aggregation is account-scoped and filters unpublished questions", "p.user.id = :userId" in src and "summarizeTopicProgress(userId, now)" in service.read_text(encoding="utf-8") and "q.published = true" in src and "t.active = true" in src and "group by p.question.topic.id, p.status" in src)
    require("Progress aggregation returns grouped due-review counts", "sum(case when p.nextReviewAt <= :now" in src and "TopicProgressStats" in src)
if attempt_repo.exists():
    src = attempt_repo.read_text(encoding="utf-8")
    require("Quiz performance aggregation is grouped by topic and account", "a.user.id = :userId" in src and "group by a.topic.id" in src and "sum(a.correctAnswers)" in src)
if question_repo.exists():
    src = question_repo.read_text(encoding="utf-8")
    require("Question counts include published content only", "countPublishedQuestionsByTopic" in src and "q.published = true" in src)
if test.exists():
    src = test.read_text(encoding="utf-8")
    require("Policy has seven deterministic test cases", src.count("@Test") >= 7)
    require("Tests cover due-review and weak-area prioritisation", "overdueRevisionIsAlwaysTheHighestFocus" in src and "persistentlyLowAccuracyIsFlagged" in src)
if page.exists():
    src = page.read_text(encoding="utf-8")
    require("Recommendation page loads the authenticated API", "'/learning/recommendations?limit=12'" in src)
    require("Recommendation page explains its prioritisation", "HOW YOUR LIST IS PRIORITISED" in src)
    require("Recommendation page supports targeted practice and review", "`/revision?topicId=${item.topicId}`" in src and "`/practice?topicId=${item.topicId}`" in src)
if dashboard.exists():
    src = dashboard.read_text(encoding="utf-8")
    require("Dashboard previews personalised next steps", "YOUR PERSONAL LEARNING PATH" in src and "recommendations.map" in src and "`/revision?topicId=${item.topicId}`" in src)
if practice.exists():
    src = practice.read_text(encoding="utf-8")
    require("Practice page accepts a recommended topic from the URL", "useSearchParams" in src and "useState(initialTopic)" in src and "setTopicId(initialTopic)" in src)
if revision.exists():
    src = revision.read_text(encoding="utf-8")
    require("Revision queue can be filtered to the recommended topic", "useSearchParams" in src and "params.set('topicId',topicId)" in src and "/learning/revision-due/page?" in src)
if api.exists():
    require("Frontend recommendation response type is declared", "export type LearningRecommendation" in api.read_text(encoding="utf-8"))
if app.exists():
    require("Authenticated recommendation page route is registered", 'path="recommendations"' in app.read_text(encoding="utf-8"))
if nav.exists():
    require("Recommendations are in primary navigation", "Recommended next" in nav.read_text(encoding="utf-8"))
if css.exists():
    src = css.read_text(encoding="utf-8")
    require("Recommendation cards have responsive and dark-mode styles", ".recommendation-card" in src and ":root[data-theme=\"dark\"] .recommendation-card" in src and "@media(max-width:640px)" in src)
if ci.exists():
    require("Recommendation contract validation runs in CI", "validate_recommendations.py" in ci.read_text(encoding="utf-8"))

failed = [label for label, ok in checks if not ok]
for label, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'} {label}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} recommendation checks passed")
if failed:
    raise SystemExit(1)
