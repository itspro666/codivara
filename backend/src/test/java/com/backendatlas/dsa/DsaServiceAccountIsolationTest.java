package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaServiceAccountIsolationTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        service = new DsaService(jdbc, currentUser);
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(29L);
        when(currentUser.requireUser()).thenReturn(account);
    }

    @Test
    void categoriesLoadPublishedTopicsInOneCatalogueQuery() {
        Map<String, Object> firstTopic = Map.ofEntries(
            Map.entry("categoryId", 1L), Map.entry("slug", "arrays"), Map.entry("title", "Arrays"),
            Map.entry("description", "Array topic"), Map.entry("sortOrder", 10),
            Map.entry("topicId", 11L), Map.entry("topicSlug", "array-basics"),
            Map.entry("topicTitle", "Array Basics"), Map.entry("level", "BEGINNER"),
            Map.entry("estimatedMinutes", 30), Map.entry("prerequisites", ""),
            Map.entry("summary", "Intro"), Map.entry("topicSortOrder", 1),
            Map.entry("categorySlug", "foundations"), Map.entry("categoryTitle", "Foundations"),
            Map.entry("lessonAvailable", true), Map.entry("exerciseCount", 4L),
            Map.entry("interviewQuestionCount", 2L));
        Map<String, Object> secondTopic = Map.ofEntries(
            Map.entry("categoryId", 1L), Map.entry("slug", "arrays"), Map.entry("title", "Arrays"),
            Map.entry("description", "Array topic"), Map.entry("sortOrder", 10),
            Map.entry("topicId", 12L), Map.entry("topicSlug", "two-pointers"),
            Map.entry("topicTitle", "Two Pointers"), Map.entry("level", "INTERMEDIATE"),
            Map.entry("estimatedMinutes", 40), Map.entry("prerequisites", "Arrays"),
            Map.entry("summary", "Pointers"), Map.entry("topicSortOrder", 2),
            Map.entry("categorySlug", "foundations"), Map.entry("categoryTitle", "Foundations"),
            Map.entry("lessonAvailable", false), Map.entry("exerciseCount", 3L),
            Map.entry("interviewQuestionCount", 1L));
        when(jdbc.queryForList(contains("FROM dsa_categories c")))
            .thenReturn(List.of(firstTopic, secondTopic));

        List<Map<String, Object>> result = service.categories();

        assertEquals(1, result.size());
        assertEquals(2, result.getFirst().get("topicCount"));
        assertEquals(1, result.getFirst().get("availableLessonCount"));
        @SuppressWarnings("unchecked")
        List<Map<String, Object>> topics = (List<Map<String, Object>>) result.getFirst().get("topics");
        assertEquals(List.of("array-basics", "two-pointers"),
            topics.stream().map(topic -> topic.get("slug")).toList());
        verify(jdbc, times(1)).queryForList(contains("FROM dsa_categories c"));
        verify(jdbc, never()).queryForList(contains("FROM dsa_topics t"));
    }

    @Test
    void progressReadIsScopedToTheAuthenticatedAccount() {
        when(jdbc.queryForList(contains("FROM dsa_user_topic_progress p"), eq(29L)))
            .thenReturn(List.of(Map.of("topicSlug", "arrays", "status", "COMPLETED")));

        List<Map<String, Object>> response = service.progress();

        assertEquals(1, response.size());
        verify(jdbc).queryForList(argThat(sql -> sql.contains("WHERE p.user_id=?") &&
                sql.contains("t.status='PUBLISHED'") && sql.contains("c.status='PUBLISHED'")), eq(29L));
    }

    @Test
    void progressMutationUsesAuthenticatedAccountRatherThanRequestSuppliedIdentity() {
        when(jdbc.queryForObject(contains("SELECT id FROM dsa_topics"), eq(Long.class), eq("arrays")))
            .thenReturn(17L);

        service.updateProgress("arrays", "COMPLETED");

        verify(jdbc).update(argThat(sql -> sql.contains("INSERT INTO dsa_user_topic_progress") &&
                sql.contains("ON DUPLICATE KEY UPDATE")),
            eq(29L), eq(17L), eq("COMPLETED"), eq(true), eq("COMPLETED"));
    }

    @Test
    void exerciseAttemptsAndSubmissionAggregatesAreScopedToAuthenticatedAccount() {
        when(jdbc.queryForObject(contains("SELECT id FROM dsa_topics"), eq(Long.class), eq("arrays")))
            .thenReturn(17L);
        when(jdbc.queryForList(contains("FROM dsa_exercises e"), any(Object[].class)))
            .thenReturn(List.of());

        List<Map<String, Object>> response = service.exerciseAttempts("arrays");

        assertTrue(response.isEmpty());
        verify(jdbc).queryForObject(argThat(sql -> sql.contains("EXISTS") &&
                sql.contains("FROM dsa_categories c") && sql.contains("c.status='PUBLISHED'")),
            eq(Long.class), eq("arrays"));
        verify(jdbc).queryForList(argThat(sql -> sql.contains("WITH submission_stats AS") &&
                sql.contains("ranked_submissions AS") && sql.contains("ROW_NUMBER() OVER") &&
                sql.contains("a.user_id=?") && sql.contains("WHERE s.user_id=?") &&
                sql.contains("scoped.topic_id=?") && sql.contains("WHERE e.topic_id=?") &&
                sql.contains("latest.submissionRank=1") &&
                sql.contains("ORDER BY s.submitted_at DESC, s.id DESC") &&
                sql.contains("SELECT s.exercise_id, s.verdict, s.submitted_at")),
            eq(29L), eq(17L), eq(29L), eq(17L), eq(29L), eq(17L));
    }

    @Test
    void solutionCannotBeUnlockedByAnotherAccountsAttempt() {
        when(jdbc.queryForObject(contains("FROM dsa_exercises e"), eq(Integer.class), eq(17L)))
            .thenReturn(1);
        when(jdbc.queryForObject(contains("SELECT COUNT(*) FROM dsa_user_exercise_attempts"),
            eq(Integer.class), eq(29L), eq(17L))).thenReturn(0);

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.exerciseSolution(17L));

        assertEquals(HttpStatus.CONFLICT.value(), exception.getStatusCode().value());
        verify(jdbc).queryForObject(argThat(sql -> sql.contains("WHERE user_id=? AND exercise_id=?")),
            eq(Integer.class), eq(29L), eq(17L));
        verify(jdbc).queryForObject(argThat(sql -> sql.contains("JOIN dsa_topics t") &&
                sql.contains("JOIN dsa_categories c") && sql.contains("t.status='PUBLISHED'") &&
                sql.contains("c.status='PUBLISHED'")), eq(Integer.class), eq(17L));
        verify(jdbc, never()).queryForList(contains("SELECT id, title, solution_markdown"), any(Object[].class));
    }

    @Test
    void selfReportedAttemptIsWrittenForAuthenticatedAccountOnly() {
        when(jdbc.queryForObject(contains("FROM dsa_exercises e"), eq(Integer.class), eq(17L)))
            .thenReturn(1);

        service.recordExerciseAttempt(17L, "  solved with a hash map  ");

        verify(jdbc).update(argThat(sql -> sql.contains("INSERT INTO dsa_user_exercise_attempts") &&
                sql.contains("ON DUPLICATE KEY UPDATE")),
            eq(29L), eq(17L), eq("solved with a hash map"));
        verify(jdbc).queryForObject(argThat(sql -> sql.contains("JOIN dsa_topics t") &&
                sql.contains("JOIN dsa_categories c") && sql.contains("t.status='PUBLISHED'") &&
                sql.contains("c.status='PUBLISHED'")), eq(Integer.class), eq(17L));
    }
}
