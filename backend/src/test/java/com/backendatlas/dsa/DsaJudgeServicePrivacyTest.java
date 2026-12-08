package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaJudgeServicePrivacyTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaJudgeProperties properties;
    private DsaRunnerClient runner;
    private DsaSubmissionReservationService reservation;
    private DsaJudgeService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        properties = new DsaJudgeProperties();
        runner = mock(DsaRunnerClient.class);
        reservation = mock(DsaSubmissionReservationService.class);
        service = new DsaJudgeService(jdbc, currentUser, properties, runner, reservation, new ObjectMapper(), mock(PlatformTransactionManager.class));
        when(jdbc.queryForList(contains("SELECT id,slug,title FROM dsa_exercises"), anyLong()))
            .thenReturn(List.of(Map.of("id", 17L, "slug", "arrays-1", "title", "Array example")));
    }

    @Test
    void draftJudgeConfigurationDoesNotExposeContractsOrSampleCases() {
        when(jdbc.queryForList(contains("SELECT input_contract AS inputContract"), eq(17L)))
            .thenReturn(List.of(Map.of("inputContract", "internal draft", "outputContract", "internal draft",
                "supportedLanguages", "[\"python\"]", "timeLimitMs", 1000, "memoryLimitMb", 64, "status", "DRAFT")));

        Map<String, Object> response = service.learnerConfig(17L);

        assertEquals(false, response.get("enabled"));
        assertEquals(List.of(), response.get("supportedLanguages"));
        assertEquals(List.of(), response.get("sampleCases"));
        assertFalse(response.containsKey("inputContract"));
        assertFalse(response.containsKey("outputContract"));
        verify(jdbc, never()).queryForList(contains("SELECT title, stdin_data"), anyLong());
    }

    @Test
    void readyConfigurationQueriesOnlyApprovedVisibleSamples() {
        properties.setEnabled(true);
        properties.setRunnerUrl("https://runner.example.test");
        properties.setRunnerToken("test-runner-token-that-is-longer-than-32-bytes");
        when(runner.isReady()).thenReturn(true);
        when(jdbc.queryForList(contains("SELECT input_contract AS inputContract"), eq(17L)))
            .thenReturn(List.of(Map.of("inputContract", "n followed by n values", "outputContract", "one line",
                "supportedLanguages", "[\"python\"]", "timeLimitMs", 1000, "memoryLimitMb", 64, "status", "READY")));
        List<Map<String, Object>> visible = List.of(Map.of("title", "Public sample", "stdin", "1\n", "expectedStdout", "1\n"));
        when(jdbc.queryForList(contains("SELECT title, stdin_data AS stdin"), eq(17L))).thenReturn(visible);

        Map<String, Object> response = service.learnerConfig(17L);

        assertEquals(true, response.get("enabled"));
        assertEquals("n followed by n values", response.get("inputContract"));
        assertEquals(visible, response.get("sampleCases"));
        verify(jdbc).queryForList(argThat(sql -> sql.contains("status='APPROVED' AND is_hidden=FALSE")), eq(17L));
    }

    @Test
    void exerciseSubmissionHistoryUsesStableNewestFirstOrderingAndAccountScope() {
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(29L);
        when(currentUser.requireUser()).thenReturn(account);
        when(jdbc.queryForList(contains("FROM dsa_code_submissions"), eq(17L), eq(29L)))
            .thenReturn(List.of(Map.of("submissionId", "latest", "verdict", "ACCEPTED")));

        List<Map<String, Object>> history = service.exerciseSubmissions(17L);

        assertEquals("latest", history.getFirst().get("submissionId"));
        verify(jdbc).queryForList(argThat(sql ->
            sql.contains("WHERE exercise_id=? AND user_id=?")
                && sql.contains("ORDER BY submitted_at DESC, id DESC LIMIT 20")), eq(17L), eq(29L));
    }

    @Test
    void anotherAccountsOrUnknownSubmissionIdsAreIndistinguishableAsNotFound() {
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(29L);
        when(currentUser.requireUser()).thenReturn(account);
        when(jdbc.queryForList(contains("FROM dsa_code_submissions s"), (Object) any(), eq(29L)))
            .thenReturn(List.of());

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.submission("not-owned-or-missing"));

        assertEquals(404, exception.getStatusCode().value());
        assertEquals("Submission not found.", exception.getReason());
        verify(jdbc, never()).queryForList(contains("SELECT r.test_case_title"), (Object) any(), any());
    }

    @Test
    void submissionDetailsAreAccountScopedAndOnlySelectVisibleResultRows() {
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(29L);
        when(currentUser.requireUser()).thenReturn(account);
        when(jdbc.queryForList(contains("FROM dsa_code_submissions s"), eq("public-submission-id"), eq(29L)))
            .thenReturn(List.of(Map.of("submissionId", "public-submission-id", "exerciseId", 17L, "verdict", "WRONG_ANSWER")));
        when(jdbc.queryForList(contains("FROM dsa_code_submission_test_results r"), eq("public-submission-id"), eq(29L)))
            .thenReturn(List.of(Map.of("title", "Public sample", "verdict", "ACCEPTED")));

        Map<String, Object> response = service.submission("public-submission-id");

        assertEquals("public-submission-id", response.get("submissionId"));
        assertEquals(1, ((List<?>) response.get("visibleResults")).size());
        verify(jdbc).queryForList(argThat(sql -> sql.contains("WHERE s.public_id=? AND s.user_id=?")),
            eq("public-submission-id"), eq(29L));
        verify(jdbc).queryForList(argThat(sql -> sql.contains("r.is_hidden=FALSE")),
            eq("public-submission-id"), eq(29L));
    }
}
