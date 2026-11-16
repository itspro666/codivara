package com.backendatlas.dsa;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.web.server.ResponseStatusException;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaSubmissionReservationServiceTest {
    private JdbcTemplate jdbc;
    private DsaJudgeProperties properties;
    private DsaSubmissionReservationService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        properties = new DsaJudgeProperties();
        service = new DsaSubmissionReservationService(jdbc, properties, new ObjectMapper());
    }

    @Test
    void rejectsUnpublishedExerciseBeforeReadingJudgeConfiguration() {
        doReturn(List.of()).when(jdbc).query(
            contains("SELECT id FROM dsa_exercises"), any(RowMapper.class), eq(17L));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-1", "python", "a".repeat(64)));

        assertEquals(404, exception.getStatusCode().value());
        verify(jdbc, never()).queryForList(contains("dsa_exercise_judge_configs"), any(Object[].class));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void rejectsLanguageNotEnabledForTheReviewedExercise() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"java\"]")));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-2", "python", "b".repeat(64)));

        assertEquals(400, exception.getStatusCode().value());
        verify(jdbc, never()).queryForList(contains("FROM dsa_exercise_test_cases"), any(Object[].class));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void requiresAtLeastThreeApprovedCasesIncludingVisibleAndHidden() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\"]")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L)))
            .thenReturn(List.of(
                testCase(1L, "visible", false),
                testCase(2L, "hidden", true)
            ));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-3", "python", "c".repeat(64)));

        assertEquals(503, exception.getStatusCode().value());
        verify(jdbc, never()).query(contains("CAST(enabled"), any(RowMapper.class), eq(29L));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void serializesAccountQuotaAndPersistsOnlyApprovedCaseSnapshot() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\",\"java\"]")));
        List<Map<String, Object>> cases = List.of(
            testCase(1L, "public one", false),
            testCase(2L, "private one", true),
            testCase(3L, "public two", false)
        );
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L))).thenReturn(cases);
        doReturn(List.of(1)).when(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));
        when(jdbc.queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L))).thenReturn(0);
        when(jdbc.queryForObject(contains("SELECT id FROM dsa_code_submissions"), eq(Long.class), eq("submission-4")))
            .thenReturn(101L);
        when(jdbc.update(contains("INSERT INTO dsa_code_submissions"), any(), any(), any(), any(), any(), any(), any()))
            .thenReturn(1);
        when(jdbc.update(contains("INSERT INTO dsa_user_exercise_attempts"), any(), any(), any())).thenReturn(1);

        DsaSubmissionReservationService.Reservation result =
            service.reserve(29L, 17L, "submission-4", "python", "d".repeat(64));

        assertEquals(101L, result.submissionId());
        assertEquals(1500, result.config().get("timeLimitMs"));
        assertEquals(3, result.testCases().size());
        assertTrue(result.testCases().stream().anyMatch(row -> Boolean.TRUE.equals(row.get("hidden"))));
        verify(jdbc).query(contains("status='PUBLISHED' FOR UPDATE"), any(RowMapper.class), eq(17L));
        verify(jdbc).queryForList(contains("status='READY' FOR UPDATE"), eq(17L));
        verify(jdbc).queryForList(contains("status='APPROVED'"), eq(17L));
        verify(jdbc).query(argThat(sql -> sql.contains("FROM app_users WHERE id=? FOR UPDATE")),
            any(RowMapper.class), eq(29L));
        verify(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));
        verify(jdbc, times(2)).queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L));
        verify(jdbc).update(contains("INSERT INTO dsa_code_submissions"),
            eq("submission-4"), eq(29L), eq(17L), eq("python"), eq("d".repeat(64)), eq(3), eq(2));
        verify(jdbc).update(contains("attempt_status='CODE_SUBMITTED'"), eq(29L), eq(17L), contains("submission-4"));
    }

    @Test
    void enforcesPerMinuteSubmissionQuotaBeforeInsert() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\"]")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L))).thenReturn(List.of(
            testCase(1L, "public one", false), testCase(2L, "private one", true), testCase(3L, "public two", false)));
        doReturn(List.of(1)).when(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));
        when(jdbc.queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L))).thenReturn(3);

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-5", "python", "e".repeat(64)));

        assertEquals(429, exception.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void rejectsMissingAccountWithoutLeakingAnEmptyResultDatabaseException() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\"]")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L))).thenReturn(List.of(
            testCase(1L, "public one", false), testCase(2L, "hidden one", true), testCase(3L, "public two", false)));
        doReturn(List.of()).when(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-missing-account", "python", "a".repeat(64)));

        assertEquals(401, exception.getStatusCode().value());
        verify(jdbc, never()).queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void rejectsDisabledAccountBeforeCountingQuotaOrCreatingSubmission() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\"]")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L))).thenReturn(List.of(
            testCase(1L, "public one", false), testCase(2L, "hidden one", true), testCase(3L, "public two", false)));
        doReturn(List.of(0)).when(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-disabled", "python", "f".repeat(64)));

        assertEquals(401, exception.getStatusCode().value());
        verify(jdbc, never()).queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void enforcesDailyQuotaAfterThePerMinuteQuotaPasses() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("[\"python\"]")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases"), eq(17L))).thenReturn(List.of(
            testCase(1L, "public one", false), testCase(2L, "hidden one", true), testCase(3L, "public two", false)));
        doReturn(List.of(1)).when(jdbc).query(contains("CAST(enabled AS UNSIGNED)"), any(RowMapper.class), eq(29L));
        when(jdbc.queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L))).thenReturn(0, 100);

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-daily-limit", "python", "1".repeat(64)));

        assertEquals(429, exception.getStatusCode().value());
        verify(jdbc, times(2)).queryForObject(contains("COUNT(*)"), eq(Integer.class), eq(29L));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    @Test
    void rejectsMalformedLanguageConfigurationWithoutStartingExecution() {
        stubPublishedExercise();
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs"), eq(17L)))
            .thenReturn(List.of(config("not-json")));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.reserve(29L, 17L, "submission-invalid-config", "python", "2".repeat(64)));

        assertEquals(409, exception.getStatusCode().value());
        verify(jdbc, never()).queryForList(contains("FROM dsa_exercise_test_cases"), any(Object[].class));
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submissions"), any(Object[].class));
    }

    private void stubPublishedExercise() {
        doReturn(List.of(17L)).when(jdbc).query(
            contains("SELECT id FROM dsa_exercises"), any(RowMapper.class), eq(17L));
    }

    private Map<String, Object> config(String languages) {
        return Map.of(
            "inputContract", "input",
            "outputContract", "output",
            "supportedLanguages", languages,
            "timeLimitMs", 1500,
            "memoryLimitMb", 96
        );
    }

    private Map<String, Object> testCase(long id, String title, boolean hidden) {
        return Map.of(
            "id", id,
            "title", title,
            "stdinData", "1\n",
            "expectedStdout", "1\n",
            "hidden", hidden
        );
    }
}
