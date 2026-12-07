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
        Map<String, Object> firstTopic = Map.of(
            "categoryId", 1L, "slug", "arrays", "title", "Arrays", "description", "Array topic",
            "sortOrder", 10, "topicId", 11L, "topicSlug", "array-basics", "topicTitle", "Array Basics",
            "level", "BEGINNER", "estimatedMinutes", 30, "prerequisites", "", "summary", "Intro",
            "topicSortOrder", 1, "categorySlug", "foundations", "categoryTitle", "Foundations",
            "lessonAvailable", true, "exerciseCount", 4L, "interviewQuestionCount", 2L);
        Map<String, Object> secondTopic = Map.of(
            "categoryId", 1L, "slug", "arrays", "title", "Arrays", "description", "Array topic",
            "sortOrder", 10, "topicId", 12L, "topicSlug", "two-pointers", "topicTitle", "Two Pointers",
            "level", "INTERMEDIATE", "estimatedMinutes", 40, "prerequisites", "Arrays", "summary", "Pointers",
            "topicSortOrder", 2, "categorySlug", "foundations", "categoryTitle", "Foundations",
            "lessonAvailable", false, "exerciseCount", 3L, "interviewQuestionCount", 1L);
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
        verify(jdbc).queryForList(argThat(sql -> sql.contains("a.user_id=?") &&
                sql.contains("s.user_id=?") && sql.contains("WHERE e.topic_id=?")),
            eq(29L), eq(29L), eq(29L), eq(29L), eq(29L), eq(17L));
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
