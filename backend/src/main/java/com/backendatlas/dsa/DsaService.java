package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

@Service
@Transactional(readOnly = true)
public class DsaService {
    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;

    public DsaService(JdbcTemplate jdbc, CurrentUserService currentUser) {
        this.jdbc = jdbc;
        this.currentUser = currentUser;
    }

    public List<Map<String, Object>> categories() {
        // Fetch the complete published catalogue in one round trip. The previous
        // category loop called topics() once per category, producing N+1 queries.
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT c.id AS categoryId,c.slug,c.title,c.description,c.sort_order AS sortOrder,
                   t.id AS topicId,t.slug AS topicSlug,t.title AS topicTitle,t.level,
                   t.estimated_minutes AS estimatedMinutes,t.prerequisites,t.summary,
                   t.sort_order AS topicSortOrder,c.slug AS categorySlug,c.title AS categoryTitle,
                   (l.id IS NOT NULL) AS lessonAvailable,
                   COALESCE(e.exerciseCount,0) AS exerciseCount,
                   COALESCE(i.interviewQuestionCount,0) AS interviewQuestionCount
            FROM dsa_categories c
            LEFT JOIN dsa_topics t ON t.category_id=c.id AND t.status='PUBLISHED'
            LEFT JOIN dsa_lessons l ON l.topic_id=t.id AND l.status='PUBLISHED'
            LEFT JOIN (
                SELECT topic_id,COUNT(*) AS exerciseCount
                FROM dsa_exercises WHERE status='PUBLISHED' GROUP BY topic_id
            ) e ON e.topic_id=t.id
            LEFT JOIN (
                SELECT topic_id,COUNT(*) AS interviewQuestionCount
                FROM dsa_interview_questions WHERE status='PUBLISHED' GROUP BY topic_id
            ) i ON i.topic_id=t.id
            WHERE c.status='PUBLISHED'
            ORDER BY c.sort_order,c.title,t.sort_order,t.title
            """);

        Map<Long, Map<String, Object>> grouped = new LinkedHashMap<>();
        for (Map<String, Object> row : rows) {
            Long categoryId = ((Number) row.get("categoryId")).longValue();
            Map<String, Object> category = grouped.computeIfAbsent(categoryId, ignored -> {
                Map<String, Object> value = new LinkedHashMap<>();
                value.put("id", row.get("categoryId"));
                value.put("slug", row.get("slug"));
                value.put("title", row.get("title"));
                value.put("description", row.get("description"));
                value.put("sortOrder", row.get("sortOrder"));
                value.put("topicCount", 0);
                value.put("availableLessonCount", 0);
                value.put("topics", new ArrayList<Map<String, Object>>());
                return value;
            });
            if (row.get("topicId") == null) continue;

            Map<String, Object> topic = new LinkedHashMap<>();
            topic.put("id", row.get("topicId"));
            topic.put("slug", row.get("topicSlug"));
            topic.put("title", row.get("topicTitle"));
            topic.put("level", row.get("level"));
            topic.put("estimatedMinutes", row.get("estimatedMinutes"));
            topic.put("prerequisites", row.get("prerequisites"));
            topic.put("summary", row.get("summary"));
            topic.put("sortOrder", row.get("topicSortOrder"));
            topic.put("categorySlug", row.get("categorySlug"));
            topic.put("categoryTitle", row.get("categoryTitle"));
            topic.put("lessonAvailable", row.get("lessonAvailable"));
            topic.put("exerciseCount", row.get("exerciseCount"));
            topic.put("interviewQuestionCount", row.get("interviewQuestionCount"));

            @SuppressWarnings("unchecked")
            List<Map<String, Object>> topics = (List<Map<String, Object>>) category.get("topics");
            topics.add(topic);
            category.put("topicCount", topics.size());
            if (Boolean.TRUE.equals(row.get("lessonAvailable"))) {
                category.put("availableLessonCount", ((Number) category.get("availableLessonCount")).intValue() + 1);
            }
        }
        return new ArrayList<>(grouped.values());
    }

    public List<Map<String, Object>> topics(String categorySlug, String level, String query) {
        String normalizedLevel = level == null ? "" : level.trim().toUpperCase(Locale.ROOT);
        if (!normalizedLevel.isBlank() && !List.of("BEGINNER", "INTERMEDIATE", "ADVANCED", "EXPERT").contains(normalizedLevel)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unsupported DSA level.");
        }
        String term = query == null ? "" : query.trim();
        if (term.length() > 100) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Search query must not exceed 100 characters.");
        }
        String sql = """
            SELECT t.id, t.slug, t.title, t.level, t.estimated_minutes AS estimatedMinutes,
                   t.prerequisites, t.summary, t.sort_order AS sortOrder,
                   c.slug AS categorySlug, c.title AS categoryTitle,
                   EXISTS(SELECT 1 FROM dsa_lessons l WHERE l.topic_id=t.id AND l.status='PUBLISHED') AS lessonAvailable,
                   (SELECT COUNT(*) FROM dsa_exercises e WHERE e.topic_id=t.id AND e.status='PUBLISHED') AS exerciseCount,
                   (SELECT COUNT(*) FROM dsa_interview_questions q WHERE q.topic_id=t.id AND q.status='PUBLISHED') AS interviewQuestionCount
            FROM dsa_topics t JOIN dsa_categories c ON c.id=t.category_id
            WHERE t.status='PUBLISHED' AND c.status='PUBLISHED'
              AND (?='' OR c.slug=?)
              AND (?='' OR t.level=?)
              AND (?='' OR LOWER(t.title) LIKE CONCAT('%',?,'%')
                   OR LOWER(t.slug) LIKE CONCAT('%',?,'%')
                   OR LOWER(COALESCE(t.summary,'')) LIKE CONCAT('%',?,'%'))
            ORDER BY c.sort_order, t.sort_order, t.title
            """;
        return jdbc.queryForList(sql,
            categorySlug == null ? "" : categorySlug.trim(), categorySlug == null ? "" : categorySlug.trim(),
            normalizedLevel, normalizedLevel,
            term.toLowerCase(Locale.ROOT), term.toLowerCase(Locale.ROOT),
            term.toLowerCase(Locale.ROOT), term.toLowerCase(Locale.ROOT));
    }

    public Map<String, Object> topic(String slug) {
        Map<String, Object> topic = one("""
            SELECT t.id, t.slug, t.title, t.level, t.estimated_minutes AS estimatedMinutes,
                   t.prerequisites, t.summary, t.sort_order AS sortOrder,
                   c.slug AS categorySlug, c.title AS categoryTitle
            FROM dsa_topics t JOIN dsa_categories c ON c.id=t.category_id
            WHERE t.slug=? AND t.status='PUBLISHED' AND c.status='PUBLISHED'
            """, slug);
        long topicId = ((Number) topic.get("id")).longValue();
        Map<String, Object> lesson = jdbc.query("""
            SELECT id, title, summary, content_markdown AS contentMarkdown,
                   best_case_complexity AS bestCaseComplexity,
                   average_case_complexity AS averageCaseComplexity,
                   worst_case_complexity AS worstCaseComplexity,
                   auxiliary_space_complexity AS auxiliarySpaceComplexity,
                   complexity_notes AS complexityNotes,
                   visualization_kind AS visualizationKind,
                   visualization_data AS visualizationData
            FROM dsa_lessons
            WHERE topic_id=? AND status='PUBLISHED'
            """, rs -> rs.next() ? row(rs) : null, topicId);
        topic.put("lesson", lesson);
        topic.put("implementations", publicImplementations(topicId));
        topic.put("exercises", exercises(topicId));
        topic.put("interviewQuestions", interviews(topicId));
        topic.put("sources", sources(topicId));
        return topic;
    }

    public List<Map<String, Object>> publicImplementations(long topicId) {
        return jdbc.queryForList("""
            SELECT id, language_slug AS languageSlug, language_name AS languageName,
                   language_version AS languageVersion, filename, code
            FROM dsa_implementations
            WHERE topic_id=? AND status='PUBLISHED' AND verification_status='TRUSTED_RUNNER_PASSED'
            ORDER BY language_name
            """, topicId);
    }

    public List<Map<String, Object>> adminImplementations(String topicSlug) {
        Map<String, Object> topic = one("SELECT id FROM dsa_topics WHERE slug=?", topicSlug);
        return jdbc.queryForList("""
            SELECT id, language_slug AS languageSlug, language_name AS languageName,
                   language_version AS languageVersion, filename, code, code_sha256 AS codeSha256,
                   verification_status AS verificationStatus, verification_method AS verificationMethod,
                   verification_command AS verificationCommand, verified_output AS verifiedOutput,
                   status, created_at AS createdAt
            FROM dsa_implementations
            WHERE topic_id=?
            ORDER BY language_name
            """, ((Number) topic.get("id")).longValue());
    }

    public Map<String, Object> adminTopicReview(String topicSlug) {
        Map<String, Object> topic = one("SELECT id,slug,title,level,estimated_minutes AS estimatedMinutes,summary FROM dsa_topics WHERE slug=?", topicSlug);
        long topicId = ((Number) topic.get("id")).longValue();
        Map<String, Object> review = new LinkedHashMap<>();
        review.put("topic", topic);
        review.put("lesson", jdbc.query("""
            SELECT id,title,summary,content_markdown AS contentMarkdown,
                   best_case_complexity AS bestCaseComplexity,average_case_complexity AS averageCaseComplexity,
                   worst_case_complexity AS worstCaseComplexity,auxiliary_space_complexity AS auxiliarySpaceComplexity,
                   complexity_notes AS complexityNotes,visualization_kind AS visualizationKind,
                   visualization_data AS visualizationData,editorial_status AS editorialStatus,
                   source_review_status AS sourceReviewStatus,editorial_review_notes AS editorialReviewNotes,
                   editorial_reviewed_by AS editorialReviewedBy,editorial_reviewed_at AS editorialReviewedAt,status
            FROM dsa_lessons WHERE topic_id=?
            """, rs -> rs.next() ? row(rs) : null, topicId));
        review.put("exercises", jdbc.queryForList("""
            SELECT id,slug,title,difficulty,problem_statement AS problemStatement,
                   constraints_text AS constraintsText,sample_output_description AS sampleOutputDescription,
                   hints,solution_markdown AS solutionMarkdown,editorial_status AS editorialStatus,
                   editorial_review_notes AS editorialReviewNotes,editorial_reviewed_by AS editorialReviewedBy,
                   editorial_reviewed_at AS editorialReviewedAt,status
            FROM dsa_exercises WHERE topic_id=? ORDER BY sort_order,id
            """, topicId));
        review.put("interviewQuestions", jdbc.queryForList("""
            SELECT id,question_text AS questionText,short_answer AS shortAnswer,
                   detailed_answer AS detailedAnswer,follow_up_questions AS followUpQuestions,
                   difficulty,editorial_status AS editorialStatus,editorial_review_notes AS editorialReviewNotes,
                   editorial_reviewed_by AS editorialReviewedBy,editorial_reviewed_at AS editorialReviewedAt,status
            FROM dsa_interview_questions WHERE topic_id=? ORDER BY sort_order,id
            """, topicId));
        review.put("sources", jdbc.queryForList("""
            SELECT id,source_title AS sourceTitle,source_url AS sourceUrl,source_section AS sourceSection,
                   source_review_status AS sourceReviewStatus,reviewed_on AS reviewedOn,
                   reviewed_by AS reviewedBy,reviewed_at AS reviewedAt,notes
            FROM dsa_sources WHERE topic_id=? ORDER BY id
            """, topicId));
        review.put("implementations", adminImplementations(topicSlug));
        return review;
    }

    @Transactional
    public void reviewSource(String topicSlug, long sourceId, String exactSection, String reviewNotes) {
        AppUser reviewer = currentUser.requireUser();
        long topicId = lockTopicForUpdate(topicSlug);
        String section = exactSection == null ? "" : exactSection.trim();
        String notes = reviewNotes == null ? "" : reviewNotes.trim();
        if (section.length() < 4 || notes.length() < 12) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                "Provide the exact source section and a meaningful review note (at least 12 characters).");
        }
        int changed = jdbc.update("""
            UPDATE dsa_sources
            SET source_section=?,source_review_status='VERIFIED',reviewed_on=CURRENT_DATE,
                reviewed_by=?,reviewed_at=CURRENT_TIMESTAMP(6),notes=?
            WHERE id=? AND topic_id=? AND source_url LIKE 'https://%'
            """, section, reviewer.getId(), notes, sourceId, topicId);
        if (changed != 1) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA source was not found for this topic.");
        jdbc.update("UPDATE dsa_lessons SET source_review_status=? WHERE topic_id=?",
            hasVerifiedSources(topicId) ? "VERIFIED" : "PENDING", topicId);
    }

    @Transactional
    public void reviewEditorial(String topicSlug, String resourceType, long resourceId, String decision, String reviewNotes) {
        AppUser reviewer = currentUser.requireUser();
        long topicId = lockTopicForUpdate(topicSlug);
        String type = resourceType == null ? "" : resourceType.trim().toUpperCase(Locale.ROOT);
        String choice = decision == null ? "" : decision.trim().toUpperCase(Locale.ROOT);
        String notes = reviewNotes == null ? "" : reviewNotes.trim();
        if (!List.of("LESSON", "EXERCISE", "INTERVIEW").contains(type)
                || !List.of("APPROVE", "REJECT").contains(choice)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unsupported DSA editorial review request.");
        }
        if (notes.length() < 12) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Editorial review notes must contain at least 12 characters.");
        }
        if (choice.equals("APPROVE") && !hasVerifiedSources(topicId)) {
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "Review every source for this topic before approving educational content.");
        }
        String table = switch (type) {
            case "LESSON" -> "dsa_lessons";
            case "EXERCISE" -> "dsa_exercises";
            default -> "dsa_interview_questions";
        };
        int changed = jdbc.update("UPDATE " + table + " SET editorial_status=?,editorial_review_notes=?,editorial_reviewed_by=?,editorial_reviewed_at=CURRENT_TIMESTAMP(6),status='DRAFT' WHERE id=? AND topic_id=?",
            choice.equals("APPROVE") ? "EDITORIALLY_REVIEWED" : "REJECTED", notes, reviewer.getId(), resourceId, topicId);
        if (changed != 1) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA content resource was not found for this topic.");
    }

    @Transactional
    public Map<String, Object> publishTopic(String topicSlug) {
        long topicId = lockTopicForUpdate(topicSlug);
        if (!hasVerifiedSources(topicId)) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Publication requires every source to have a recorded VERIFIED review.");
        }
        Integer lessonReady = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_lessons WHERE topic_id=? AND editorial_status='EDITORIALLY_REVIEWED' AND source_review_status='PENDING'", Integer.class, topicId);
        Integer lessonCount = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_lessons WHERE topic_id=? AND editorial_status='EDITORIALLY_REVIEWED' AND editorial_reviewed_by IS NOT NULL AND editorial_reviewed_at IS NOT NULL", Integer.class, topicId);
        Integer lessonsTotal = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_lessons WHERE topic_id=?", Integer.class, topicId);
        Integer exercisesPending = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercises WHERE topic_id=? AND (editorial_status<>'EDITORIALLY_REVIEWED' OR editorial_reviewed_by IS NULL OR editorial_reviewed_at IS NULL)", Integer.class, topicId);
        Integer interviewsPending = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_interview_questions WHERE topic_id=? AND (editorial_status<>'EDITORIALLY_REVIEWED' OR editorial_reviewed_by IS NULL OR editorial_reviewed_at IS NULL)", Integer.class, topicId);
        if (lessonsTotal == null || lessonsTotal != 1 || lessonCount == null || lessonCount != 1
                || lessonReady == null || lessonReady != 0
                || (exercisesPending != null && exercisesPending > 0)
                || (interviewsPending != null && interviewsPending > 0)) {
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "Publication requires an approved lesson and editorial approval for every exercise and interview question.");
        }
        jdbc.update("UPDATE dsa_topics SET status='PUBLISHED' WHERE id=?", topicId);
        jdbc.update("UPDATE dsa_lessons SET source_review_status='VERIFIED',status='PUBLISHED' WHERE topic_id=? AND editorial_status='EDITORIALLY_REVIEWED'", topicId);
        jdbc.update("UPDATE dsa_exercises SET status='PUBLISHED' WHERE topic_id=? AND editorial_status='EDITORIALLY_REVIEWED'", topicId);
        jdbc.update("UPDATE dsa_interview_questions SET status='PUBLISHED' WHERE topic_id=? AND editorial_status='EDITORIALLY_REVIEWED'", topicId);
        Map<String, Object> result = new LinkedHashMap<>();
        result.put("topicSlug", topicSlug);
        result.put("status", "PUBLISHED");
        result.put("lessonsPublished", lessonCount);
        result.put("exercisesPublished", jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercises WHERE topic_id=? AND status='PUBLISHED'", Integer.class, topicId));
        result.put("interviewQuestionsPublished", jdbc.queryForObject("SELECT COUNT(*) FROM dsa_interview_questions WHERE topic_id=? AND status='PUBLISHED'", Integer.class, topicId));
        result.put("codeImplementationsPublished", 0);
        return result;
    }

    private boolean hasVerifiedSources(long topicId) {
        Integer total = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_sources WHERE topic_id=?", Integer.class, topicId);
        Integer verified = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_sources WHERE topic_id=? AND source_review_status='VERIFIED' AND reviewed_by IS NOT NULL AND reviewed_at IS NOT NULL", Integer.class, topicId);
        return total != null && total > 0 && total.equals(verified);
    }

    public List<Map<String, Object>> progress() {
        AppUser user = currentUser.requireUser();
        return jdbc.queryForList("""
            SELECT p.status, p.lesson_completed AS lessonCompleted,
                   p.last_accessed_at AS lastAccessedAt, p.completed_at AS completedAt,
                   t.slug AS topicSlug, t.title AS topicTitle,
                   c.slug AS categorySlug, c.title AS categoryTitle
            FROM dsa_user_topic_progress p
            JOIN dsa_topics t ON t.id=p.topic_id
            JOIN dsa_categories c ON c.id=t.category_id
            WHERE p.user_id=?
              AND t.status='PUBLISHED' AND c.status='PUBLISHED'
            ORDER BY p.last_accessed_at DESC, t.title
            """, user.getId());
    }

    @Transactional
    public void updateProgress(String topicSlug, String requestedStatus) {
        String status = requestedStatus == null ? "" : requestedStatus.trim().toUpperCase(Locale.ROOT);
        if (!List.of("IN_PROGRESS", "COMPLETED").contains(status)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Progress status must be IN_PROGRESS or COMPLETED.");
        }
        AppUser user = currentUser.requireUser();
        long topicId = topicId(topicSlug);
        jdbc.update("""
            INSERT INTO dsa_user_topic_progress(user_id, topic_id, status, lesson_completed, completed_at)
            VALUES(?, ?, ?, ?, CASE WHEN ?='COMPLETED' THEN CURRENT_TIMESTAMP(6) ELSE NULL END)
            ON DUPLICATE KEY UPDATE
              status=VALUES(status),
              lesson_completed=VALUES(lesson_completed),
              completed_at=CASE WHEN VALUES(status)='COMPLETED' THEN COALESCE(completed_at,CURRENT_TIMESTAMP(6)) ELSE NULL END,
              last_accessed_at=CURRENT_TIMESTAMP(6)
            """, user.getId(), topicId, status, "COMPLETED".equals(status), status);
    }

    @Transactional
    public void recordExerciseAttempt(long exerciseId, String notes) {
        AppUser user = currentUser.requireUser();
        Integer exists = jdbc.queryForObject("""
            SELECT COUNT(*)
            FROM dsa_exercises e
            JOIN dsa_topics t ON t.id=e.topic_id
            JOIN dsa_categories c ON c.id=t.category_id
            WHERE e.id=? AND e.status='PUBLISHED'
              AND t.status='PUBLISHED' AND c.status='PUBLISHED'
            """, Integer.class, exerciseId);
        if (exists == null || exists == 0) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Exercise was not found.");
        String safeNotes = notes == null ? "" : notes.trim();
        jdbc.update("""
            INSERT INTO dsa_user_exercise_attempts(user_id, exercise_id, attempt_count, attempt_status, notes)
            VALUES(?, ?, 1, 'SELF_REPORTED_ATTEMPTED', ?)
            ON DUPLICATE KEY UPDATE
              attempt_count=attempt_count+1,
              attempt_status='SELF_REPORTED_ATTEMPTED',
              notes=VALUES(notes),
              last_attempt_at=CURRENT_TIMESTAMP(6)
            """, user.getId(), exerciseId, safeNotes);
    }

    public List<Map<String, Object>> exerciseAttempts(String topicSlug) {
        AppUser user = currentUser.requireUser();
        long topicId = topicId(topicSlug);
        return jdbc.queryForList("""
            WITH submission_stats AS (
                SELECT s.exercise_id,
                       COUNT(CASE WHEN finished_at IS NOT NULL
                                       AND verdict NOT IN ('RUNNER_ERROR','RUNNER_UNAVAILABLE')
                                  THEN 1 END) AS judgeSubmissionCount,
                       COUNT(CASE WHEN verdict='ACCEPTED' THEN 1 END) AS acceptedSubmissionCount
                FROM dsa_code_submissions s
                JOIN dsa_exercises scoped ON scoped.id=s.exercise_id
                WHERE s.user_id=? AND scoped.topic_id=? AND scoped.status='PUBLISHED'
                GROUP BY s.exercise_id
            ),
            ranked_submissions AS (
                SELECT s.exercise_id, s.verdict, s.submitted_at,
                       ROW_NUMBER() OVER (
                           PARTITION BY exercise_id
                           ORDER BY s.submitted_at DESC, s.id DESC
                       ) AS submissionRank
                FROM dsa_code_submissions s
                JOIN dsa_exercises scoped ON scoped.id=s.exercise_id
                WHERE s.user_id=? AND scoped.topic_id=? AND scoped.status='PUBLISHED'
                  AND s.finished_at IS NOT NULL
                  AND s.verdict NOT IN ('RUNNER_ERROR','RUNNER_UNAVAILABLE')
            )
            SELECT e.id AS exerciseId,
                   COALESCE(a.attempt_count, 0) AS attemptCount,
                   a.last_attempt_at AS lastAttemptAt,
                   a.attempt_status AS attemptStatus,
                   COALESCE(stats.judgeSubmissionCount, 0) AS judgeSubmissionCount,
                   COALESCE(stats.acceptedSubmissionCount, 0) AS acceptedSubmissionCount,
                   latest.verdict AS latestJudgeVerdict,
                   latest.submitted_at AS latestJudgeAt
            FROM dsa_exercises e
            LEFT JOIN dsa_user_exercise_attempts a
              ON a.exercise_id=e.id AND a.user_id=?
            LEFT JOIN submission_stats stats ON stats.exercise_id=e.id
            LEFT JOIN ranked_submissions latest
              ON latest.exercise_id=e.id AND latest.submissionRank=1
            WHERE e.topic_id=? AND e.status='PUBLISHED'
            ORDER BY e.sort_order, e.id
            """, user.getId(), topicId, user.getId(), topicId, user.getId(), topicId);
    }

    public Map<String, Object> exerciseSolution(long exerciseId) {
        AppUser user = currentUser.requireUser();
        Integer exists = jdbc.queryForObject("""
            SELECT COUNT(*)
            FROM dsa_exercises e
            JOIN dsa_topics t ON t.id=e.topic_id
            JOIN dsa_categories c ON c.id=t.category_id
            WHERE e.id=? AND e.status='PUBLISHED'
              AND t.status='PUBLISHED' AND c.status='PUBLISHED'
            """, Integer.class, exerciseId);
        if (exists == null || exists == 0) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Exercise was not found.");
        Integer attempted = jdbc.queryForObject("""
            SELECT COUNT(*) FROM dsa_user_exercise_attempts
            WHERE user_id=? AND exercise_id=? AND attempt_status IN ('SELF_REPORTED_ATTEMPTED','CODE_SUBMITTED')
            """, Integer.class, user.getId(), exerciseId);
        if (attempted == null || attempted == 0) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Record an attempt before revealing the guided solution.");
        }
        return one("""
            SELECT id, title, solution_markdown AS solutionMarkdown
            FROM dsa_exercises
            WHERE id=? AND status='PUBLISHED'
            """, exerciseId);
    }

    private List<Map<String, Object>> exercises(long topicId) {
        return jdbc.queryForList("""
            SELECT id, slug, title, difficulty, problem_statement AS problemStatement,
                   constraints_text AS constraintsText,
                   sample_output_description AS sampleOutputDescription,
                   hints
            FROM dsa_exercises
            WHERE topic_id=? AND status='PUBLISHED'
            ORDER BY sort_order, id
            """, topicId);
    }

    private List<Map<String, Object>> interviews(long topicId) {
        return jdbc.queryForList("""
            SELECT id, question_text AS questionText, short_answer AS shortAnswer,
                   detailed_answer AS detailedAnswer, follow_up_questions AS followUpQuestions,
                   difficulty
            FROM dsa_interview_questions
            WHERE topic_id=? AND status='PUBLISHED'
            ORDER BY sort_order, id
            """, topicId);
    }

    private List<Map<String, Object>> sources(long topicId) {
        return jdbc.queryForList("""
            SELECT source_title AS sourceTitle, source_url AS sourceUrl,
                   source_section AS sourceSection, source_review_status AS sourceReviewStatus,
                   reviewed_on AS reviewedOn
            FROM dsa_sources
            WHERE topic_id=? AND source_review_status='VERIFIED' AND reviewed_by IS NOT NULL AND reviewed_at IS NOT NULL
            ORDER BY id
            """, topicId);
    }

    /**
     * Serializes source review, editorial approval, and publication for one topic, including draft topics.
     * Each admin mutation acquires this row lock before evaluating publication gates,
     * preventing concurrent reviews from racing a publish decision.
     */
    private long lockTopicForUpdate(String slug) {
        try {
            Long id = jdbc.queryForObject(
                "SELECT id FROM dsa_topics WHERE slug=? FOR UPDATE",
                Long.class, slug);
            if (id == null) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA topic was not found.");
            return id;
        } catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA topic was not found.");
        }
    }

    private long topicId(String slug) {
        try {
            Long id = jdbc.queryForObject("""
                SELECT id FROM dsa_topics
                WHERE slug=? AND status='PUBLISHED'
                  AND EXISTS (
                      SELECT 1 FROM dsa_categories c
                      WHERE c.id=dsa_topics.category_id AND c.status='PUBLISHED'
                  )
                """, Long.class, slug);
            if (id == null) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA topic was not found.");
            return id;
        } catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA topic was not found.");
        }
    }

    private Map<String, Object> one(String sql, Object... args) {
        List<Map<String, Object>> rows = jdbc.queryForList(sql, args);
        if (rows.isEmpty()) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA resource was not found.");
        return new LinkedHashMap<>(rows.getFirst());
    }

    private Map<String, Object> row(java.sql.ResultSet rs) throws java.sql.SQLException {
        Map<String, Object> result = new LinkedHashMap<>();
        for (int i = 1; i <= rs.getMetaData().getColumnCount(); i++) {
            result.put(rs.getMetaData().getColumnLabel(i), rs.getObject(i));
        }
        return result;
    }
}
